html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>EcomIQ - Real-Time Data Generator</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#0a0e1a;--card:#111827;--border:#1e2d4a;--accent:#6366f1;--accent2:#8b5cf6;--green:#10b981;--orange:#f59e0b;--red:#ef4444;--cyan:#06b6d4;--pink:#ec4899;--text:#e2e8f0;--muted:#64748b}
body{background:var(--bg);color:var(--text);font-family:Inter,sans-serif;min-height:100vh}
header{background:var(--card);border-bottom:1px solid var(--border);padding:16px 32px;display:flex;align-items:center;justify-content:space-between}
header h1{font-size:20px;font-weight:800;background:linear-gradient(135deg,var(--accent),var(--accent2));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
header p{font-size:12px;color:var(--muted);margin-top:2px}
.back-btn{padding:8px 16px;background:rgba(99,102,241,.15);border:1px solid var(--accent);border-radius:8px;color:var(--accent);font-size:13px;font-weight:600;cursor:pointer;text-decoration:none;transition:.2s}
.back-btn:hover{background:rgba(99,102,241,.3)}
.container{max-width:1400px;margin:0 auto;padding:24px 32px}
.controls{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:24px}
.ctrl-card{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:20px}
.ctrl-card label{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.5px;display:block;margin-bottom:8px}
.ctrl-card input[type=range]{width:100%;accent-color:var(--accent);cursor:pointer}
.ctrl-card .val{font-size:22px;font-weight:700;color:var(--accent);margin-top:4px}
.action-bar{display:flex;gap:12px;margin-bottom:24px;flex-wrap:wrap;align-items:center}
.btn{padding:10px 20px;border-radius:10px;font-size:13px;font-weight:600;cursor:pointer;border:none;transition:.2s;font-family:Inter,sans-serif;display:flex;align-items:center;gap:8px}
.btn-primary{background:linear-gradient(135deg,var(--accent),var(--accent2));color:#fff}
.btn-primary:hover{opacity:.9;transform:translateY(-1px)}
.btn-danger{background:rgba(239,68,68,.15);border:1px solid var(--red);color:var(--red)}
.btn-danger:hover{background:rgba(239,68,68,.3)}
.btn-success{background:rgba(16,185,129,.15);border:1px solid var(--green);color:var(--green)}
.btn-success:hover{background:rgba(16,185,129,.3)}
.btn-outline{background:var(--card);border:1px solid var(--border);color:var(--text)}
.btn-outline:hover{border-color:var(--accent)}
.status-bar{display:flex;gap:16px;align-items:center;margin-left:auto}
.status-dot{width:8px;height:8px;border-radius:50%;background:var(--muted)}
.status-dot.live{background:var(--green);animation:pulse 1.5s infinite}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.6;transform:scale(1.3)}}
.status-text{font-size:12px;color:var(--muted)}
.kpi-row{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin-bottom:24px}
.kpi{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:16px;position:relative;overflow:hidden}
.kpi::before{content:"";position:absolute;top:0;left:0;right:0;height:3px}
.kpi.c1::before{background:linear-gradient(90deg,var(--accent),var(--accent2))}
.kpi.c2::before{background:linear-gradient(90deg,var(--green),#34d399)}
.kpi.c3::before{background:linear-gradient(90deg,var(--orange),#fbbf24)}
.kpi.c4::before{background:linear-gradient(90deg,var(--cyan),#22d3ee)}
.kpi.c5::before{background:linear-gradient(90deg,var(--pink),#f472b6)}
.kpi-label{font-size:10px;color:var(--muted);text-transform:uppercase;letter-spacing:.5px}
.kpi-value{font-size:22px;font-weight:800;margin:4px 0 2px}
.kpi-sub{font-size:11px;color:var(--muted)}
.grid2{display:grid;grid-template-columns:2fr 1fr;gap:16px;margin-bottom:16px}
.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;margin-bottom:16px}
.panel{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:20px}
.panel-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:16px}
.panel-title{font-size:14px;font-weight:600}
.panel-sub{font-size:11px;color:var(--muted);margin-top:2px}
.badge{font-size:10px;padding:3px 9px;border-radius:20px;font-weight:600}
.badge-live{background:rgba(16,185,129,.15);color:var(--green)}
.badge-gen{background:rgba(99,102,241,.15);color:var(--accent)}
table{width:100%;border-collapse:collapse;font-size:12px}
thead th{text-align:left;padding:9px 12px;color:var(--muted);font-weight:500;border-bottom:1px solid var(--border);font-size:10px;text-transform:uppercase;letter-spacing:.5px;white-space:nowrap}
tbody td{padding:10px 12px;border-bottom:1px solid rgba(30,45,74,.4);white-space:nowrap}
tbody tr:last-child td{border-bottom:none}
tbody tr:hover td{background:rgba(99,102,241,.05)}
tbody tr.new-row{animation:slideIn .4s ease both}
@keyframes slideIn{from{opacity:0;transform:translateX(-10px)}to{opacity:1;transform:translateX(0)}}
.pill{display:inline-flex;align-items:center;padding:2px 9px;border-radius:20px;font-size:10px;font-weight:600}
.pill-green{background:rgba(16,185,129,.15);color:var(--green)}
.pill-cyan{background:rgba(6,182,212,.15);color:var(--cyan)}
.pill-orange{background:rgba(245,158,11,.15);color:var(--orange)}
.pill-red{background:rgba(239,68,68,.15);color:var(--red)}
.pill-purple{background:rgba(139,92,246,.15);color:var(--accent2)}
.progress-row{display:flex;flex-direction:column;gap:4px;margin-bottom:10px}
.progress-label{display:flex;justify-content:space-between;font-size:12px}
.progress-label span:last-child{color:var(--muted)}
.progress-bar{height:7px;border-radius:4px;background:rgba(255,255,255,.05);overflow:hidden}
.progress-fill{height:100%;border-radius:4px;transition:width .5s ease}
.log-box{background:rgba(0,0,0,.3);border:1px solid var(--border);border-radius:8px;padding:12px;height:180px;overflow-y:auto;font-size:11px;font-family:monospace}
.log-entry{padding:2px 0;border-bottom:1px solid rgba(255,255,255,.03);color:var(--muted)}
.log-entry span{color:var(--green)}
.log-entry .ts{color:var(--accent);margin-right:8px}
.export-panel{background:linear-gradient(135deg,rgba(99,102,241,.1),rgba(139,92,246,.1));border:1px solid rgba(99,102,241,.3);border-radius:12px;padding:20px;display:flex;align-items:center;justify-content:space-between;gap:16px;margin-bottom:16px}
.export-info h3{font-size:15px;font-weight:700}
.export-info p{font-size:12px;color:var(--muted);margin-top:4px}
.export-btns{display:flex;gap:10px;flex-shrink:0}
.toast{position:fixed;bottom:24px;right:24px;background:var(--card);border:1px solid var(--green);border-radius:10px;padding:12px 20px;font-size:13px;font-weight:600;color:var(--green);z-index:999;transform:translateY(80px);opacity:0;transition:.3s}
.toast.show{transform:translateY(0);opacity:1}
</style>
</head>
<body>
<header>
  <div>
    <h1>⚡ EcomIQ — Real-Time Data Generator</h1>
    <p>Generate, preview & push live e-commerce data to your dashboard</p>
  </div>
  <a href="dashboard.html" class="back-btn">← Back to Dashboard</a>
</header>

<div class="container">

  <!-- Controls -->
  <div class="controls">
    <div class="ctrl-card">
      <label>Orders per Batch</label>
      <input type="range" id="batchSize" min="1" max="50" value="10" oninput="document.getElementById('batchVal').textContent=this.value">
      <div class="val" id="batchVal">10</div>
    </div>
    <div class="ctrl-card">
      <label>Auto Interval (seconds)</label>
      <input type="range" id="intervalSec" min="1" max="30" value="5" oninput="document.getElementById('intVal').textContent=this.value+'s'">
      <div class="val" id="intVal">5s</div>
    </div>
    <div class="ctrl-card">
      <label>Max Amount ($)</label>
      <input type="range" id="maxAmount" min="100" max="10000" value="5000" step="100" oninput="document.getElementById('amtVal').textContent='$'+this.value">
      <div class="val" id="amtVal">$5000</div>
    </div>
    <div class="ctrl-card">
      <label>Total Generated</label>
      <div class="val" id="totalGenerated">0</div>
      <div style="font-size:11px;color:var(--muted);margin-top:4px">orders created</div>
    </div>
  </div>

  <!-- Action Bar -->
  <div class="action-bar">
    <button class="btn btn-primary" id="startBtn" onclick="startGenerator()">▶ Start Live Feed</button>
    <button class="btn btn-danger" id="stopBtn" onclick="stopGenerator()" disabled>⏹ Stop</button>
    <button class="btn btn-success" onclick="generateBatch()">⚡ Generate Batch</button>
    <button class="btn btn-outline" onclick="clearData()">🗑 Clear Data</button>
    <div class="status-bar">
      <div class="status-dot" id="statusDot"></div>
      <span class="status-text" id="statusText">Idle</span>
    </div>
  </div>

  <!-- KPI Row -->
  <div class="kpi-row">
    <div class="kpi c1">
      <div class="kpi-label">Session Revenue</div>
      <div class="kpi-value" id="kpiRevenue">$0</div>
      <div class="kpi-sub">this session</div>
    </div>
    <div class="kpi c2">
      <div class="kpi-label">Orders Generated</div>
      <div class="kpi-value" id="kpiOrders">0</div>
      <div class="kpi-sub">this session</div>
    </div>
    <div class="kpi c3">
      <div class="kpi-label">Avg Order Value</div>
      <div class="kpi-value" id="kpiAvg">$0</div>
      <div class="kpi-sub">per order</div>
    </div>
    <div class="kpi c4">
      <div class="kpi-label">Delivery Rate</div>
      <div class="kpi-value" id="kpiDelivery">0%</div>
      <div class="kpi-sub">delivered orders</div>
    </div>
    <div class="kpi c5">
      <div class="kpi-label">Top Category</div>
      <div class="kpi-value" id="kpiTopCat">—</div>
      <div class="kpi-sub">by revenue</div>
    </div>
  </div>

  <!-- Export Panel -->
  <div class="export-panel">
    <div class="export-info">
      <h3>📤 Push to Dashboard</h3>
      <p>Export generated data and update the EcomIQ dashboard with fresh metrics in real-time.</p>
    </div>
    <div class="export-btns">
      <button class="btn btn-primary" onclick="pushToDashboard()">🚀 Push to Dashboard</button>
      <button class="btn btn-outline" onclick="exportCSV()">⬇ Download CSV</button>
      <button class="btn btn-outline" onclick="exportJSON()">⬇ Download JSON</button>
    </div>
  </div>

  <!-- Live Feed Table + Stats -->
  <div class="grid2">
    <div class="panel">
      <div class="panel-header">
        <div>
          <div class="panel-title">Live Order Feed</div>
          <div class="panel-sub">Real-time generated transactions</div>
        </div>
        <span class="badge badge-live" id="liveBadge">● Idle</span>
      </div>
      <div style="overflow-x:auto;max-height:340px;overflow-y:auto">
        <table>
          <thead><tr><th>#</th><th>Customer</th><th>Category</th><th>Product</th><th>Country</th><th>Payment</th><th>Amount</th><th>Status</th></tr></thead>
          <tbody id="liveTable"></tbody>
        </table>
      </div>
    </div>
    <div class="panel">
      <div class="panel-header">
        <div class="panel-title">Category Breakdown</div>
      </div>
      <div id="catBars"></div>
      <div style="margin-top:20px">
        <div class="panel-title" style="margin-bottom:12px">Payment Methods</div>
        <div id="payBars"></div>
      </div>
    </div>
  </div>

  <!-- Country + Status + Log -->
  <div class="grid3">
    <div class="panel">
      <div class="panel-header"><div class="panel-title">Country Distribution</div></div>
      <div id="countryBars"></div>
    </div>
    <div class="panel">
      <div class="panel-header"><div class="panel-title">Order Status Mix</div></div>
      <div id="statusBars"></div>
    </div>
    <div class="panel">
      <div class="panel-header">
        <div class="panel-title">Generator Log</div>
        <span class="badge badge-gen" id="logCount">0 events</span>
      </div>
      <div class="log-box" id="logBox"></div>
    </div>
  </div>

</div>

<div class="toast" id="toast"></div>

<script>
const CATEGORIES = ['Furniture','Technology','Office Supplies'];
const PRODUCTS = {
  'Furniture':['Chairs','Tables','Bookcases','Sofas','Desks'],
  'Technology':['Phones','Laptops','Accessories','Monitors','Tablets'],
  'Office Supplies':['Binders','Paper','Storage','Labels','Envelopes']
};
const COUNTRIES = ['USA','UK','Australia','Germany','India'];
const PAYMENTS = ['Cash','UPI','Credit Card','Debit Card','Net Banking'];
const STATUSES = ['Delivered','Delivered','Delivered','Delivered','In Transit','In Transit','Delayed','Cancelled'];
const SEGMENTS = ['Corporate','Home Office','Consumer'];

let allData = [];
let sessionRevenue = 0;
let orderCounter = 100000;
let timerID = null;
let logCount = 0;
let catTotals = {Furniture:0,Technology:0,'Office Supplies':0};
let payTotals = {Cash:0,UPI:0,'Credit Card':0,'Debit Card':0,'Net Banking':0};
let countryTotals = {USA:0,UK:0,Australia:0,Germany:0,India:0};
let statusTotals = {Delivered:0,'In Transit':0,Delayed:0,Cancelled:0};

function rand(a,b){return Math.floor(Math.random()*(b-a+1))+a;}
function pick(arr){return arr[rand(0,arr.length-1)];}
function fmtMoney(n){return '$'+n.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});}

function generateOrder(){
  const cat = pick(CATEGORIES);
  const prod = pick(PRODUCTS[cat]);
  const country = pick(COUNTRIES);
  const payment = pick(PAYMENTS);
  const status = pick(STATUSES);
  const maxAmt = parseInt(document.getElementById('maxAmount').value);
  const amount = parseFloat((Math.random()*(maxAmt-50)+50).toFixed(2));
  const custId = 'Cust-'+String(rand(1000,9999));
  const now = new Date();
  const dateStr = now.toISOString().split('T')[0];
  const seg = pick(SEGMENTS);
  const id = ++orderCounter;
  const order = {id,custId,date:dateStr,cat,prod,country,payment,amount,status,seg};
  allData.push(order);
  sessionRevenue += amount;
  catTotals[cat] += amount;
  payTotals[payment] += amount;
  countryTotals[country] += amount;
  statusTotals[status]++;
  return order;
}

function generateBatch(){
  const n = parseInt(document.getElementById('batchSize').value);
  const orders = [];
  for(let i=0;i<n;i++) orders.push(generateOrder());
  document.getElementById('totalGenerated').textContent = allData.length;
  addToTable(orders);
  updateKPIs();
  updateBars();
  addLog(`Generated ${n} orders — Total: ${allData.length}`);
}

function addToTable(orders){
  const tb = document.getElementById('liveTable');
  const statusColor = {Delivered:'green','In Transit':'cyan',Delayed:'orange',Cancelled:'red'};
  for(const o of orders.reverse()){
    const tr = document.createElement('tr');
    tr.className = 'new-row';
    tr.innerHTML = `<td style="color:var(--muted)">#${o.id}</td><td>${o.custId}</td><td>${o.cat}</td><td>${o.prod}</td><td>${o.country}</td><td>${o.payment}</td><td style="color:var(--green);font-weight:600">${fmtMoney(o.amount)}</td><td><span class="pill pill-${statusColor[o.status]||'purple'}">${o.status}</span></td>`;
    if(tb.firstChild) tb.insertBefore(tr,tb.firstChild);
    else tb.appendChild(tr);
  }
  while(tb.children.length > 100) tb.removeChild(tb.lastChild);
}

function updateKPIs(){
  document.getElementById('kpiRevenue').textContent = fmtMoney(sessionRevenue);
  document.getElementById('kpiOrders').textContent = allData.length.toLocaleString();
  document.getElementById('kpiAvg').textContent = allData.length ? fmtMoney(sessionRevenue/allData.length) : '$0';
  const delRate = allData.length ? ((statusTotals['Delivered']/allData.length)*100).toFixed(1)+'%' : '0%';
  document.getElementById('kpiDelivery').textContent = delRate;
  const topCat = Object.entries(catTotals).sort((a,b)=>b[1]-a[1])[0];
  document.getElementById('kpiTopCat').textContent = topCat && topCat[1]>0 ? topCat[0].split(' ')[0] : '—';
}

function renderBars(containerId, totals, colors){
  const el = document.getElementById(containerId);
  const max = Math.max(...Object.values(totals),1);
  el.innerHTML = Object.entries(totals).map(([k,v])=>`
    <div class="progress-row">
      <div class="progress-label"><span>${k}</span><span>${fmtMoney(v)}</span></div>
      <div class="progress-bar"><div class="progress-fill" style="width:${(v/max*100).toFixed(0)}%;background:${colors[k]||'#6366f1'}"></div></div>
    </div>`).join('');
}

const CAT_COLORS = {Furniture:'#6366f1',Technology:'#8b5cf6','Office Supplies':'#06b6d4'};
const PAY_COLORS = {Cash:'#10b981',UPI:'#8b5cf6','Credit Card':'#6366f1','Debit Card':'#06b6d4','Net Banking':'#f59e0b'};
const CTR_COLORS = {USA:'#10b981',UK:'#6366f1',Australia:'#06b6d4',Germany:'#f59e0b',India:'#ec4899'};
const STS_COLORS = {Delivered:'#10b981','In Transit':'#06b6d4',Delayed:'#f59e0b',Cancelled:'#ef4444'};

function updateBars(){
  renderBars('catBars',catTotals,CAT_COLORS);
  renderBars('payBars',payTotals,PAY_COLORS);
  renderBars('countryBars',countryTotals,CTR_COLORS);
  const stsCounts = {};
  for(const [k,v] of Object.entries(statusTotals)) stsCounts[k] = v;
  const maxSts = Math.max(...Object.values(stsCounts),1);
  document.getElementById('statusBars').innerHTML = Object.entries(stsCounts).map(([k,v])=>`
    <div class="progress-row">
      <div class="progress-label"><span>${k}</span><span>${v} orders</span></div>
      <div class="progress-bar"><div class="progress-fill" style="width:${(v/maxSts*100).toFixed(0)}%;background:${STS_COLORS[k]||'#6366f1'}"></div></div>
    </div>`).join('');
}

function addLog(msg){
  const lb = document.getElementById('logBox');
  const now = new Date().toLocaleTimeString();
  const div = document.createElement('div');
  div.className = 'log-entry';
  div.innerHTML = `<span class="ts">[${now}]</span><span>${msg}</span>`;
  lb.insertBefore(div,lb.firstChild);
  logCount++;
  document.getElementById('logCount').textContent = logCount+' events';
}

function startGenerator(){
  const secs = parseInt(document.getElementById('intervalSec').value)*1000;
  document.getElementById('statusDot').classList.add('live');
  document.getElementById('statusText').textContent = 'Live';
  document.getElementById('liveBadge').textContent = '● Live';
  document.getElementById('startBtn').disabled = true;
  document.getElementById('stopBtn').disabled = false;
  addLog('Live feed started');
  timerID = setInterval(()=>generateBatch(), secs);
  generateBatch();
}

function stopGenerator(){
  clearInterval(timerID);
  timerID = null;
  document.getElementById('statusDot').classList.remove('live');
  document.getElementById('statusText').textContent = 'Stopped';
  document.getElementById('liveBadge').textContent = '● Stopped';
  document.getElementById('startBtn').disabled = false;
  document.getElementById('stopBtn').disabled = true;
  addLog('Live feed stopped');
}

function clearData(){
  allData = [];
  sessionRevenue = 0;
  orderCounter = 100000;
  catTotals = {Furniture:0,Technology:0,'Office Supplies':0};
  payTotals = {Cash:0,UPI:0,'Credit Card':0,'Debit Card':0,'Net Banking':0};
  countryTotals = {USA:0,UK:0,Australia:0,Germany:0,India:0};
  statusTotals = {Delivered:0,'In Transit':0,Delayed:0,Cancelled:0};
  document.getElementById('liveTable').innerHTML = '';
  document.getElementById('totalGenerated').textContent = '0';
  updateKPIs();
  updateBars();
  addLog('All data cleared');
}

function showToast(msg){
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.classList.add('show');
  setTimeout(()=>t.classList.remove('show'),3000);
}

function exportCSV(){
  if(!allData.length){showToast('No data to export!');return;}
  const cols = ['Order ID','Customer','Date','Category','Product','Country','Payment','Amount','Status','Segment'];
  const rows = allData.map(o=>[o.id,o.custId,o.date,o.cat,o.prod,o.country,o.payment,o.amount.toFixed(2),o.status,o.seg]);
  const csv = [cols,...rows].map(r=>r.join(',')).join('\n');
  const blob = new Blob([csv],{type:'text/csv'});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'ecomiq_realtime_'+Date.now()+'.csv';
  a.click();
  showToast('✅ CSV downloaded!');
  addLog('CSV exported: '+allData.length+' orders');
}

function exportJSON(){
  if(!allData.length){showToast('No data to export!');return;}
  const blob = new Blob([JSON.stringify(allData,null,2)],{type:'application/json'});
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'ecomiq_realtime_'+Date.now()+'.json';
  a.click();
  showToast('✅ JSON downloaded!');
  addLog('JSON exported: '+allData.length+' orders');
}

function pushToDashboard(){
  if(!allData.length){showToast('Generate data first!');return;}
  try{
    localStorage.setItem('ecomiq_realtime',JSON.stringify({
      orders:allData.length,
      revenue:sessionRevenue,
      catTotals,payTotals,countryTotals,statusTotals,
      lastUpdated:new Date().toISOString()
    }));
    showToast('🚀 Data pushed to dashboard!');
    addLog('Pushed to dashboard: $'+sessionRevenue.toFixed(2)+' revenue, '+allData.length+' orders');
  }catch(e){showToast('Push failed: '+e.message);}
}

updateBars();
updateKPIs();
</script>
</body>
</html>"""

with open("c:/power_bi/demo/data_generator.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Done! data_generator.html written successfully.")
