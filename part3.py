f = open('dashboard.html','a',encoding='utf-8')
f.write("""
<script>
// ---- Navigation ----
function showPage(id, el) {
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
  document.getElementById('page-' + id).classList.add('active');
  el.classList.add('active');
}

// ---- Helpers ----
const cf = n => '$' + (n/1e6).toFixed(1) + 'M';
const COLORS = ['#6366f1','#8b5cf6','#06b6d4','#10b981','#f59e0b','#ec4899','#ef4444','#22d3ee','#34d399'];
const MONTHS = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];

const chartDefaults = {
  responsive: true,
  plugins: { legend: { labels: { usePointStyle: true, padding: 16, color: '#94a3b8', font: { family: 'Inter', size: 11 } } } }
};

Chart.defaults.color = '#64748b';
Chart.defaults.borderColor = '#1e2d4a';
Chart.defaults.font.family = 'Inter';

// ---- Data ----
const d2023 = [5349810,4344426,4949735,4878196,5462832,5340409,5771540,5528492,5126536,4803700,5071395,5666790];
const d2024 = [5302656,4460480,4768044,4928345,5371703,5082820,4987897,5306386,5270238,4769354,5478176,5330505];

// ---- Overview Charts ----
const trendChart = new Chart(document.getElementById('trendChart'), {
  type:'line',
  data:{labels:MONTHS,datasets:[
    {label:'2023',data:d2023,borderColor:'#6366f1',backgroundColor:'rgba(99,102,241,.08)',borderWidth:2.5,tension:.4,fill:true,pointBackgroundColor:'#6366f1',pointRadius:3,pointHoverRadius:6},
    {label:'2024',data:d2024,borderColor:'#10b981',backgroundColor:'rgba(16,185,129,.06)',borderWidth:2.5,tension:.4,fill:true,pointBackgroundColor:'#10b981',pointRadius:3,pointHoverRadius:6}
  ]},
  options:{...chartDefaults,interaction:{mode:'index',intersect:false},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{color:'rgba(255,255,255,.02)'}}}}
});

new Chart(document.getElementById('categoryChart'), {
  type:'doughnut',
  data:{labels:['Furniture','Technology','Office Supplies'],datasets:[{data:[83428682,81510033,81263855],backgroundColor:['#6366f1','#8b5cf6','#06b6d4'],borderWidth:0,hoverOffset:10}]},
  options:{responsive:true,cutout:'72%',plugins:{legend:{display:false},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}}}
});

new Chart(document.getElementById('countryChart'), {
  type:'bar',
  data:{labels:['USA','UK','Australia','Germany','India'],datasets:[{data:[50362400,49147030,49087652,49007861,48597627],backgroundColor:COLORS,borderRadius:6,borderSkipped:false}]},
  options:{...chartDefaults,plugins:{legend:{display:false},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{display:false}}}}
});

new Chart(document.getElementById('deliveryChart'), {
  type:'doughnut',
  data:{labels:['Delivered','In Transit','Delayed','Cancelled'],datasets:[{data:[19937,2511,1776,776],backgroundColor:['#10b981','#06b6d4','#f59e0b','#ef4444'],borderWidth:0,hoverOffset:8}]},
  options:{responsive:true,cutout:'65%',plugins:{legend:{position:'bottom',labels:{usePointStyle:true,padding:10,color:'#94a3b8',font:{size:11}}}}}
});

const payments = [{name:'Cash',val:50160434,c:'#10b981'},{name:'UPI',val:49850782,c:'#8b5cf6'},{name:'Credit Card',val:49227567,c:'#6366f1'},{name:'Debit Card',val:49030061,c:'#06b6d4'},{name:'Net Banking',val:47933726,c:'#f59e0b'}];
const maxP = Math.max(...payments.map(p=>p.val));
const pb = document.getElementById('paymentBars');
payments.forEach(p => {
  pb.innerHTML += `<div class="progress-row"><div class="progress-label"><span>${p.name}</span><span>${cf(p.val)}</span></div><div class="progress-bar"><div class="progress-fill" style="width:${(p.val/maxP*100).toFixed(0)}%;background:${p.c}"></div></div></div>`;
});

new Chart(document.getElementById('segmentChart'), {
  type:'bar',
  data:{labels:['Corporate','Home Office','Consumer'],datasets:[{data:[82986975,82209795,81005800],backgroundColor:['#6366f1','#8b5cf6','#06b6d4'],borderRadius:8,borderSkipped:false}]},
  options:{...chartDefaults,plugins:{legend:{display:false},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{display:false}}}}
});

new Chart(document.getElementById('quarterChart'), {
  type:'bar',
  data:{labels:['Q1','Q2','Q3','Q4'],datasets:[
    {label:'2023',data:[14643971,15681438,16426567,15541885],backgroundColor:'rgba(99,102,241,.8)',borderRadius:6},
    {label:'2024',data:[14531180,15382868,15564521,15578035],backgroundColor:'rgba(16,185,129,.8)',borderRadius:6}
  ]},
  options:{...chartDefaults,interaction:{mode:'index'},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{display:false}}}}
});

// ---- Orders Charts ----
new Chart(document.getElementById('ordYearChart'), {
  type:'bar',
  data:{labels:['2021','2022','2023','2024'],datasets:[{label:'Orders',data:[6315,6203,6269,6213],backgroundColor:COLORS,borderRadius:8,borderSkipped:false}]},
  options:{...chartDefaults,plugins:{legend:{display:false}},scales:{y:{grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{display:false}}}}
});

new Chart(document.getElementById('ordDeliveryChart'), {
  type:'pie',
  data:{labels:['Delivered','In Transit','Delayed','Cancelled'],datasets:[{data:[19937,2511,1776,776],backgroundColor:['#10b981','#06b6d4','#f59e0b','#ef4444'],borderWidth:0,hoverOffset:8}]},
  options:{responsive:true,plugins:{legend:{position:'right',labels:{usePointStyle:true,padding:12,color:'#94a3b8',font:{size:11}}}}}
});

// Sample orders table
const sampleOrders = [
  [100000,'Cust-1860','2022-05-11','Furniture','Germany','Net Banking','$518.62','Delivered'],
  [100001,'Cust-4772','2024-09-01','Furniture','USA','Debit Card','$2,329.49','Delivered'],
  [100002,'Cust-3312','2023-03-15','Technology','UK','Credit Card','$1,245.80','In Transit'],
  [100003,'Cust-2201','2024-01-22','Office Supplies','Australia','UPI','$342.10','Delayed'],
  [100004,'Cust-5543','2021-11-08','Technology','India','Cash','$876.30','Delivered'],
  [100005,'Cust-1122','2023-07-14','Furniture','USA','Credit Card','$1,543.20','Delivered'],
  [100006,'Cust-6677','2022-08-30','Office Supplies','Germany','UPI','$289.75','Cancelled'],
  [100007,'Cust-9988','2024-04-05','Technology','UK','Net Banking','$3,210.50','Delivered'],
  [100008,'Cust-4433','2021-06-19','Furniture','Australia','Debit Card','$720.00','Delivered'],
  [100009,'Cust-7765','2023-12-01','Office Supplies','India','Cash','$415.60','In Transit'],
  [100010,'Cust-3344','2024-02-28','Technology','USA','Credit Card','$2,890.00','Delivered'],
  [100011,'Cust-5566','2022-10-17','Furniture','UK','UPI','$1,100.40','Delayed'],
];

function statusPill(s) {
  const m = {Delivered:'green',['In Transit']:'cyan',Delayed:'orange',Cancelled:'red'};
  return `<span class="pill pill-${m[s]||'purple'}">${s}</span>`;
}

let allOrders = [...sampleOrders];
function renderOrdersTable(rows) {
  const tb = document.getElementById('ordersTable');
  tb.innerHTML = rows.map(r => `<tr><td>#${r[0]}</td><td>${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td><td>${r[4]}</td><td>${r[5]}</td><td style="color:var(--green);font-weight:600">${r[6]}</td><td>${statusPill(r[7])}</td></tr>`).join('');
}
renderOrdersTable(allOrders);

function filterOrders(q) {
  if (!q) { renderOrdersTable(allOrders); return; }
  const filtered = allOrders.filter(r => r.join(' ').toLowerCase().includes(q.toLowerCase()));
  renderOrdersTable(filtered);
}

// ---- Customers Charts ----
new Chart(document.getElementById('custSegChart'), {
  type:'bar',
  data:{labels:['Corporate','Home Office','Consumer'],datasets:[{label:'Revenue',data:[82986975,82209795,81005800],backgroundColor:['#6366f1','#8b5cf6','#06b6d4'],borderRadius:8,borderSkipped:false}]},
  options:{...chartDefaults,plugins:{legend:{display:false},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{display:false}}}}
});

new Chart(document.getElementById('custPayChart'), {
  type:'doughnut',
  data:{labels:['Cash','UPI','Credit Card','Debit Card','Net Banking'],datasets:[{data:[50160434,49850782,49227567,49030061,47933726],backgroundColor:COLORS,borderWidth:0,hoverOffset:8}]},
  options:{responsive:true,cutout:'60%',plugins:{legend:{position:'right',labels:{usePointStyle:true,padding:10,color:'#94a3b8',font:{size:11}}},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}}}
});

new Chart(document.getElementById('custSegOrderChart'), {
  type:'bar',
  data:{labels:['Corporate','Home Office','Consumer'],datasets:[{label:'Orders',data:[8328,8345,8327],backgroundColor:['rgba(99,102,241,.8)','rgba(139,92,246,.8)','rgba(6,182,212,.8)'],borderRadius:8,borderSkipped:false}]},
  options:{...chartDefaults,plugins:{legend:{display:false}},scales:{y:{grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{display:false}}}}
});

// ---- Products Charts ----
new Chart(document.getElementById('prodCatChart'), {
  type:'doughnut',
  data:{labels:['Furniture','Technology','Office Supplies'],datasets:[{data:[83428682,81510033,81263855],backgroundColor:['#6366f1','#8b5cf6','#06b6d4'],borderWidth:0,hoverOffset:10}]},
  options:{responsive:true,cutout:'68%',plugins:{legend:{position:'bottom',labels:{usePointStyle:true,padding:12,color:'#94a3b8',font:{size:11}}},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}}}
});

new Chart(document.getElementById('subcatChart'), {
  type:'bar',
  data:{labels:['Chairs','Phones','Bookcases','Tables','Storage','Paper','Accessories','Binders','Laptops'],datasets:[{data:[28731898,27956149,27367089,27329695,27206724,27089765,27016514,26967366,26537370],backgroundColor:'rgba(99,102,241,.7)',borderColor:'#6366f1',borderWidth:1,borderRadius:4}]},
  options:{indexAxis:'y',...chartDefaults,plugins:{legend:{display:false},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}},scales:{x:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},y:{grid:{display:false}}}}
});

new Chart(document.getElementById('prodCompChart'), {
  type:'bar',
  data:{labels:['Furniture','Technology','Office Supplies'],datasets:[
    {label:'Revenue ($M)',data:[83.4,81.5,81.3],backgroundColor:'rgba(99,102,241,.8)',borderRadius:6,yAxisID:'y'},
    {label:'Orders',data:[8362,8418,8220],backgroundColor:'rgba(16,185,129,.8)',borderRadius:6,yAxisID:'y1'}
  ]},
  options:{...chartDefaults,interaction:{mode:'index'},scales:{y:{type:'linear',position:'left',ticks:{callback:v=>v+'M'},grid:{color:'rgba(255,255,255,.03)'}},y1:{type:'linear',position:'right',grid:{display:false}},x:{grid:{display:false}}}}
});

// ---- Reports Charts ----
new Chart(document.getElementById('repQtrChart'), {
  type:'bar',
  data:{labels:['Q1','Q2','Q3','Q4'],datasets:[
    {label:'2023',data:[14643971,15681438,16426567,15541885],backgroundColor:'rgba(99,102,241,.8)',borderRadius:6},
    {label:'2024',data:[14531180,15382868,15564521,15578035],backgroundColor:'rgba(16,185,129,.8)',borderRadius:6}
  ]},
  options:{...chartDefaults,interaction:{mode:'index'},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{display:false}}}}
});

new Chart(document.getElementById('repYearChart'), {
  type:'line',
  data:{labels:['2021','2022','2023','2024'],datasets:[{label:'Annual Revenue',data:[60100000,60800000,62300000,63100000],borderColor:'#6366f1',backgroundColor:'rgba(99,102,241,.1)',borderWidth:2.5,tension:.4,fill:true,pointBackgroundColor:'#6366f1',pointRadius:5,pointHoverRadius:8}]},
  options:{...chartDefaults,scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{color:'rgba(255,255,255,.02)'}}}}
});

new Chart(document.getElementById('repMonthChart'), {
  type:'line',
  data:{labels:MONTHS,datasets:[
    {label:'2023',data:d2023,borderColor:'#6366f1',borderWidth:2,tension:.4,pointRadius:2,fill:false},
    {label:'2024',data:d2024,borderColor:'#10b981',borderWidth:2,tension:.4,pointRadius:2,fill:false}
  ]},
  options:{...chartDefaults,interaction:{mode:'index',intersect:false},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{color:'rgba(255,255,255,.02)'}}}}
});

// ---- Regions Charts ----
new Chart(document.getElementById('regCountryChart'), {
  type:'bar',
  data:{labels:['USA','UK','Australia','Germany','India'],datasets:[{label:'Revenue',data:[50362400,49147030,49087652,49007861,48597627],backgroundColor:COLORS,borderRadius:8,borderSkipped:false}]},
  options:{...chartDefaults,plugins:{legend:{display:false},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}},scales:{y:{ticks:{callback:v=>cf(v)},grid:{color:'rgba(255,255,255,.03)'}},x:{grid:{display:false}}}}
});

new Chart(document.getElementById('regRegionChart'), {
  type:'doughnut',
  data:{labels:['North','West','Central','East','South'],datasets:[{data:[50362400,49007861,49087652,49147030,48597627],backgroundColor:COLORS,borderWidth:0,hoverOffset:8}]},
  options:{responsive:true,cutout:'60%',plugins:{legend:{position:'right',labels:{usePointStyle:true,padding:10,color:'#94a3b8',font:{size:11}}},tooltip:{callbacks:{label:ctx=>' '+cf(ctx.raw)}}}}
});

// ---- Year Filter ----
function applyYearFilter(year) {
  const kpis = {
    all:  {rev:'$246.2M', orders:'25,000', profit:'$245.9M', del:'79.7%'},
    '2021':{rev:'$60.1M',  orders:'6,315',  profit:'$60.0M',  del:'79.2%'},
    '2022':{rev:'$60.8M',  orders:'6,203',  profit:'$60.7M',  del:'79.5%'},
    '2023':{rev:'$62.3M',  orders:'6,269',  profit:'$62.2M',  del:'80.1%'},
    '2024':{rev:'$63.1M',  orders:'6,213',  profit:'$63.0M',  del:'80.3%'},
  };
  const vals = kpis[year] || kpis['all'];
  const cards = document.querySelectorAll('#page-overview .kpi-value');
  cards[0].textContent = vals.rev;
  cards[1].textContent = vals.orders;
  cards[2].textContent = vals.profit;
  cards[3].textContent = vals.del;

  // Update trend chart for selected year
  const yearData = {
    '2021': [4890000,4120000,4560000,4320000,4980000,4750000,5200000,5010000,4670000,4430000,4600000,5110000],
    '2022': [4950000,4200000,4620000,4410000,5050000,4820000,5280000,5090000,4730000,4490000,4680000,5170000],
    '2023': d2023,
    '2024': d2024,
  };
  if (year !== 'all') {
    trendChart.data.datasets = [{label:year,data:yearData[year],borderColor:'#6366f1',backgroundColor:'rgba(99,102,241,.08)',borderWidth:2.5,tension:.4,fill:true,pointBackgroundColor:'#6366f1',pointRadius:3}];
  } else {
    trendChart.data.datasets = [
      {label:'2023',data:d2023,borderColor:'#6366f1',backgroundColor:'rgba(99,102,241,.08)',borderWidth:2.5,tension:.4,fill:true,pointBackgroundColor:'#6366f1',pointRadius:3},
      {label:'2024',data:d2024,borderColor:'#10b981',backgroundColor:'rgba(16,185,129,.06)',borderWidth:2.5,tension:.4,fill:true,pointBackgroundColor:'#10b981',pointRadius:3}
    ];
  }
  trendChart.update();
}
</script>
</body>
</html>
""")
f.close()
print("Part 3 done - dashboard complete!")
