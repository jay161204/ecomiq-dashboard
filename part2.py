f = open('dashboard.html','a',encoding='utf-8')
f.write("""
<nav class="sidebar">
  <div class="logo"><h2>📊 EcomIQ</h2><p>E-Commerce Analytics</p></div>
  <span class="nav-section">Main</span>
  <div class="nav-item active" onclick="showPage('overview',this)"><span class="icon">🏠</span>Overview</div>
  <div class="nav-item" onclick="showPage('orders',this)"><span class="icon">📦</span>Orders</div>
  <div class="nav-item" onclick="showPage('customers',this)"><span class="icon">👥</span>Customers</div>
  <div class="nav-item" onclick="showPage('products',this)"><span class="icon">🛍️</span>Products</div>
  <span class="nav-section">Analytics</span>
  <div class="nav-item" onclick="showPage('reports',this)"><span class="icon">📈</span>Reports</div>
  <div class="nav-item" onclick="showPage('regions',this)"><span class="icon">🌍</span>Regions</div>
  <div class="sidebar-footer">
    <div class="avatar">A</div>
    <div><div style="font-size:13px;font-weight:600">Admin User</div><div style="font-size:11px;color:var(--muted)">admin@ecomiq.io</div></div>
  </div>
</nav>

<main class="main">

<!-- ===== OVERVIEW PAGE ===== -->
<div id="page-overview" class="page active">
  <div class="topbar">
    <div class="topbar-left"><h1>Sales Overview</h1><p>E-Commerce Performance · 2021–2024</p></div>
    <div class="topbar-right">
      <button class="btn">📅 <select id="yearFilter" onchange="applyYearFilter(this.value)"><option value="all">All Years</option><option value="2021">2021</option><option value="2022">2022</option><option value="2023">2023</option><option value="2024">2024</option></select></button>
      <button class="btn" onclick="alert('Exporting report...')">⬇️ Export</button>
    </div>
  </div>
  <div class="kpi-grid">
    <div class="kpi-card c1"><div class="kpi-icon">💰</div><div class="kpi-label">Total Revenue</div><div class="kpi-value">$246.2M</div><div class="kpi-badge up">▲ 4.2% YoY</div></div>
    <div class="kpi-card c2"><div class="kpi-icon">📦</div><div class="kpi-label">Total Orders</div><div class="kpi-value">25,000</div><div class="kpi-badge up">▲ 3.1% YoY</div></div>
    <div class="kpi-card c3"><div class="kpi-icon">📈</div><div class="kpi-label">Net Profit</div><div class="kpi-value">$245.9M</div><div class="kpi-badge up">▲ 5.7% YoY</div></div>
    <div class="kpi-card c4"><div class="kpi-icon">🚚</div><div class="kpi-label">Delivery Rate</div><div class="kpi-value">79.7%</div><div class="kpi-badge up">▲ 1.2% YoY</div></div>
  </div>
  <div class="charts-row r21">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Monthly Revenue Trend</div><div class="chart-sub">2023 vs 2024 comparison</div></div><span class="badge badge-green">Live Data</span></div>
      <canvas id="trendChart" height="100"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Category Split</div><div class="chart-sub">Revenue by category</div></div></div>
      <canvas id="categoryChart" height="200"></canvas>
      <div class="legend-row">
        <div class="leg"><div class="leg-dot" style="background:#6366f1"></div>Furniture</div>
        <div class="leg"><div class="leg-dot" style="background:#8b5cf6"></div>Technology</div>
        <div class="leg"><div class="leg-dot" style="background:#06b6d4"></div>Office Supplies</div>
      </div>
    </div>
  </div>
  <div class="charts-row r3">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Revenue by Country</div><div class="chart-sub">Top 5 markets</div></div></div>
      <canvas id="countryChart" height="200"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Delivery Status</div><div class="chart-sub">Order fulfillment</div></div></div>
      <canvas id="deliveryChart" height="200"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Payment Methods</div><div class="chart-sub">Revenue share</div></div></div>
      <div class="progress-list" id="paymentBars"></div>
    </div>
  </div>
  <div class="charts-row r2">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Customer Segments</div><div class="chart-sub">Revenue by segment</div></div></div>
      <canvas id="segmentChart" height="160"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Quarterly Performance</div><div class="chart-sub">2023 vs 2024</div></div><span class="badge badge-orange">YoY</span></div>
      <canvas id="quarterChart" height="160"></canvas>
    </div>
  </div>
</div>

<!-- ===== ORDERS PAGE ===== -->
<div id="page-orders" class="page">
  <div class="topbar">
    <div class="topbar-left"><h1>Orders</h1><p>25,000 total orders · 2021–2024</p></div>
    <div class="topbar-right">
      <input class="search-bar" id="orderSearch" placeholder="🔍 Search orders..." oninput="filterOrders(this.value)">
      <button class="btn">⬇️ Export</button>
    </div>
  </div>
  <div class="kpi-grid">
    <div class="kpi-card c1"><div class="kpi-icon">✅</div><div class="kpi-label">Delivered</div><div class="kpi-value">19,937</div><div class="kpi-badge up">79.7%</div></div>
    <div class="kpi-card c4"><div class="kpi-icon">🔄</div><div class="kpi-label">In Transit</div><div class="kpi-value">2,511</div><div class="kpi-badge up">10.0%</div></div>
    <div class="kpi-card c3"><div class="kpi-icon">⏱️</div><div class="kpi-label">Delayed</div><div class="kpi-value">1,776</div><div class="kpi-badge down">7.1%</div></div>
    <div class="kpi-card c5"><div class="kpi-icon">❌</div><div class="kpi-label">Cancelled</div><div class="kpi-value">776</div><div class="kpi-badge down">3.1%</div></div>
  </div>
  <div class="charts-row r2">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Orders by Year</div><div class="chart-sub">Annual order volume</div></div></div>
      <canvas id="ordYearChart" height="180"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Delivery Breakdown</div><div class="chart-sub">Status distribution</div></div></div>
      <canvas id="ordDeliveryChart" height="180"></canvas>
    </div>
  </div>
  <div class="chart-card">
    <div class="chart-header"><div><div class="chart-title">Recent Orders</div><div class="chart-sub">Sample transactions</div></div><span class="badge badge-blue">Live Feed</span></div>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Order ID</th><th>Customer</th><th>Date</th><th>Category</th><th>Country</th><th>Payment</th><th>Amount</th><th>Status</th></tr></thead>
        <tbody id="ordersTable"></tbody>
      </table>
    </div>
  </div>
</div>

<!-- ===== CUSTOMERS PAGE ===== -->
<div id="page-customers" class="page">
  <div class="topbar">
    <div class="topbar-left"><h1>Customers</h1><p>Segmentation and behavior analysis</p></div>
    <div class="topbar-right"><button class="btn" onclick="alert('Customer report exported!')">⬇️ Export Report</button></div>
  </div>
  <div class="kpi-grid">
    <div class="kpi-card c1"><div class="kpi-icon">🏢</div><div class="kpi-label">Corporate</div><div class="kpi-value">8,328</div><div class="kpi-badge up">$83.0M rev</div></div>
    <div class="kpi-card c2"><div class="kpi-icon">🏠</div><div class="kpi-label">Home Office</div><div class="kpi-value">8,345</div><div class="kpi-badge up">$82.2M rev</div></div>
    <div class="kpi-card c3"><div class="kpi-icon">👤</div><div class="kpi-label">Consumer</div><div class="kpi-value">8,327</div><div class="kpi-badge up">$81.0M rev</div></div>
    <div class="kpi-card c4"><div class="kpi-icon">💳</div><div class="kpi-label">Top Payment</div><div class="kpi-value">Cash</div><div class="kpi-badge up">$50.2M</div></div>
  </div>
  <div class="charts-row r2">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Segment Revenue</div><div class="chart-sub">Revenue per customer segment</div></div></div>
      <canvas id="custSegChart" height="200"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Payment Preferences</div><div class="chart-sub">Revenue by payment mode</div></div></div>
      <canvas id="custPayChart" height="200"></canvas>
    </div>
  </div>
  <div class="charts-row r2">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Orders per Segment</div><div class="chart-sub">Volume breakdown</div></div></div>
      <canvas id="custSegOrderChart" height="200"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Key Metrics by Segment</div></div></div>
      <div style="margin-top:8px">
        <table>
          <thead><tr><th>Segment</th><th>Orders</th><th>Revenue</th><th>Avg Order Value</th><th>Share</th></tr></thead>
          <tbody>
            <tr><td>Corporate</td><td>8,328</td><td>$83.0M</td><td>$9,965</td><td><span class="pill pill-purple">33.7%</span></td></tr>
            <tr><td>Home Office</td><td>8,345</td><td>$82.2M</td><td>$9,851</td><td><span class="pill pill-cyan">33.4%</span></td></tr>
            <tr><td>Consumer</td><td>8,327</td><td>$81.0M</td><td>$9,728</td><td><span class="pill pill-green">32.9%</span></td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</div>

<!-- ===== PRODUCTS PAGE ===== -->
<div id="page-products" class="page">
  <div class="topbar">
    <div class="topbar-left"><h1>Products</h1><p>Category and sub-category performance</p></div>
    <div class="topbar-right"><button class="btn" onclick="alert('Product report exported!')">⬇️ Export</button></div>
  </div>
  <div class="kpi-grid">
    <div class="kpi-card c1"><div class="kpi-icon">🪑</div><div class="kpi-label">Furniture</div><div class="kpi-value">$83.4M</div><div class="kpi-badge up">8,362 orders</div></div>
    <div class="kpi-card c2"><div class="kpi-icon">💻</div><div class="kpi-label">Technology</div><div class="kpi-value">$81.5M</div><div class="kpi-badge up">8,418 orders</div></div>
    <div class="kpi-card c3"><div class="kpi-icon">📎</div><div class="kpi-label">Office Supplies</div><div class="kpi-value">$81.3M</div><div class="kpi-badge up">8,220 orders</div></div>
    <div class="kpi-card c4"><div class="kpi-icon">🏆</div><div class="kpi-label">Top Product</div><div class="kpi-value">Chairs</div><div class="kpi-badge up">$28.7M</div></div>
  </div>
  <div class="charts-row r2">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Category Revenue</div><div class="chart-sub">Donut breakdown</div></div></div>
      <canvas id="prodCatChart" height="220"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Top Sub-Categories</div><div class="chart-sub">By revenue generated</div></div></div>
      <canvas id="subcatChart" height="220"></canvas>
    </div>
  </div>
  <div class="chart-card">
    <div class="chart-header"><div><div class="chart-title">Category Comparison</div><div class="chart-sub">Orders vs Revenue</div></div></div>
    <canvas id="prodCompChart" height="80"></canvas>
  </div>
</div>

<!-- ===== REPORTS PAGE ===== -->
<div id="page-reports" class="page">
  <div class="topbar">
    <div class="topbar-left"><h1>Reports</h1><p>Yearly and quarterly performance analysis</p></div>
    <div class="topbar-right"><button class="btn" onclick="alert('Full report downloaded!')">⬇️ Download Report</button><button class="btn" onclick="alert('Report scheduled!')">🗓️ Schedule</button></div>
  </div>
  <div class="kpi-grid">
    <div class="kpi-card c1"><div class="kpi-icon">📅</div><div class="kpi-label">2021 Revenue</div><div class="kpi-value">$60.1M</div><div class="kpi-badge up">Baseline</div></div>
    <div class="kpi-card c2"><div class="kpi-icon">📅</div><div class="kpi-label">2022 Revenue</div><div class="kpi-value">$60.8M</div><div class="kpi-badge up">▲ 1.2%</div></div>
    <div class="kpi-card c3"><div class="kpi-icon">📅</div><div class="kpi-label">2023 Revenue</div><div class="kpi-value">$62.3M</div><div class="kpi-badge up">▲ 2.5%</div></div>
    <div class="kpi-card c4"><div class="kpi-icon">📅</div><div class="kpi-label">2024 Revenue</div><div class="kpi-value">$63.1M</div><div class="kpi-badge up">▲ 1.3%</div></div>
  </div>
  <div class="charts-row r2">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Quarterly Revenue 2023 vs 2024</div><div class="chart-sub">Side-by-side comparison</div></div><span class="badge badge-orange">YoY</span></div>
      <canvas id="repQtrChart" height="200"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Annual Revenue Growth</div><div class="chart-sub">Year-over-year trend</div></div></div>
      <canvas id="repYearChart" height="200"></canvas>
    </div>
  </div>
  <div class="chart-card">
    <div class="chart-header"><div><div class="chart-title">Monthly Revenue — All Years</div><div class="chart-sub">Multi-year monthly breakdown</div></div></div>
    <canvas id="repMonthChart" height="90"></canvas>
  </div>
</div>

<!-- ===== REGIONS PAGE ===== -->
<div id="page-regions" class="page">
  <div class="topbar">
    <div class="topbar-left"><h1>Regions</h1><p>Geographic performance breakdown</p></div>
    <div class="topbar-right"><button class="btn" onclick="alert('Region report exported!')">⬇️ Export</button></div>
  </div>
  <div class="kpi-grid">
    <div class="kpi-card c2"><div class="kpi-icon">🇺🇸</div><div class="kpi-label">USA</div><div class="kpi-value">$50.4M</div><div class="kpi-badge up">5,029 orders</div></div>
    <div class="kpi-card c1"><div class="kpi-icon">🇬🇧</div><div class="kpi-label">UK</div><div class="kpi-value">$49.1M</div><div class="kpi-badge up">5,005 orders</div></div>
    <div class="kpi-card c4"><div class="kpi-icon">🇦🇺</div><div class="kpi-label">Australia</div><div class="kpi-value">$49.1M</div><div class="kpi-badge up">5,020 orders</div></div>
    <div class="kpi-card c3"><div class="kpi-icon">🇩🇪</div><div class="kpi-label">Germany</div><div class="kpi-value">$49.0M</div><div class="kpi-badge up">5,045 orders</div></div>
  </div>
  <div class="charts-row r2">
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Revenue by Country</div><div class="chart-sub">All 5 markets</div></div></div>
      <canvas id="regCountryChart" height="220"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-header"><div><div class="chart-title">Revenue by Region</div><div class="chart-sub">North/South/East/West/Central</div></div></div>
      <canvas id="regRegionChart" height="220"></canvas>
    </div>
  </div>
  <div class="chart-card">
    <div class="chart-header"><div><div class="chart-title">Country Performance Summary</div></div></div>
    <div class="table-wrap">
      <table>
        <thead><tr><th>Country</th><th>Orders</th><th>Revenue</th><th>Avg Order Value</th><th>Market Share</th></tr></thead>
        <tbody>
          <tr><td>🇺🇸 USA</td><td>5,029</td><td>$50.4M</td><td>$10,014</td><td><span class="pill pill-green">20.4%</span></td></tr>
          <tr><td>🇬🇧 UK</td><td>5,005</td><td>$49.1M</td><td>$9,820</td><td><span class="pill pill-cyan">20.0%</span></td></tr>
          <tr><td>🇦🇺 Australia</td><td>5,020</td><td>$49.1M</td><td>$9,778</td><td><span class="pill pill-purple">19.9%</span></td></tr>
          <tr><td>🇩🇪 Germany</td><td>5,045</td><td>$49.0M</td><td>$9,714</td><td><span class="pill pill-orange">19.9%</span></td></tr>
          <tr><td>🇮🇳 India</td><td>4,901</td><td>$48.6M</td><td>$9,916</td><td><span class="pill pill-red">19.7%</span></td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>

</main>
""")
f.close()
print("Part 2 done")
