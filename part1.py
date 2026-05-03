f = open('dashboard.html','w',encoding='utf-8')
f.write("""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>EcomIQ - Analytics Dashboard</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#0a0e1a;--card:#111827;--border:#1e2d4a;--accent:#6366f1;--accent2:#8b5cf6;--green:#10b981;--orange:#f59e0b;--red:#ef4444;--cyan:#06b6d4;--pink:#ec4899;--text:#e2e8f0;--muted:#64748b}
body{background:var(--bg);color:var(--text);font-family:Inter,sans-serif;min-height:100vh}
.sidebar{position:fixed;left:0;top:0;width:220px;height:100vh;background:var(--card);border-right:1px solid var(--border);z-index:100;padding:20px 0;display:flex;flex-direction:column}
.logo{padding:0 20px 20px;border-bottom:1px solid var(--border);margin-bottom:12px}
.logo h2{font-size:18px;font-weight:800;background:linear-gradient(135deg,var(--accent),var(--accent2));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.logo p{font-size:11px;color:var(--muted);margin-top:2px}
.nav-section{font-size:10px;text-transform:uppercase;color:var(--muted);padding:14px 20px 4px;letter-spacing:1px}
.nav-item{display:flex;align-items:center;gap:10px;padding:10px 20px;cursor:pointer;font-size:13px;font-weight:500;color:var(--muted);border-left:3px solid transparent;transition:.2s;user-select:none}
.nav-item:hover{background:rgba(99,102,241,.08);color:var(--text);border-left-color:rgba(99,102,241,.4)}
.nav-item.active{background:rgba(99,102,241,.12);color:#fff;border-left-color:var(--accent)}
.nav-item .icon{font-size:16px;width:20px;text-align:center}
.sidebar-footer{margin-top:auto;padding:14px 20px;border-top:1px solid var(--border);display:flex;align-items:center;gap:10px}
.avatar{width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,var(--accent),var(--pink));display:flex;align-items:center;justify-content:center;font-weight:700;font-size:13px;flex-shrink:0}
.main{margin-left:220px;padding:24px;min-height:100vh}
.page{display:none}.page.active{display:block}
.topbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:24px;flex-wrap:wrap;gap:12px}
.topbar-left h1{font-size:22px;font-weight:700}
.topbar-left p{font-size:12px;color:var(--muted);margin-top:2px}
.topbar-right{display:flex;gap:10px;align-items:center}
.btn{padding:8px 14px;border:1px solid var(--border);background:var(--card);border-radius:8px;color:var(--text);font-size:12px;cursor:pointer;display:flex;align-items:center;gap:6px;transition:.2s;font-family:Inter,sans-serif}
.btn:hover{border-color:var(--accent);background:rgba(99,102,241,.1)}
.btn select,.btn option{background:var(--card);border:none;color:var(--text);font-size:12px;cursor:pointer;outline:none;font-family:Inter,sans-serif}
.kpi-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:20px}
.kpi-card{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:20px;position:relative;overflow:hidden;transition:.3s}
.kpi-card:hover{border-color:var(--accent);transform:translateY(-2px);box-shadow:0 8px 32px rgba(99,102,241,.15)}
.kpi-card::before{content:"";position:absolute;top:0;left:0;right:0;height:3px}
.kpi-card.c1::before{background:linear-gradient(90deg,var(--accent),var(--accent2))}
.kpi-card.c2::before{background:linear-gradient(90deg,var(--green),#34d399)}
.kpi-card.c3::before{background:linear-gradient(90deg,var(--orange),#fbbf24)}
.kpi-card.c4::before{background:linear-gradient(90deg,var(--cyan),#22d3ee)}
.kpi-card.c5::before{background:linear-gradient(90deg,var(--pink),#f472b6)}
.kpi-label{font-size:11px;color:var(--muted);font-weight:500;text-transform:uppercase;letter-spacing:.5px}
.kpi-value{font-size:26px;font-weight:800;margin:6px 0 4px}
.kpi-badge{display:inline-flex;align-items:center;gap:3px;font-size:11px;padding:2px 8px;border-radius:20px;margin-top:4px}
.kpi-badge.up{background:rgba(16,185,129,.15);color:var(--green)}
.kpi-badge.down{background:rgba(239,68,68,.15);color:var(--red)}
.kpi-icon{position:absolute;right:16px;top:16px;font-size:22px}
.charts-row{display:grid;gap:16px;margin-bottom:20px}
.r21{grid-template-columns:2fr 1fr}
.r12{grid-template-columns:1fr 2fr}
.r3{grid-template-columns:1fr 1fr 1fr}
.r2{grid-template-columns:1fr 1fr}
.chart-card{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:20px}
.chart-header{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:16px}
.chart-title{font-size:14px;font-weight:600}
.chart-sub{font-size:11px;color:var(--muted);margin-top:2px}
.badge{font-size:10px;padding:3px 8px;border-radius:20px;font-weight:600}
.badge-green{background:rgba(16,185,129,.15);color:var(--green)}
.badge-blue{background:rgba(99,102,241,.15);color:var(--accent)}
.badge-orange{background:rgba(245,158,11,.15);color:var(--orange)}
.progress-list{display:flex;flex-direction:column;gap:10px}
.progress-row{display:flex;flex-direction:column;gap:4px}
.progress-label{display:flex;justify-content:space-between;font-size:12px}
.progress-label span:last-child{color:var(--muted)}
.progress-bar{height:7px;border-radius:4px;background:rgba(255,255,255,.05);overflow:hidden}
.progress-fill{height:100%;border-radius:4px}
table{width:100%;border-collapse:collapse;font-size:12px}
.table-wrap{overflow-x:auto}
thead th{text-align:left;padding:10px 12px;color:var(--muted);font-weight:500;border-bottom:1px solid var(--border);font-size:10px;text-transform:uppercase;letter-spacing:.5px;white-space:nowrap}
tbody td{padding:11px 12px;border-bottom:1px solid rgba(30,45,74,.4);white-space:nowrap}
tbody tr:last-child td{border-bottom:none}
tbody tr:hover td{background:rgba(99,102,241,.05)}
.pill{display:inline-flex;align-items:center;padding:2px 9px;border-radius:20px;font-size:10px;font-weight:600}
.pill-green{background:rgba(16,185,129,.15);color:var(--green)}
.pill-cyan{background:rgba(6,182,212,.15);color:var(--cyan)}
.pill-orange{background:rgba(245,158,11,.15);color:var(--orange)}
.pill-red{background:rgba(239,68,68,.15);color:var(--red)}
.pill-purple{background:rgba(139,92,246,.15);color:var(--accent2)}
.legend-row{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
.leg{display:flex;align-items:center;gap:5px;font-size:11px;color:var(--muted)}
.leg-dot{width:9px;height:9px;border-radius:50%;flex-shrink:0}
.stat-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px}
.stat-item{background:rgba(255,255,255,.03);border:1px solid var(--border);border-radius:8px;padding:12px}
.stat-item label{font-size:10px;color:var(--muted);text-transform:uppercase;letter-spacing:.5px}
.stat-item .val{font-size:18px;font-weight:700;margin-top:4px}
.search-bar{padding:8px 12px;border:1px solid var(--border);background:var(--card);border-radius:8px;color:var(--text);font-size:12px;outline:none;font-family:Inter,sans-serif;min-width:180px}
.search-bar:focus{border-color:var(--accent)}
@keyframes fadeUp{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:translateY(0)}}
.page.active .kpi-card,.page.active .chart-card{animation:fadeUp .4s ease both}
.page.active .kpi-card:nth-child(1){animation-delay:.05s}
.page.active .kpi-card:nth-child(2){animation-delay:.1s}
.page.active .kpi-card:nth-child(3){animation-delay:.15s}
.page.active .kpi-card:nth-child(4){animation-delay:.2s}
</style>
</head>
<body>
""")
f.close()
print("Part 1 done")
