"""
EcomIQ Web Server  v3.0
========================
Open-access version — no login required.
All pages are publicly accessible.

Usage:
  python server.py

Then open on any device:
  http://<YOUR-PC-IP>:8080/
"""

import http.server
import socketserver
import os
import socket
import sys
import webbrowser
import threading
from datetime import datetime

# ─────────────────────────────────────────────────────────
#  CONFIG
# ─────────────────────────────────────────────────────────
PORT      = int(os.environ.get("PORT", 8080))  # Render injects PORT automatically
SERVE_DIR = os.path.dirname(os.path.abspath(__file__))
# ─────────────────────────────────────────────────────────


def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


# ── Portal HTML ───────────────────────────────────────────
PORTAL_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>EcomIQ — Portal</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#0a0e1a;--card:#111827;--border:#1e2d4a;--accent:#6366f1;--accent2:#8b5cf6;--green:#10b981;--text:#e2e8f0;--muted:#64748b}
body{background:var(--bg);color:var(--text);font-family:Inter,sans-serif;min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px}
.card{background:var(--card);border:1px solid var(--border);border-radius:24px;padding:48px 44px;width:100%;max-width:500px;box-shadow:0 32px 80px rgba(99,102,241,.2)}
.logo{text-align:center;margin-bottom:8px}
.logo h1{font-size:30px;font-weight:800;background:linear-gradient(135deg,var(--accent),var(--accent2));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.status-badge{display:inline-flex;align-items:center;gap:6px;background:rgba(16,185,129,.1);border:1px solid rgba(16,185,129,.3);color:var(--green);border-radius:20px;padding:4px 12px;font-size:11px;font-weight:600;margin:8px auto 28px}
.dot-pulse{width:7px;height:7px;border-radius:50%;background:var(--green);animation:pulse 1.5s infinite}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.5;transform:scale(1.4)}}
.pages{display:flex;flex-direction:column;gap:14px}
.page-link{display:flex;align-items:center;gap:16px;padding:20px 22px;background:rgba(99,102,241,.06);border:1px solid rgba(99,102,241,.18);border-radius:14px;text-decoration:none;color:var(--text);transition:.2s}
.page-link:hover{border-color:var(--accent);background:rgba(99,102,241,.16);transform:translateY(-2px);box-shadow:0 8px 30px rgba(99,102,241,.2)}
.page-link .icon{font-size:28px;flex-shrink:0}
.page-link .info .title{font-size:14px;font-weight:700}
.page-link .info .desc{font-size:11px;color:var(--muted);margin-top:3px}
@keyframes fadeIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}
.card{animation:fadeIn .4s ease both}
</style>
</head>
<body>
<div class="card">
  <div class="logo">
    <h1>&#128202; EcomIQ</h1>
    <div style="text-align:center">
      <span class="status-badge"><span class="dot-pulse"></span>Live</span>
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
</div>
</body>
</html>"""


# ── Request Handler ───────────────────────────────────────
class EcomIQHandler(http.server.BaseHTTPRequestHandler):

    server_version = "EcomIQ/3.0"
    sys_version    = ""

    def log_message(self, fmt, *args):
        ts     = datetime.now().strftime("%H:%M:%S")
        client = self.client_address[0]
        print(f"  [{ts}] {client}  {fmt % args}")

    def log_error(self, fmt, *args):
        pass

    def _send_html(self, code, html):
        data = html.encode("utf-8") if isinstance(html, str) else html
        self.send_response(code)
        self.send_header("Content-Type",   "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control",  "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _send_file(self, file_path, content_type="text/html; charset=utf-8"):
        with open(file_path, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type",   content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _redirect(self, location, code=302):
        self.send_response(code)
        self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self):
        import urllib.parse
        parsed     = urllib.parse.urlparse(self.path)
        clean_path = parsed.path.strip("/")

        # Root → portal
        if clean_path in ("", "index.html"):
            self._send_html(200, PORTAL_HTML)
            return

        # HTML pages
        if clean_path in ("dashboard.html", "data_generator.html"):
            file_path = os.path.join(SERVE_DIR, clean_path)
            if os.path.isfile(file_path):
                self._send_file(file_path)
            else:
                self._send_html(404, "<h1>404 — File not found</h1>")
            return

        # Static assets (css, js, images, etc.)
        file_path = os.path.join(SERVE_DIR, clean_path)
        if os.path.isfile(file_path):
            ext = os.path.splitext(clean_path)[1].lower()
            mime = {
                ".js":   "application/javascript",
                ".css":  "text/css",
                ".png":  "image/png",
                ".jpg":  "image/jpeg",
                ".svg":  "image/svg+xml",
                ".json": "application/json",
            }.get(ext, "application/octet-stream")
            self._send_file(file_path, mime)
            return

        self._send_html(404, "<h1>404 — Not Found</h1>")


# ── Main ──────────────────────────────────────────────────
def main():
    os.chdir(SERVE_DIR)
    local_ip = get_local_ip()

    print()
    print("=" * 56)
    print("  EcomIQ Web Server  v3.0  (No Login Required)")
    print("=" * 56)
    print(f"  Port     : {PORT}")
    print(f"  LAN IP   : {local_ip}")
    print()
    print("  Open on any device on the same Wi-Fi / LAN:")
    print(f"      http://{local_ip}:{PORT}/")
    print()
    print("  Press Ctrl+C to stop")
    print("=" * 56)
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
