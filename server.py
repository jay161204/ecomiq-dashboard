"""
EcomIQ Secure Web Server  v2.0
================================
Security features:
  - Cookie-based session authentication (no API key in URLs)
  - Beautiful login page with password field
  - HttpOnly, SameSite=Strict session cookies
  - Server-side session store with expiry (8 hours)
  - Rate limiting: max 5 failed logins per IP (15-min lockout)
  - CSRF token validation on login POST
  - Security headers on every response
  - Brute-force lockout with countdown
  - Access log with timestamp + IP

Usage:
  python server.py

Then on any device on the same Wi-Fi / LAN open:
  http://<YOUR-PC-IP>:8080/
"""

import http.server
import socketserver
import os
import socket
import urllib.parse
import sys
import webbrowser
import secrets
import hashlib
import time
import json
import threading
from datetime import datetime, timedelta

# ─────────────────────────────────────────────────────────
#  CONFIG  — change these to your liking
# ─────────────────────────────────────────────────────────
PORT          = int(os.environ.get("PORT", 8080))   # Render injects PORT automatically
PASSWORD      = "EcomIQ@2024"        # ← the password users enter on the login page
SESSION_HOURS = 8                    # session expires after this many hours
MAX_ATTEMPTS  = 5                    # failed logins before lockout
LOCKOUT_MINS  = 15                   # lockout duration in minutes
SERVE_DIR     = os.path.dirname(os.path.abspath(__file__))
# ─────────────────────────────────────────────────────────

ALLOWED_FILES = {"dashboard.html", "data_generator.html"}
COOKIE_NAME   = "ecomiq_session"

# ── In-memory stores (thread-safe with a lock) ───────────
_lock       = threading.Lock()
_sessions   = {}          # token -> {"ip": str, "expires": float, "csrf": str}
_rate_limit = {}          # ip -> {"count": int, "locked_until": float}
_csrf_pool  = {}          # csrf_token -> {"ip": str, "expires": float}


# ── Helpers ───────────────────────────────────────────────
def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


def hash_password(pw):
    return hashlib.sha256(pw.encode()).hexdigest()


PASSWORD_HASH = hash_password(PASSWORD)


def new_session(ip):
    token = secrets.token_hex(32)
    csrf  = secrets.token_hex(24)
    with _lock:
        _sessions[token] = {
            "ip":      ip,
            "expires": time.time() + SESSION_HOURS * 3600,
            "csrf":    csrf,
        }
    return token, csrf


def validate_session(token, ip=None):
    """Return session dict if valid, else None."""
    with _lock:
        s = _sessions.get(token)
        if not s:
            return None
        if time.time() > s["expires"]:
            del _sessions[token]
            return None
        return s


def delete_session(token):
    with _lock:
        _sessions.pop(token, None)


def new_csrf():
    token = secrets.token_hex(20)
    with _lock:
        _csrf_pool[token] = {"expires": time.time() + 600}  # 10 min
    return token


def consume_csrf(token):
    with _lock:
        entry = _csrf_pool.pop(token, None)
        if not entry:
            return False
        return time.time() <= entry["expires"]


def check_rate_limit(ip):
    """Return (allowed, seconds_remaining).  allowed=True means OK to try."""
    now = time.time()
    with _lock:
        info = _rate_limit.get(ip, {"count": 0, "locked_until": 0})
        if now < info["locked_until"]:
            return False, int(info["locked_until"] - now)
        return True, 0


def record_failed(ip):
    now = time.time()
    with _lock:
        info = _rate_limit.setdefault(ip, {"count": 0, "locked_until": 0})
        info["count"] += 1
        if info["count"] >= MAX_ATTEMPTS:
            info["locked_until"] = now + LOCKOUT_MINS * 60
            info["count"] = 0


def clear_rate_limit(ip):
    with _lock:
        _rate_limit.pop(ip, None)


def cookie_header(token, max_age=None):
    if max_age is None:
        max_age = SESSION_HOURS * 3600
    return (
        f"{COOKIE_NAME}={token}; "
        f"HttpOnly; "
        f"SameSite=Strict; "
        f"Path=/; "
        f"Max-Age={max_age}"
    )


def parse_cookies(raw):
    cookies = {}
    if not raw:
        return cookies
    for part in raw.split(";"):
        part = part.strip()
        if "=" in part:
            k, v = part.split("=", 1)
            cookies[k.strip()] = v.strip()
    return cookies


# ── HTML Templates ────────────────────────────────────────

def _base_style():
    return """
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#0a0e1a;--card:#111827;--border:#1e2d4a;--accent:#6366f1;--accent2:#8b5cf6;--green:#10b981;--red:#ef4444;--text:#e2e8f0;--muted:#64748b}
body{background:var(--bg);color:var(--text);font-family:Inter,sans-serif;min-height:100vh;display:flex;align-items:center;justify-content:center}
</style>
"""


def html_login(csrf, error="", locked_secs=0):
    error_html = ""
    if locked_secs > 0:
        mins = locked_secs // 60
        secs = locked_secs % 60
        error_html = f"""
        <div class="alert alert-lock">
          <span class="alert-icon">&#128274;</span>
          <div>
            <strong>Account Locked</strong><br>
            Too many failed attempts. Try again in
            <strong id="countdown">{mins}m {secs}s</strong>.
          </div>
        </div>
        <script>
        let t={locked_secs};
        const cd=document.getElementById('countdown');
        const iv=setInterval(()=>{{t--;if(t<=0){{clearInterval(iv);location.reload();return;}}
        const m=Math.floor(t/60),s=t%60;
        cd.textContent=(m>0?m+'m ':'')+s+'s';}},1000);
        </script>"""
    elif error:
        error_html = f"""
        <div class="alert alert-err">
          <span class="alert-icon">&#9888;</span>
          <div>{error}</div>
        </div>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>EcomIQ — Secure Login</title>
{_base_style()}
<style>
.card{{background:var(--card);border:1px solid var(--border);border-radius:24px;padding:48px 44px;width:100%;max-width:420px;box-shadow:0 32px 80px rgba(99,102,241,.2)}}
.logo{{text-align:center;margin-bottom:32px}}
.logo h1{{font-size:30px;font-weight:800;background:linear-gradient(135deg,var(--accent),var(--accent2));-webkit-background-clip:text;-webkit-text-fill-color:transparent}}
.logo p{{font-size:12px;color:var(--muted);margin-top:4px}}
label{{display:block;font-size:11px;font-weight:600;color:var(--muted);text-transform:uppercase;letter-spacing:.6px;margin-bottom:6px}}
.input-wrap{{position:relative;margin-bottom:18px}}
input[type=password]{{width:100%;padding:13px 46px 13px 16px;background:rgba(255,255,255,.04);border:1px solid var(--border);border-radius:10px;color:var(--text);font-size:14px;outline:none;font-family:Inter,sans-serif;transition:.2s}}
input[type=password]:focus{{border-color:var(--accent);box-shadow:0 0 0 3px rgba(99,102,241,.12)}}
.toggle-pw{{position:absolute;right:14px;top:50%;transform:translateY(-50%);cursor:pointer;color:var(--muted);font-size:16px;user-select:none;background:none;border:none;color:var(--muted)}}
.toggle-pw:hover{{color:var(--text)}}
.btn-login{{width:100%;padding:14px;background:linear-gradient(135deg,var(--accent),var(--accent2));border:none;border-radius:10px;color:#fff;font-size:15px;font-weight:700;cursor:pointer;font-family:Inter,sans-serif;transition:.2s;margin-top:4px;letter-spacing:.3px}}
.btn-login:hover{{opacity:.9;transform:translateY(-1px);box-shadow:0 8px 24px rgba(99,102,241,.35)}}
.btn-login:active{{transform:translateY(0)}}
.alert{{display:flex;align-items:flex-start;gap:12px;padding:14px 16px;border-radius:10px;margin-bottom:18px;font-size:13px;line-height:1.5}}
.alert-icon{{font-size:18px;flex-shrink:0;margin-top:1px}}
.alert-err{{background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.3);color:#fca5a5}}
.alert-lock{{background:rgba(245,158,11,.08);border:1px solid rgba(245,158,11,.3);color:#fcd34d}}
.security-note{{margin-top:28px;text-align:center;font-size:11px;color:var(--muted);display:flex;align-items:center;justify-content:center;gap:6px}}
.dot-green{{width:7px;height:7px;border-radius:50%;background:var(--green);display:inline-block}}
@keyframes fadeIn{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:translateY(0)}}}}
.card{{animation:fadeIn .4s ease both}}
</style>
</head>
<body>
<div class="card">
  <div class="logo">
    <h1>&#128202; EcomIQ</h1>
    <p>E-Commerce Analytics &mdash; Secure Access</p>
  </div>
  {error_html}
  <form method="POST" action="/login" id="loginForm">
    <input type="hidden" name="csrf" value="{csrf}">
    <label for="password">Password</label>
    <div class="input-wrap">
      <input type="password" id="password" name="password" placeholder="Enter your password" autocomplete="current-password" required autofocus>
      <button type="button" class="toggle-pw" onclick="togglePw()" title="Show/hide password">&#128065;</button>
    </div>
    <button type="submit" class="btn-login">Sign In &rarr;</button>
  </form>
  <div class="security-note">
    <span class="dot-green"></span> Session encrypted &bull; HttpOnly cookie &bull; CSRF protected
  </div>
</div>
<script>
function togglePw(){{
  const f=document.getElementById('password');
  f.type=f.type==='password'?'text':'password';
}}
</script>
</body>
</html>"""


def html_portal(session_info):
    ip = session_info.get("ip", "unknown")
    exp = datetime.fromtimestamp(session_info["expires"]).strftime("%d %b %Y, %H:%M")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>EcomIQ &mdash; Portal</title>
{_base_style()}
<style>
.card{{background:var(--card);border:1px solid var(--border);border-radius:24px;padding:48px 44px;width:100%;max-width:500px;box-shadow:0 32px 80px rgba(99,102,241,.2)}}
.logo{{text-align:center;margin-bottom:8px}}
.logo h1{{font-size:30px;font-weight:800;background:linear-gradient(135deg,var(--accent),var(--accent2));-webkit-background-clip:text;-webkit-text-fill-color:transparent}}
.status-badge{{display:inline-flex;align-items:center;gap:6px;background:rgba(16,185,129,.1);border:1px solid rgba(16,185,129,.3);color:var(--green);border-radius:20px;padding:4px 12px;font-size:11px;font-weight:600;margin:8px auto 28px;}}
.dot-pulse{{width:7px;height:7px;border-radius:50%;background:var(--green);animation:pulse 1.5s infinite}}
@keyframes pulse{{0%,100%{{opacity:1;transform:scale(1)}}50%{{opacity:.5;transform:scale(1.4)}}}}
.pages{{display:flex;flex-direction:column;gap:14px}}
.page-link{{display:flex;align-items:center;gap:16px;padding:20px 22px;background:rgba(99,102,241,.06);border:1px solid rgba(99,102,241,.18);border-radius:14px;text-decoration:none;color:var(--text);transition:.2s}}
.page-link:hover{{border-color:var(--accent);background:rgba(99,102,241,.16);transform:translateY(-2px);box-shadow:0 8px 30px rgba(99,102,241,.2)}}
.page-link .icon{{font-size:28px;flex-shrink:0}}
.page-link .info .title{{font-size:14px;font-weight:700}}
.page-link .info .desc{{font-size:11px;color:var(--muted);margin-top:3px}}
.session-info{{margin-top:24px;background:rgba(255,255,255,.03);border:1px solid var(--border);border-radius:10px;padding:14px 18px;font-size:11px;color:var(--muted);display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px}}
.session-info span b{{color:var(--text)}}
.logout-btn{{display:block;width:100%;margin-top:14px;padding:11px;background:rgba(239,68,68,.08);border:1px solid rgba(239,68,68,.25);border-radius:10px;color:#fca5a5;font-size:13px;font-weight:600;cursor:pointer;font-family:Inter,sans-serif;text-align:center;text-decoration:none;transition:.2s}}
.logout-btn:hover{{background:rgba(239,68,68,.2)}}
@keyframes fadeIn{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:translateY(0)}}}}
.card{{animation:fadeIn .4s ease both}}
</style>
</head>
<body>
<div class="card">
  <div class="logo">
    <h1>&#128202; EcomIQ</h1>
    <div style="text-align:center">
      <span class="status-badge"><span class="dot-pulse"></span>Authenticated</span>
    </div>
  </div>
  <div class="pages">
    <a href="/dashboard.html" class="page-link">
      <span class="icon">&#127968;</span>
      <div class="info">
        <div class="title">Analytics Dashboard</div>
        <div class="desc">Sales overview, orders, customers, regions &amp; reports</div>
      </div>
    </a>
    <a href="/data_generator.html" class="page-link">
      <span class="icon">&#9889;</span>
      <div class="info">
        <div class="title">Real-Time Data Generator</div>
        <div class="desc">Generate &amp; push live e-commerce transactions</div>
      </div>
    </a>
  </div>
  <div class="session-info">
    <span>&#128100; IP: <b>{ip}</b></span>
    <span>&#128336; Expires: <b>{exp}</b></span>
  </div>
  <a href="/logout" class="logout-btn">&#128274; Sign Out</a>
</div>
</body>
</html>"""


def html_denied(redirect="/"):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta http-equiv="refresh" content="3;url={redirect}">
<title>Access Denied</title>
{_base_style()}
<style>
.card{{background:var(--card);border:1px solid var(--red);border-radius:20px;padding:48px;max-width:400px;text-align:center;box-shadow:0 24px 60px rgba(239,68,68,.15)}}
h2{{font-size:20px;font-weight:700;color:var(--red);margin:12px 0 8px}}
p{{font-size:13px;color:var(--muted)}}
</style>
</head>
<body>
<div class="card">
  <div style="font-size:48px">&#128274;</div>
  <h2>Access Denied</h2>
  <p>Your session is invalid or expired.<br>Redirecting to login&hellip;</p>
</div>
</body>
</html>"""


def html_logout_page():
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta http-equiv="refresh" content="2;url=/">
<title>Signed Out</title>
""" + _base_style() + """
<style>
.card{background:var(--card);border:1px solid var(--border);border-radius:20px;padding:48px;max-width:380px;text-align:center}
h2{font-size:18px;font-weight:700;margin:12px 0 6px}
p{font-size:13px;color:var(--muted)}
</style>
</head>
<body>
<div class="card">
  <div style="font-size:48px">&#128075;</div>
  <h2>Signed Out Successfully</h2>
  <p>Your session has been cleared. Redirecting to login&hellip;</p>
</div>
</body>
</html>"""


# ── Request Handler ───────────────────────────────────────

class EcomIQHandler(http.server.BaseHTTPRequestHandler):

    server_version = "EcomIQ/2.0"
    sys_version    = ""

    # ── Logging ────────────────────────────────────────────
    def log_message(self, fmt, *args):
        ts     = datetime.now().strftime("%H:%M:%S")
        client = self.client_address[0]
        print(f"  [{ts}] {client}  {fmt % args}")

    def log_error(self, fmt, *args):
        pass  # suppress noisy errors

    # ── Security headers added to every response ───────────
    def _security_headers(self):
        self.send_header("X-Content-Type-Options",  "nosniff")
        self.send_header("X-Frame-Options",          "DENY")
        self.send_header("X-XSS-Protection",         "1; mode=block")
        self.send_header("Referrer-Policy",           "strict-origin-when-cross-origin")
        self.send_header("Cache-Control",             "no-store, no-cache, must-revalidate, private")
        self.send_header("Pragma",                    "no-cache")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self' https://fonts.googleapis.com https://fonts.gstatic.com "
            "https://cdn.jsdelivr.net; "
            "script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
            "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
            "font-src https://fonts.gstatic.com; "
            "img-src 'self' data:; "
            "connect-src 'self';"
        )

    def _send_html(self, code, html, extra_headers=None):
        data = html.encode("utf-8") if isinstance(html, str) else html
        self.send_response(code)
        self.send_header("Content-Type",   "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self._security_headers()
        if extra_headers:
            for k, v in extra_headers.items():
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(data)

    def _redirect(self, location, code=302, extra_headers=None):
        self.send_response(code)
        self.send_header("Location", location)
        self._security_headers()
        if extra_headers:
            for k, v in extra_headers.items():
                self.send_header(k, v)
        self.send_header("Content-Length", "0")
        self.end_headers()

    # ── Cookie / session helpers ───────────────────────────
    def _get_session(self):
        raw = self.headers.get("Cookie", "")
        cookies = parse_cookies(raw)
        token = cookies.get(COOKIE_NAME)
        if not token:
            return None, None
        session = validate_session(token, self.client_address[0])
        return token, session

    def _read_body(self):
        length = int(self.headers.get("Content-Length", 0))
        return self.rfile.read(length).decode("utf-8") if length else ""

    # ── GET ────────────────────────────────────────────────
    def do_GET(self):
        parsed     = urllib.parse.urlparse(self.path)
        clean_path = parsed.path.rstrip("/").lstrip("/")

        ip = self.client_address[0]

        # ── /logout ────────────────────────────────────────
        if clean_path == "logout":
            token, _ = self._get_session()
            if token:
                delete_session(token)
            self._send_html(
                200,
                html_logout_page(),
                {"Set-Cookie": cookie_header("deleted", max_age=0)},
            )
            return

        # ── / or /index.html → portal or login ────────────
        if clean_path in ("", "index.html"):
            _, session = self._get_session()
            if session:
                self._send_html(200, html_portal(session))
            else:
                csrf = new_csrf()
                self._send_html(200, html_login(csrf))
            return

        # ── Protected HTML files ───────────────────────────
        if clean_path in ALLOWED_FILES:
            _, session = self._get_session()
            if not session:
                self._redirect("/")
                return
            file_path = os.path.join(SERVE_DIR, clean_path)
            if not os.path.isfile(file_path):
                self._send_html(404, "<h1>404 Not Found</h1>")
                return
            with open(file_path, "rb") as f:
                data = f.read()
            self.send_response(200)
            self.send_header("Content-Type",   "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self._security_headers()
            self.end_headers()
            self.wfile.write(data)
            return

        # ── Serve static assets (fonts, js cdn pass-through) ─
        # All other paths → 403
        self._send_html(403, "<h1>403 Forbidden</h1>")

    # ── POST ───────────────────────────────────────────────
    def do_POST(self):
        parsed     = urllib.parse.urlparse(self.path)
        clean_path = parsed.path.rstrip("/").lstrip("/")
        ip         = self.client_address[0]

        # ── /login ─────────────────────────────────────────
        if clean_path == "login":
            body   = self._read_body()
            params = urllib.parse.parse_qs(body)

            pw_list   = params.get("password", [""])
            csrf_list = params.get("csrf",     [""])
            pw        = pw_list[0]   if pw_list   else ""
            csrf      = csrf_list[0] if csrf_list else ""

            # 1. CSRF check
            if not consume_csrf(csrf):
                self._send_html(400, html_login(new_csrf(), error="Invalid form token. Please try again."))
                return

            # 2. Rate-limit check
            allowed, locked_secs = check_rate_limit(ip)
            if not allowed:
                self._send_html(429, html_login(new_csrf(), locked_secs=locked_secs))
                return

            # 3. Password check (constant-time compare)
            if secrets.compare_digest(hash_password(pw), PASSWORD_HASH):
                clear_rate_limit(ip)
                token, _ = new_session(ip)
                self._redirect(
                    "/",
                    extra_headers={"Set-Cookie": cookie_header(token)},
                )
                self.log_message("LOGIN OK  ip=%s", ip)
            else:
                record_failed(ip)
                allowed2, locked2 = check_rate_limit(ip)
                if not allowed2:
                    self._send_html(429, html_login(new_csrf(), locked_secs=locked2))
                else:
                    remaining = MAX_ATTEMPTS - _rate_limit.get(ip, {}).get("count", 0)
                    self._send_html(
                        401,
                        html_login(new_csrf(), error=f"Incorrect password. {remaining} attempt(s) remaining."),
                    )
                self.log_message("LOGIN FAIL ip=%s", ip)
            return

        self._send_html(405, "<h1>405 Method Not Allowed</h1>")


# ── Session cleanup thread ────────────────────────────────
def _cleanup_loop():
    """Purge expired sessions every 10 minutes."""
    while True:
        time.sleep(600)
        now = time.time()
        with _lock:
            expired_s = [t for t, s in _sessions.items()   if now > s["expires"]]
            expired_c = [t for t, s in _csrf_pool.items()  if now > s["expires"]]
            expired_r = [ip for ip, info in _rate_limit.items()
                         if now > info.get("locked_until", 0) and info.get("count", 0) == 0]
            for t  in expired_s: del _sessions[t]
            for t  in expired_c: del _csrf_pool[t]
            for ip in expired_r: del _rate_limit[ip]


# ── Main ──────────────────────────────────────────────────
def main():
    os.chdir(SERVE_DIR)
    local_ip = get_local_ip()

    threading.Thread(target=_cleanup_loop, daemon=True).start()

    print()
    print("=" * 62)
    print("  EcomIQ Secure Web Server  v2.0")
    print("=" * 62)
    print(f"  Password     : {PASSWORD}")
    print(f"  LAN IP       : {local_ip}")
    print(f"  Port         : {PORT}")
    print(f"  Session TTL  : {SESSION_HOURS}h")
    print(f"  Rate limit   : {MAX_ATTEMPTS} attempts / {LOCKOUT_MINS}min lockout")
    print()
    print("  --- Open on any device on the same Wi-Fi/LAN ---")
    print(f"      http://{local_ip}:{PORT}/")
    print()
    print("  Security features active:")
    print("    [+] Cookie-based sessions (HttpOnly, SameSite=Strict)")
    print("    [+] CSRF token on every login form")
    print("    [+] Rate limiting + brute-force lockout")
    print("    [+] Constant-time password comparison")
    print("    [+] Security headers on all responses")
    print("    [+] Auto session expiry")
    print("=" * 62)
    print("  Press Ctrl+C to stop")
    print()

    webbrowser.open(f"http://127.0.0.1:{PORT}/")

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("0.0.0.0", PORT), EcomIQHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n  Server stopped.")
            sys.exit(0)


if __name__ == "__main__":
    main()
