
html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>E-Commerce Analytics Dashboard</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<script src="https://cdn.jsdelivr.net/npm/chartjs-plugin-datalabels@2"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box;}
:root{
  --bg:#0a0e1a;--card:#111827;--card2:#1a2235;--border:#1e2d4a;
  --accent:#6366f1;--accent2:#8b5cf6;--green:#10b981;--orange:#f59e0b;
  --red:#ef4444;--cyan:#06b6d4;--pink:#ec4899;--text:#e2e8f0;--muted:#64748b;
}
body{background:var(--bg);color:var(--text);font-family:'Inter',sans-serif;min-height:100vh;}
.sidebar{position:fixed;left:0;top:0;width:240px;height:100vh;background:var(--card);border-right:1px solid var(--border);z-index:100;padding:24px 0;display:flex;flex-direction:column;}
.logo{padding:0 24px 28px;border-bottom:1px solid var(--border);margin-bottom:16px;}
.logo h2{font-size:20px;font-weight:800;background:linear-gradient(135deg,var(--accent),var(--accent2));-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.logo p{font-size:11px;color:var(--muted);margin-top:2px;}
.nav-item{display:flex;align-items:center;gap:12px;padding:12px 24px;cursor:pointer;transition:.2s;font-size:14px;font-weight:500;color:var(--muted);border-left:3px solid transparent;}
.nav-item:hover,.nav-item.active{background:rgba(99,102,241,.08);color:var(--text);border-left-color:var(--accent);}
.nav-item svg{width:18px;height:18px;flex-shrink:0;}
.nav-section{font-size:10px;text-transform:uppercase;color:var(--muted);padding:16px 24px 4px;letter-spacing:1px;}
.sidebar-footer{margin-top:auto;padding:16px 24px;border-top:1px solid var(--border);display:flex;align-items:center;gap:10px;}
.avatar{width:36px;height:36px;border-radius:50%;background:linear-gradient(135deg,var(--accent),var(--pink));display:flex;align-items:center;justify-content:center;font-weight:700;font-size:14px;}
.main{margin-left:240px;padding:28px;min-height:100vh;}
.topbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:28px;}
.topbar h1{font-size:24px;font-weight:700;}
.topbar p{font-size:13px;color:var(--muted);margin-top:2px;}
.topbar-right{display:flex;gap:12px;align-items:center;}
.filter-btn{padding:8px 16px;border:1px solid var(--border);background:var(--card);border-radius:8px;color:var(--text);font-size:13px;cursor:pointer;display:flex;align-items:center;gap:6px;transition:.2s;}
.filter-btn:hover{border-color:var(--accent);background:rgba(99,102,241,.1);}
.filter-btn select{background:transparent;border:none;color:var(--text);font-size:13px;cursor:pointer;outline:none;}
.kpi-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-bottom:24px;}
.kpi-card{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:22px;position:relative;overflow:hidden;transition:.3s;}
.kpi-card:hover{border-color:var(--accent);transform:translateY(-2px);box-shadow:0 8px 32px rgba(99,102,241,.15);}
.kpi-card::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;}
.kpi-card.indigo::before{background:linear-gradient(90deg,var(--accent),var(--accent2));}
.kpi-card.green::before{background:linear-gradient(90deg,var(--green),#34d399);}
.kpi-card.orange::before{background:linear-gradient(90deg,var(--orange),#fbbf24);}
.kpi-card.cyan::before{background:linear-gradient(90deg,var(--cyan),#22d3ee);}
.kpi-label{font-size:12px;color:var(--muted);font-weight:500;text-transform:uppercase;letter-spacing:.5px;}
.kpi-value{font-size:28px;font-weight:800;margin:8px 0 4px;}
.kpi-change{font-size:12px;display:flex;align-items:center;gap:4px;}
.kpi-change.up{color:var(--green);}
.kpi-change.down{color:var(--red);}
.kpi-icon{position:absolute;right:20px;top:20px;width:44px;height:44px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:20px;}
.kpi-icon.indigo{background:rgba(99,102,241,.15);}
.kpi-icon.green{background:rgba(16,185,129,.15);}
.kpi-icon.orange{background:rgba(245,158,11,.15);}
.kpi-icon.cyan{background:rgba(6,182,212,.15);}
.charts-row{display:grid;gap:18px;margin-bottom:24px;}
.row-2{grid-template-columns:2fr 1fr;}
.row-3{grid-template-columns:1fr 1fr 1fr;}
.row-2b{grid-template-columns:1fr 1fr;}
.chart-card{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:22px;}
.chart-header{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:20px;}
.chart-title{font-size:15px;font-weight:600;}
.chart-sub{font-size:12px;color:var(--muted);margin-top:2px;}
.badge{font-size:11px;padding:3px 10px;border-radius:20px;font-weight:500;}
.badge-green{background:rgba(16,185,129,.15);color:var(--green);}
.badge-orange{background:rgba(245,158,11,.15);color:var(--orange);}
.chart-container{position:relative;}
.legend-list{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px;}
.legend-item{display:flex;align-items:center;gap:6px;font-size:12px;color:var(--muted);}
.legend-dot{width:10px;height:10px;border-radius:50%;}
.progress-list{display:flex;flex-direction:column;gap:12px;margin-top:8px;}
.progress-row{display:flex;flex-direction:column;gap:4px;}
.progress-label{display:flex;justify-content:space-between;font-size:13px;}
.progress-label span:last-child{color:var(--muted);}
.progress-bar{height:8px;border-radius:4px;background:rgba(255,255,255,.06);overflow:hidden;}
.progress-fill{height:100%;border-radius:4px;transition:width 1s ease;}
.table-wrap{overflow-x:auto;}
table{width:100%;border-collapse:collapse;font-size:13px;}
th{text-align:left;padding:10px 14px;color:var(--muted);font-weight:500;border-bottom:1px solid var(--border);font-size:11px;text-transform:uppercase;letter-spacing:.5px;}
td{padding:12px 14px;border-bottom:1px solid rgba(30,45,74,.5);}
tr:last-child td{border-bottom:none;}
tr:hover td{background:rgba(99,102,241,.04);}
.status{display:inline-flex;align-items:center;padding:3px 10px;border-radius:20px;font-size:11px;font-weight:500;}
.status.delivered{background:rgba(16,185,129,.15);color:var(--green);}
.status.transit{background:rgba(6,182,212,.15);color:var(--cyan);}
.status.delayed{background:rgba(245,158,11,.15);color:var(--orange);}
.status.cancelled{background:rgba(239,68,68,.15);color:var(--red);}
@keyframes fadeUp{from{opacity:0;transform:translateY(20px);}to{opacity:1;transform:translateY(0);}}
.kpi-card,.chart-card{animation:fadeUp .5s ease both;}
.kpi-card:nth-child(1){animation-delay:.05s;}
.kpi-card:nth-child(2){animation-delay:.1s;}
.kpi-card:nth-child(3){animation-delay:.15s;}
.kpi-card:nth-child(4){animation-delay:.2s;}
</style>
</head>
<body>
<nav class="sidebar">
  <div class="logo"><h2>📊 EcomIQ</h2><p>Analytics Dashboard</p></div>
  <span class="nav-section">Main</span>
  <div class="nav-item active"><svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"/></svg>Overview</div>
  <div class="nav-item"><svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z"/></svg>Orders</div>
  <div class="nav-item"><svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0z"/></svg>Customers</div>
  <div class="nav-item"><svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4"/></svg>Products</div>
  <span class="nav-section">Analytics</span>
  <div class="nav-item"><svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/></svg>Reports</div>
  <div class="nav-item"><svg fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>Regions</div>
  <div class="sidebar-footer">
    <div class="avatar">A</div>
    <div><div style="font-size:13px;font-weight:600;">Admin User</div><div style="font-size:11px;color:var(--muted);">admin@ecomiq.io</div></div>
  </div>
</nav>

<main class="main">
  <div class="topbar">
    <div><h1>Sales Overview</h1><p>E-Commerce Performance · 2021–2024</p></div>
    <div class="topbar-right">
      <div class="filter-btn">📅 <select id="yearFilter" onchange="filterYear(this.value)"><option value="all">All Years</option><option value="2021">2021</option><option value="2022">2022</option><option value="2023">2023</option><option value="2024">2024</option></select></div>
      <div class="filter-btn">🌍 Global</div>
    </div>
  </div>

  <div class="kpi-grid">
    <div class="kpi-card indigo">
      <div class="kpi-icon indigo">💰</div>
      <div class="kpi-label">Total Revenue</div>
      <div class="kpi-value" id="kv-rev">$246.2M</div>
      <div class="kpi-change up">▲ 4.2% vs last year</div>
    </div>
    <div class="kpi-card green">
      <div class="kpi-icon green">📦</div>
      <div class="kpi-label">Total Orders</div>
      <div class="kpi-value" id="kv-orders">25,000</div>
      <div class="kpi-change up">▲ 3.1% vs last year</div>
    </div>
    <div class="kpi-card orange">
      <div class="kpi-icon orange">📈</div>
      <div class="kpi-label">Net Profit</div>
      <div class="kpi-value" id="kv-profit">$245.9M</div>
      <div class="kpi-change up">▲ 5.7% vs last year</div>
    </div>
    <div class="kpi-card cyan">
      <div class="kpi-icon cyan">🚚</div>
      <div class="kpi-label">Delivery Rate</div>
      <div class="kpi-value" id="kv-delivery">79.7%</div>
      <div class="kpi-change up">▲ 1.2% vs last year</div>
    </div>
  </div>

  <div class="charts-row row-2">
    <div class="chart-card">
      <div class="chart-header">
        <div><div class="chart-title">Monthly Revenue Trend</div><div class="chart-sub">2023 vs 2024 comparison</div></div>
        <span class="badge badge-green">Live</span>
      </div>
      <div class="chart-container"><canvas id="trendChart" height="100"></canvas></div>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Category Revenue</div><div class="chart-sub">Split by product category</div></div></div>
      <div class="chart-container"><canvas id="categoryChart" height="200"></canvas></div>
      <div class="legend-list">
        <div class="legend-item"><div class="legend-dot" style="background:#6366f1"></div>Furniture</div>
        <div class="legend-item"><div class="legend-dot" style="background:#8b5cf6"></div>Technology</div>
        <div class="legend-item"><div class="legend-dot" style="background:#06b6d4"></div>Office Supplies</div>
      </div>
    </div>
  </div>

  <div class="charts-row row-3">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Revenue by Country</div><div class="chart-sub">Top 5 markets</div></div></div>
      <div class="chart-container"><canvas id="countryChart" height="200"></canvas></div>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Delivery Status</div><div class="chart-sub">Order fulfillment breakdown</div></div></div>
      <div class="chart-container"><canvas id="deliveryChart" height="200"></canvas></div>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Payment Methods</div><div class="chart-sub">Revenue by payment mode</div></div></div>
      <div class="progress-list" id="paymentList"></div>
    </div>
  </div>

  <div class="charts-row row-2b">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Customer Segments</div><div class="chart-sub">Revenue contribution</div></div></div>
      <div class="chart-container"><canvas id="segmentChart" height="160"></canvas></div>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Top Sub-Categories</div><div class="chart-sub">By revenue generated</div></div></div>
      <div class="chart-container"><canvas id="subcatChart" height="160"></canvas></div>
    </div>
  </div>

  <div class="chart-card">
    <div class="chart-header"><div><div class="chart-title">Quarterly Performance</div><div class="chart-sub">2023 vs 2024</div></div><span class="badge badge-orange">YoY Analysis</span></div>
    <div class="chart-container"><canvas id="quarterChart" height="80"></canvas></div>
  </div>
</main>

<script>
Chart.defaults.color = '#64748b';
Chart.defaults.borderColor = '#1e2d4a';
const cf = n => '$' + (n/1e6).toFixed(1)+'M';

// Trend Chart
new Chart(document.getElementById('trendChart'), {
  type:'line',
  data:{
    labels:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
    datasets:[{
      label:'2023',
      data:[5349810,4344426,4949735,4878196,5462832,5340409,5771540,5528492,5126536,4803700,5071395,5666790],
      borderColor:'#6366f1',backgroundColor:'rgba(99,102,241,.08)',borderWidth:2.5,tension:.4,fill:true,pointBackgroundColor:'#6366f1',pointRadius:3
    },{
      label:'2024',
      data:[5302656,4460480,4768044,4928345,5371703,5082820,4987897,5306386,5270238,4769354,5478176,5330505],
      borderColor:'#10b981',backgroundColor:'rgba(16,185,129,.06)',borderWidth:2.5,tension:.4,fill:true,pointBackgroundColor:'#10b981',pointRadius:3
    }]
  },
  options:{responsive:true,interaction:{mode:'index',intersect:false},plugins:{legend:{labels:{usePointStyle:true,padding:20}}},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{color:'rgba(255,255,255,.03)'}}}}
});

// Category Donut
new Chart(document.getElementById('categoryChart'), {
  type:'doughnut',
  data:{
    labels:['Furniture','Technology','Office Supplies'],
    datasets:[{data:[83428682,81510033,81263855],backgroundColor:['#6366f1','#8b5cf6','#06b6d4'],borderWidth:0,hoverOffset:8}]
  },
  options:{responsive:true,cutout:'70%',plugins:{legend:{display:false},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}}}
});

// Country Bar
new Chart(document.getElementById('countryChart'), {
  type:'bar',
  data:{
    labels:['USA','UK','Australia','Germany','India'],
    datasets:[{
      data:[50362400,49147030,49087652,49007861,48597627],
      backgroundColor:['#6366f1','#8b5cf6','#06b6d4','#10b981','#f59e0b'],
      borderRadius:6,borderSkipped:false
    }]
  },
  options:{responsive:true,plugins:{legend:{display:false},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{display:false}}}}
});

// Delivery Doughnut
new Chart(document.getElementById('deliveryChart'), {
  type:'doughnut',
  data:{
    labels:['Delivered','In Transit','Delayed','Cancelled'],
    datasets:[{data:[19937,2511,1776,776],backgroundColor:['#10b981','#06b6d4','#f59e0b','#ef4444'],borderWidth:0,hoverOffset:8}]
  },
  options:{responsive:true,cutout:'65%',plugins:{legend:{position:'bottom',labels:{usePointStyle:true,padding:12}}}}
});

// Payment Progress Bars
const payments = [
  {name:'Credit Card',val:49227567,color:'#6366f1'},
  {name:'UPI',val:49850782,color:'#8b5cf6'},
  {name:'Cash',val:50160434,color:'#10b981'},
  {name:'Debit Card',val:49030061,color:'#06b6d4'},
  {name:'Net Banking',val:47933726,color:'#f59e0b'}
];
const maxP = Math.max(...payments.map(p=>p.val));
const pl = document.getElementById('paymentList');
payments.sort((a,b)=>b.val-a.val).forEach(p=>{
  pl.innerHTML += `<div class="progress-row"><div class="progress-label"><span>${p.name}</span><span>${cf(p.val)}</span></div><div class="progress-bar"><div class="progress-fill" style="width:${(p.val/maxP*100).toFixed(0)}%;background:${p.color}"></div></div></div>`;
});

// Segment Bar
new Chart(document.getElementById('segmentChart'), {
  type:'bar',
  data:{
    labels:['Corporate','Home Office','Consumer'],
    datasets:[{data:[82986975,82209795,81005800],backgroundColor:['#6366f1','#8b5cf6','#06b6d4'],borderRadius:8,borderSkipped:false}]
  },
  options:{responsive:true,plugins:{legend:{display:false},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{display:false}}}}
});

// Subcategory Horizontal Bar
new Chart(document.getElementById('subcatChart'), {
  type:'bar',
  data:{
    labels:['Chairs','Phones','Bookcases','Tables','Storage','Paper','Accessories','Binders','Laptops'],
    datasets:[{data:[28731898,27956149,27367089,27329695,27206724,27089765,27016514,26967366,26537370],backgroundColor:'rgba(99,102,241,.7)',borderColor:'#6366f1',borderWidth:1,borderRadius:4}]
  },
  options:{indexAxis:'y',responsive:true,plugins:{legend:{display:false},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}},scales:{x:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},y:{grid:{display:false}}}}
});

// Quarterly Chart
new Chart(document.getElementById('quarterChart'), {
  type:'bar',
  data:{
    labels:['Q1','Q2','Q3','Q4'],
    datasets:[
      {label:'2023',data:[14643971,15681438,16426567,15541885],backgroundColor:'rgba(99,102,241,.8)',borderRadius:6},
      {label:'2024',data:[14531180,15382868,15564521,15578035],backgroundColor:'rgba(16,185,129,.8)',borderRadius:6}
    ]
  },
  options:{responsive:true,interaction:{mode:'index'},plugins:{legend:{labels:{usePointStyle:true,padding:20}}},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{display:false}}}}
});
</script>
</body>
</html>'''

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Dashboard created: dashboard.html")
