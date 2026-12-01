html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Internal Cable Costing Standard — 1.1 kV / 3.3 kV / 33 kV (CU & AL)</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    body { font-family: 'Inter', system-ui, -apple-system, sans-serif; background-color: #f1f5f9; color: #0f172a; }
    .num { font-variant-numeric: tabular-nums; }
    .input-editable { background-color: #fffbeb; border-color: #f59e0b; color: #78350f; font-weight: 600; }
    .input-editable:focus { outline: none; border-color: #1b365d; box-shadow: 0 0 0 2px rgba(27, 54, 93, 0.2); }
    .input-override { background-color: #fef3c7; border-color: #d97706; color: #78350f; font-weight: 600; }
    .tab-active { background-color: #1b365d; color: #ffffff; border-color: #1b365d; }
    .tab-inactive { background-color: #ffffff; color: #334155; border-color: #cbd5e1; }
    .tab-inactive:hover { background-color: #f8fafc; }
    @media print { .no-print { display: none !important; } body { background: #fff; } }
  </style>
</head>
<body class="min-h-screen flex flex-col">

  <!-- Top Header & Live Market Ticker -->
  <header class="bg-[#1B365D] text-white shadow-md">
    <div class="max-w-7xl mx-auto px-4 py-4 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4">
      <div>
        <div class="flex items-center gap-2.5">
          <span class="bg-[#2C6E7F] text-xs font-bold uppercase tracking-wider px-2.5 py-1 rounded">IS 7098 / IS 8130 / IS 3975</span>
          <span id="fxStatusBadge" class="bg-emerald-700/80 text-emerald-100 text-xs font-medium px-2.5 py-1 rounded">Daily Market Sync Ready</span>
        </div>
        <h1 class="text-xl sm:text-2xl font-bold mt-1.5 tracking-tight">Internal Cable Costing Standard — 1.1 kV, 3.3 kV & 33 kV</h1>
        <p class="text-slate-300 text-xs sm:text-sm mt-0.5">CU & AL Power Cables • Armoured / Unarmoured • Flat Strip & Round Wire • XLPE / TR-XLPE / PVC</p>
      </div>

      <!-- Live Commodity & FX Bar -->
      <div class="bg-[#132744] border border-slate-700 rounded-lg p-3 flex flex-wrap items-center gap-4 text-xs sm:text-sm">
        <div>
          <span class="text-slate-400 block text-[11px] uppercase">USD / INR Spot</span>
          <span id="tickerFx" class="font-bold text-amber-300 num text-base">₹94.00</span>
        </div>
        <div class="h-8 w-px bg-slate-700"></div>
        <div>
          <span class="text-slate-400 block text-[11px] uppercase">LME Aluminium</span>
          <span id="tickerAl" class="font-bold text-sky-300 num text-base">$2,824 / MT</span>
        </div>
        <div class="h-8 w-px bg-slate-700"></div>
        <div>
          <span class="text-slate-400 block text-[11px] uppercase">LME Copper</span>
          <span id="tickerCu" class="font-bold text-orange-300 num text-base">$9,200 / MT</span>
        </div>
        <div class="h-8 w-px bg-slate-700 hidden sm:block"></div>
        <div class="flex flex-col gap-1 no-print">
          <button id="syncFxBtn" onclick="syncDailyRates()" class="bg-[#2C6E7F] hover:bg-[#235967] text-white font-semibold px-3 py-1.5 rounded text-xs transition flex items-center gap-1.5 cursor-pointer">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path></svg>
            Sync Daily USD/INR
          </button>
          <span id="lastUpdatedText" class="text-[10px] text-slate-400 text-right">Auto-syncs daily</span>
        </div>
      </div>
    </div>
  </header>

  <!-- Navigation Tabs -->
  <div class="max-w-7xl w-full mx-auto px-4 pt-5 no-print">
    <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-300 pb-3">
      <div class="flex flex-wrap gap-2">
        <button id="btnTabCalc" onclick="switchTab('calc')" class="tab-active px-4 py-2 rounded-md text-sm font-semibold border transition cursor-pointer">1. Costing Calculator</button>
        <button id="btnTabMatrix" onclick="switchTab('matrix')" class="tab-inactive px-4 py-2 rounded-md text-sm font-semibold border transition cursor-pointer">2. Ready Reckoner (1.1 kV & 33 kV)</button>
        <button id="btnTabStd" onclick="switchTab('std')" class="tab-inactive px-4 py-2 rounded-md text-sm font-semibold border transition cursor-pointer">3. IS 7098 / IS 8130 Master</button>
      </div>
      <div class="flex gap-2">
        <button onclick="exportQuoteCSV()" class="bg-white hover:bg-slate-50 text-slate-700 border border-slate-300 px-3 py-1.5 rounded-md text-xs font-semibold shadow-xs cursor-pointer">Export CSV Quote</button>
        <button onclick="window.print()" class="bg-white hover:bg-slate-50 text-slate-700 border border-slate-300 px-3 py-1.5 rounded-md text-xs font-semibold shadow-xs cursor-pointer">Print / Save PDF</button>
      </div>
    </div>
  </div>

  <!-- Main Content -->
  <main class="max-w-7xl w-full mx-auto px-4 py-5 flex-1">

    <!-- ==================== TAB 1: CALCULATOR ==================== -->
    <div id="tabCalc" class="space-y-6">

      <!-- KPI Cards -->
      <div class="grid grid-cols-2 lg:grid-cols-5 gap-3.5">
        <div class="bg-emerald-50 border border-emerald-200 rounded-lg p-4 shadow-xs">
          <div class="text-xs font-semibold text-emerald-800 uppercase">Ex-Works Rate</div>
          <div id="kpiExWorksM" class="text-2xl font-bold text-emerald-900 num mt-1">₹0.00 / m</div>
          <div id="kpiExWorksKm" class="text-xs text-emerald-700 num mt-0.5">₹0 / km (Excl. GST)</div>
        </div>
        <div class="bg-white border border-slate-200 rounded-lg p-4 shadow-xs">
          <div class="text-xs font-semibold text-slate-500 uppercase">FOR / Delivered Rate</div>
          <div id="kpiForM" class="text-2xl font-bold text-[#1B365D] num mt-1">₹0.00 / m</div>
          <div id="kpiFreightNote" class="text-xs text-slate-500 num mt-0.5">Incl. Freight</div>
        </div>
        <div class="bg-white border border-slate-200 rounded-lg p-4 shadow-xs">
          <div class="text-xs font-semibold text-slate-500 uppercase">Total Order Value</div>
          <div id="kpiOrderVal" class="text-2xl font-bold text-slate-900 num mt-1">₹0</div>
          <div id="kpiOrderQty" class="text-xs text-slate-500 num mt-0.5">For 1.00 km</div>
        </div>
        <div class="bg-white border border-slate-200 rounded-lg p-4 shadow-xs">
          <div class="text-xs font-semibold text-slate-500 uppercase">Net Cable Weight</div>
          <div id="kpiTotalWt" class="text-2xl font-bold text-slate-900 num mt-1">0 kg/km</div>
          <div id="kpiCondShare" class="text-xs text-slate-500 num mt-0.5">Conductor Share: 0.0%</div>
        </div>
        <div class="bg-white border border-slate-200 rounded-lg p-4 shadow-xs col-span-2 lg:col-span-1">
          <div class="text-xs font-semibold text-slate-500 uppercase">Approx. Overall Dia</div>
          <div id="kpiOD" class="text-2xl font-bold text-[#2C6E7F] num mt-1">0.0 mm</div>
          <div id="kpiSpecBadge" class="text-xs text-slate-500 mt-0.5 truncate">3C × 300 AL 33 kV</div>
        </div>
      </div>

      <!-- Two Input Columns -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">

        <!-- Section 1: Cable Specification & Optional Overrides -->
        <div class="bg-white border border-slate-200 rounded-lg shadow-xs overflow-hidden">
          <div class="bg-[#DCE6F1] px-4 py-2.5 border-b border-slate-300 flex items-center justify-between">
            <h2 class="text-sm font-bold text-[#1B365D] uppercase tracking-wide">1. Cable Specification & Construction</h2>
            <span class="text-[11px] font-medium text-slate-600">Amber = Editable / Override</span>
          </div>
          <div class="p-4 grid grid-cols-1 sm:grid-cols-2 gap-3 text-sm">
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Conductor Metal</label>
              <select id="inMetal" onchange="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable">
                <option value="AL" selected>AL — Aluminium (SG 2.70)</option>
                <option value="CU">CU — Copper (SG 8.96)</option>
              </select>
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Voltage Grade</label>
              <select id="inVolt" onchange="onVoltageChange()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable">
                <option value="1.1 kV">1.1 kV (LV Power)</option>
                <option value="3.3 kV">3.3 kV (MV Power)</option>
                <option value="33 kV" selected>33 kV (19/33 kV Earthed HT)</option>
              </select>
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Number of Cores</label>
              <select id="inCores" onchange="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable">
                <option value="1">1 Core (Single Core)</option>
                <option value="2">2 Core</option>
                <option value="3" selected>3 Core</option>
                <option value="3.5">3.5 Core (3 + 0.5 Neutral)</option>
                <option value="4">4 Core</option>
              </select>
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Conductor Size (sq.mm)</label>
              <select id="inSize" onchange="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num"></select>
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Primary Insulation Type</label>
              <select id="inInsul" onchange="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable">
                <option value="XLPE">XLPE (IS 7098 Standard)</option>
                <option value="TR-XLPE" selected>TR-XLPE (Tree-Retardant HT)</option>
                <option value="PVC">PVC Type A (IS 1554 / 694)</option>
              </select>
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Armouring Status</label>
              <select id="inArmStatus" onchange="toggleArmourType()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable">
                <option value="Armoured" selected>Armoured (Metallic)</option>
                <option value="Unarmoured">Unarmoured</option>
              </select>
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Armouring Type (Flat / Round)</label>
              <select id="inArmType" onchange="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable">
                <option value="Flat Strip" selected>Flat Strip (IS 3975)</option>
                <option value="Round Wire">Round Wire (IS 3975)</option>
              </select>
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Outer Sheath Jacket</label>
              <select id="inSheath" onchange="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable">
                <option value="FRLSH PVC" selected>FRLSH PVC (ST-2)</option>
                <option value="Standard PVC">Standard PVC (ST-2)</option>
                <option value="HDPE">HDPE Jacket</option>
              </select>
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Order Quantity (km)</label>
              <input id="inQty" type="number" step="0.1" min="0.01" value="1.0" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Freight & Packing Basis</label>
              <div class="flex gap-1.5">
                <select id="inFreightMode" onchange="onFreightModeChange()" class="w-1/2 rounded border px-2 py-1.5 text-xs input-editable">
                  <option value="pct" selected>% of Ex-Works</option>
                  <option value="fixed">Fixed ₹/km</option>
                </select>
                <input id="inFreightVal" type="number" step="0.1" min="0" value="2.5" oninput="recalculate()" class="w-1/2 rounded border px-2.5 py-1.5 text-sm input-editable num" />
              </div>
            </div>
            <div>
              <label class="block text-xs font-semibold text-amber-900 mb-1">Optional: Conductor Dia (mm)</label>
              <input id="inCustomDia" type="number" step="0.01" min="0" placeholder="Auto (IS 8130)" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-override num" />
            </div>
            <div>
              <label class="block text-xs font-semibold text-amber-900 mb-1">Optional: Conductor Wt (kg/km)</label>
              <input id="inCustomWt" type="number" step="0.1" min="0" placeholder="Auto (IS 8130)" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-override num" />
            </div>
          </div>
        </div>

        <!-- Section 2: Commodity & Commercial Rates -->
        <div class="bg-white border border-slate-200 rounded-lg shadow-xs overflow-hidden">
          <div class="bg-[#DCE6F1] px-4 py-2.5 border-b border-slate-300 flex items-center justify-between">
            <h2 class="text-sm font-bold text-[#1B365D] uppercase tracking-wide">2. Daily LME, FX & Compound Rates</h2>
            <button onclick="resetDefaultRates()" class="text-xs text-[#2C6E7F] hover:underline font-semibold cursor-pointer">Reset Defaults</button>
          </div>
          <div class="p-4 grid grid-cols-1 sm:grid-cols-2 gap-3 text-sm">
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">LME Aluminium (USD / MT)</label>
              <input id="rtLmeAl" type="number" step="1" value="2824" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">LME Copper (USD / MT)</label>
              <input id="rtLmeCu" type="number" step="1" value="9200" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">USD / INR Exchange Rate (₹)</label>
              <input id="rtFx" type="number" step="0.01" value="94.00" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Metal Rod Premium (%)</label>
              <input id="rtRodPrem" type="number" step="0.1" value="5.0" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">LV XLPE Compound (₹/kg)</label>
              <input id="rtXlpe" type="number" step="0.5" value="145.00" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">TR-XLPE Grade Adder (%)</label>
              <input id="rtTrPrem" type="number" step="0.5" value="18.0" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Extruded Semicon Rate (₹/kg)</label>
              <input id="rtSemicon" type="number" step="1" value="175.00" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">FRLSH PVC Compound (₹/kg)</label>
              <input id="rtFrlsh" type="number" step="0.5" value="90.00" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">GS Armour Strip/Wire (₹/kg)</label>
              <input id="rtArmGs" type="number" step="0.5" value="85.00" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
            <div>
              <label class="block text-xs font-semibold text-slate-700 mb-1">Total Markup (Conv+OH+Profit %)</label>
              <input id="rtMarkup" type="number" step="0.5" value="14.0" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
            <div class="sm:col-span-2">
              <label class="block text-xs font-semibold text-slate-700 mb-1">IS 8130 Resistance Sizing Factor (%)</label>
              <input id="rtSizing" type="number" step="0.1" value="93.5" oninput="recalculate()" class="w-full rounded border px-2.5 py-1.5 text-sm input-editable num" />
            </div>
          </div>
        </div>
      </div>

      <!-- Section 3: Cost Build-Up Table & Visual Breakdown -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-5">
        <div class="lg:col-span-2 bg-white border border-slate-200 rounded-lg shadow-xs overflow-hidden">
          <div class="bg-[#DCE6F1] px-4 py-2.5 border-b border-slate-300">
            <h2 class="text-sm font-bold text-[#1B365D] uppercase tracking-wide">3. Layer-by-Layer Cost Build-Up & Contribution</h2>
          </div>
          <div class="overflow-x-auto">
            <table class="w-full text-sm border-collapse">
              <thead>
                <tr class="bg-[#2C6E7F] text-white text-xs uppercase">
                  <th class="py-2.5 px-3 text-center">Sr.</th>
                  <th class="py-2.5 px-3 text-left">Cable Layer / Component</th>
                  <th class="py-2.5 px-3 text-right">Net Wt (kg/km)</th>
                  <th class="py-2.5 px-3 text-right">Rate (₹/kg)</th>
                  <th class="py-2.5 px-3 text-right">Cost (₹/m)</th>
                  <th class="py-2.5 px-3 text-right">Cost (₹/km)</th>
                  <th class="py-2.5 px-3 text-right">Share</th>
                </tr>
              </thead>
              <tbody id="costTableBody" class="divide-y divide-slate-200 num"></tbody>
            </table>
          </div>
        </div>

        <!-- Visual Share & Engineering Summary -->
        <div class="bg-white border border-slate-200 rounded-lg shadow-xs p-4 flex flex-col justify-between">
          <div>
            <h2 class="text-sm font-bold text-[#1B365D] uppercase tracking-wide border-b border-slate-200 pb-2">Major Cost Contribution</h2>
            <div id="barChartContainer" class="mt-4 space-y-3"></div>
          </div>
          <div class="mt-6 bg-slate-50 border border-slate-200 rounded p-3 text-xs space-y-1.5">
            <div class="font-bold text-[#1B365D] uppercase">IS 7098 / IS 8130 Engineering Audit</div>
            <div class="flex justify-between"><span class="text-slate-600">Active Conductor Dia:</span><span id="engDia" class="font-semibold num">0.00 mm</span></div>
            <div class="flex justify-between"><span class="text-slate-600">Primary Insulation Thick.:</span><span id="engInsul" class="font-semibold num">0.00 mm</span></div>
            <div class="flex justify-between"><span class="text-slate-600">33 kV Screen Build:</span><span id="engScreen" class="font-semibold num">0.00 mm</span></div>
            <div class="flex justify-between"><span class="text-slate-600">Armour Radial Thick.:</span><span id="engArm" class="font-semibold num">0.00 mm</span></div>
            <div class="flex justify-between"><span class="text-slate-600">Laid-Up Core Factor:</span><span id="engLaid" class="font-semibold num">0.00</span></div>
          </div>
        </div>
      </div>
    </div>

    <!-- ==================== TAB 2: READY RECKONER ==================== -->
    <div id="tabMatrix" class="hidden space-y-4">
      <div class="bg-white border border-slate-200 rounded-lg shadow-xs overflow-hidden">
        <div class="bg-[#DCE6F1] px-4 py-3 border-b border-slate-300 flex flex-wrap items-center justify-between gap-2">
          <div>
            <h2 class="text-sm font-bold text-[#1B365D] uppercase">Live Ready Reckoner Matrix — 1.1 kV & 33 kV Armoured Cables (AL vs. CU)</h2>
            <p class="text-xs text-slate-600">Updates automatically with your daily LME & USD/INR inputs. Click any row to load into the calculator.</p>
          </div>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-xs sm:text-sm border-collapse">
            <thead>
              <tr class="bg-[#2C6E7F] text-white text-xs uppercase">
                <th class="py-2.5 px-3 text-left">Cable Specification</th>
                <th class="py-2.5 px-2 text-center">Voltage</th>
                <th class="py-2.5 px-2 text-right">AL Wt (kg/km)</th>
                <th class="py-2.5 px-3 text-right">AL Ex-Works (₹/m)</th>
                <th class="py-2.5 px-2 text-right">AL Share</th>
                <th class="py-2.5 px-2 text-right">CU Wt (kg/km)</th>
                <th class="py-2.5 px-3 text-right">CU Ex-Works (₹/m)</th>
                <th class="py-2.5 px-2 text-right">CU Share</th>
                <th class="py-2.5 px-3 text-center">Action</th>
              </tr>
            </thead>
            <tbody id="matrixTableBody" class="divide-y divide-slate-200 num"></tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- ==================== TAB 3: IS STANDARDS MASTER ==================== -->
    <div id="tabStd" class="hidden">
      <div class="bg-white border border-slate-200 rounded-lg shadow-xs overflow-hidden">
        <div class="bg-[#DCE6F1] px-4 py-3 border-b border-slate-300">
          <h2 class="text-sm font-bold text-[#1B365D] uppercase">IS 7098 (Part-1 & Part-2), IS 8130 & IS 3975 Dimensional Master</h2>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-xs sm:text-sm border-collapse num">
            <thead>
              <tr class="bg-[#2C6E7F] text-white text-xs uppercase">
                <th class="py-2.5 px-3 text-right">Nominal Area (sq.mm)</th>
                <th class="py-2.5 px-3 text-right">Circular Dia 1C/2C/33kV (mm)</th>
                <th class="py-2.5 px-3 text-right">Sector Dia 3C+ LV (mm)</th>
                <th class="py-2.5 px-3 text-right">XLPE 1.1 kV (mm)</th>
                <th class="py-2.5 px-3 text-right">XLPE 3.3 kV (mm)</th>
                <th class="py-2.5 px-3 text-right">XLPE 33 kV (mm)</th>
                <th class="py-2.5 px-3 text-right">Inner Sheath (mm)</th>
                <th class="py-2.5 px-3 text-right">IS 3975 Round Wire (mm)</th>
              </tr>
            </thead>
            <tbody id="stdTableBody" class="divide-y divide-slate-200"></tbody>
          </table>
        </div>
      </div>
    </div>

  </main>

  <footer class="bg-white border-t border-slate-200 text-slate-500 text-xs py-3 px-4 mt-8">
    <div class="max-w-7xl mx-auto flex flex-col sm:flex-row justify-between gap-2">
      <span>Internal Cable Costing Standard (Audited v4) • Conforms to IS 7098 Pt-1/Pt-2, IS 8130 & IS 3975</span>
      <span>USD/INR auto-fetches daily from Open Exchange Rates API; LME rates persist locally per browser.</span>
    </div>
  </footer>

<script>
// IS 7098 / IS 8130 / IS 3975 Lookup Table:
// [area, d_circ, d_sect, xlpe_1_1, xlpe_3_3, xlpe_33, inner_sheath, round_wire_arm]
const IS_STANDARDS = [
  [1.5,  1.56, 1.56, 0.7, 2.0, 8.8, 0.3, 1.40],
  [2.5,  2.01, 2.01, 0.7, 2.0, 8.8, 0.3, 1.40],
  [4,    2.55, 2.55, 0.7, 2.0, 8.8, 0.3, 1.40],
  [6,    3.12, 3.12, 0.7, 2.0, 8.8, 0.3, 1.40],
  [10,   4.05, 4.05, 0.7, 2.0, 8.8, 0.3, 1.40],
  [16,   5.10, 5.10, 0.7, 2.0, 8.8, 0.3, 1.40],
  [25,   6.35, 5.80, 0.9, 2.0, 8.8, 0.3, 1.60],
  [35,   7.50, 6.80, 0.9, 2.0, 8.8, 0.3, 1.60],
  [50,   8.60, 7.80, 1.0, 2.0, 8.0, 0.3, 1.60],
  [70,   10.20, 9.20, 1.1, 2.0, 8.0, 0.4, 2.00],
  [95,   11.90, 10.80, 1.1, 2.0, 8.0, 0.4, 2.00],
  [120,  13.40, 12.10, 1.2, 2.0, 8.0, 0.4, 2.00],
  [150,  14.90, 13.50, 1.4, 2.0, 8.0, 0.5, 2.00],
  [185,  16.60, 15.10, 1.6, 2.0, 8.0, 0.5, 2.00],
  [240,  19.00, 17.30, 1.7, 2.2, 8.0, 0.6, 2.50],
  [300,  21.30, 20.30, 1.8, 2.2, 8.0, 0.6, 2.50],
  [400,  23.20, 22.10, 2.0, 2.6, 8.0, 0.7, 2.50],
  [500,  26.20, 24.80, 2.2, 2.6, 8.0, 0.7, 2.50],
  [630,  29.80, 28.00, 2.4, 2.8, 8.0, 0.7, 3.15],
  [800,  33.70, 31.50, 2.6, 3.0, 8.0, 0.8, 3.15],
  [1000, 38.00, 35.50, 2.8, 3.2, 8.0, 0.8, 3.15]
];

const MATRIX_PRESETS = [
  { label: "4C × 16 sq.mm (Round Wire)", volt: "1.1 kV", cores: 4, area: 16, armStatus: "Armoured", armType: "Round Wire", insul: "XLPE" },
  { label: "3.5C × 70 sq.mm (Flat Strip)", volt: "1.1 kV", cores: 3.5, area: 70, armStatus: "Armoured", armType: "Flat Strip", insul: "XLPE" },
  { label: "3.5C × 120 sq.mm (Flat Strip)", volt: "1.1 kV", cores: 3.5, area: 120, armStatus: "Armoured", armType: "Flat Strip", insul: "XLPE" },
  { label: "3.5C × 240 sq.mm (Flat Strip)", volt: "1.1 kV", cores: 3.5, area: 240, armStatus: "Armoured", armType: "Flat Strip", insul: "XLPE" },
  { label: "3.5C × 300 sq.mm (Flat Strip)", volt: "1.1 kV", cores: 3.5, area: 300, armStatus: "Armoured", armType: "Flat Strip", insul: "XLPE" },
  { label: "3.5C × 400 sq.mm (Flat Strip)", volt: "1.1 kV", cores: 3.5, area: 400, armStatus: "Armoured", armType: "Flat Strip", insul: "XLPE" },
  { label: "1C × 400 sq.mm (Al Flat Strip)", volt: "1.1 kV", cores: 1, area: 400, armStatus: "Armoured", armType: "Flat Strip", insul: "XLPE" },
  { label: "3C × 70 sq.mm HT (Flat Strip)", volt: "33 kV", cores: 3, area: 70, armStatus: "Armoured", armType: "Flat Strip", insul: "TR-XLPE" },
  { label: "3C × 95 sq.mm HT (Flat Strip)", volt: "33 kV", cores: 3, area: 95, armStatus: "Armoured", armType: "Flat Strip", insul: "TR-XLPE" },
  { label: "3C × 120 sq.mm HT (Flat Strip)", volt: "33 kV", cores: 3, area: 120, armStatus: "Armoured", armType: "Flat Strip", insul: "TR-XLPE" },
  { label: "3C × 185 sq.mm HT (Flat Strip)", volt: "33 kV", cores: 3, area: 185, armStatus: "Armoured", armType: "Flat Strip", insul: "TR-XLPE" },
  { label: "3C × 240 sq.mm HT (Flat Strip)", volt: "33 kV", cores: 3, area: 240, armStatus: "Armoured", armType: "Flat Strip", insul: "TR-XLPE" },
  { label: "3C × 300 sq.mm HT (Flat Strip)", volt: "33 kV", cores: 3, area: 300, armStatus: "Armoured", armType: "Flat Strip", insul: "TR-XLPE" },
  { label: "3C × 400 sq.mm HT (Flat Strip)", volt: "33 kV", cores: 3, area: 400, armStatus: "Armoured", armType: "Flat Strip", insul: "TR-XLPE" },
  { label: "1C × 400 sq.mm HT (Al Round Wire)", volt: "33 kV", cores: 1, area: 400, armStatus: "Armoured", armType: "Round Wire", insul: "TR-XLPE" },
  { label: "1C × 630 sq.mm HT (Al Round Wire)", volt: "33 kV", cores: 1, area: 630, armStatus: "Armoured", armType: "Round Wire", insul: "TR-XLPE" }
];

let latestCalcResult = null;

function initDropdowns() {
  const sizeSel = document.getElementById("inSize");
  const stdBody = document.getElementById("stdTableBody");
  IS_STANDARDS.forEach(row => {
    const opt = document.createElement("option");
    opt.value = row[0];
    opt.textContent = `${row[0]} sq.mm`;
    if (row[0] === 300) opt.selected = true;
    sizeSel.appendChild(opt);

    const tr = document.createElement("tr");
    tr.className = "hover:bg-slate-50";
    tr.innerHTML = row.map((v, i) => `<td class="py-2 px-3 text-right ${i === 0 ? 'font-bold text-[#1B365D]' : ''}">${v.toFixed(i === 0 ? 1 : 2)}</td>`).join("");
    stdBody.appendChild(tr);
  });
}

function onVoltageChange() {
  const volt = document.getElementById("inVolt").value;
  const insul = document.getElementById("inInsul");
  if (volt === "33 kV") {
    insul.value = "TR-XLPE";
  } else if (insul.value === "TR-XLPE") {
    insul.value = "XLPE";
  }
  recalculate();
}

function toggleArmourType() {
  const status = document.getElementById("inArmStatus").value;
  const armType = document.getElementById("inArmType");
  armType.disabled = (status === "Unarmoured");
  armType.style.opacity = (status === "Unarmoured") ? "0.5" : "1";
  recalculate();
}

function onFreightModeChange() {
  const mode = document.getElementById("inFreightMode").value;
  const valInput = document.getElementById("inFreightVal");
  if (mode === "pct") {
    valInput.value = "2.5";
    valInput.step = "0.1";
  } else {
    valInput.value = "25000";
    valInput.step = "500";
  }
  recalculate();
}

function computeCable(params) {
  const spec = IS_STANDARDS.find(r => r[0] === params.area) || IS_STANDARDS[15];
  const [, d_circ, d_sect, x1, x3, x33, t_in_base, w_arm_base] = spec;

  const effCores = params.cores;
  const isSector = (params.cores >= 3 && params.volt !== "33 kV");
  const d_cond = (params.customDia && params.customDia > 0) ? params.customDia : (isSector ? d_sect : d_circ);
  const t_xlpe = params.volt === "1.1 kV" ? x1 : (params.volt === "3.3 kV" ? x3 : x33);
  const t_scr = params.volt === "33 kV" ? 1.05 : 0;
  const t_in = params.cores === 1 ? 0 : t_in_base * (params.volt === "33 kV" ? 1.5 : 1.0);
  const t_arm = params.armStatus === "Unarmoured" ? 0 : (params.armType === "Flat Strip" ? 0.8 : w_arm_base * (params.volt === "33 kV" ? 1.25 : 1.0));

  let laid = 1.0;
  if (params.cores === 2) laid = 1.65;
  else if (params.cores === 3) laid = isSector ? 1.88 : 2.15;
  else if (params.cores === 3.5) laid = isSector ? 2.02 : 2.25;
  else if (params.cores === 4) laid = isSector ? 2.15 : 2.41;

  const rhoMetal = params.metal === "CU" ? 8960 : 2700;
  const w_cond = (params.customWt && params.customWt > 0)
    ? params.customWt
    : effCores * (params.area / 1e6) * rhoMetal * (params.sizingPct / 100) * 1000;

  const rt_al = params.lmeAl * params.fx * (1 + params.rodPremPct / 100) / 1000;
  const rt_cu = params.lmeCu * params.fx * (1 + params.rodPremPct / 100) / 1000;
  const rt_cond = params.metal === "CU" ? rt_cu : rt_al;

  // Primary Insulation (XLPE / TR-XLPE / PVC)
  const d_xlpe_in = d_cond + (params.volt === "33 kV" ? 1.0 : 0);
  const rhoInsul = params.insul === "PVC" ? 1400 : 925;
  const w_insul = effCores * (Math.PI / 4 * (Math.pow(d_xlpe_in + 2 * t_xlpe, 2) - Math.pow(d_xlpe_in, 2)) / 1e6) * rhoInsul * 1000;
  let rt_insul = params.rtXlpe;
  if (params.insul === "TR-XLPE") rt_insul = params.rtXlpe * (1 + params.trPremPct / 100);
  else if (params.insul === "PVC") rt_insul = params.rtFrlsh * 0.95;

  // 33 kV Semicon + Copper Screen Tape
  let w_scr = 0, c_scr = 0, rt_scr = params.rtSemicon;
  if (params.volt === "33 kV") {
    const d_over_xlpe = d_cond + 2 * t_xlpe;
    const w_semi = effCores * (Math.PI / 4 * (Math.pow(d_over_xlpe + 2.0, 2) - Math.pow(d_over_xlpe, 2)) / 1e6) * 1150 * 1000;
    const w_cutape = effCores * (Math.PI * (d_over_xlpe + 2.0) * 0.05 * 1.15 / 1e6) * 8960 * 1000;
    w_scr = w_semi + w_cutape;
    c_scr = w_semi * params.rtSemicon + w_cutape * rt_cu;
    rt_scr = w_scr > 0 ? c_scr / w_scr : params.rtSemicon;
  }

  // Sheath & Armour Geometry
  const d_core = d_cond + 2 * t_xlpe + 2 * t_scr;
  const d_laid = d_core * laid;
  const d_in = d_laid + 2 * t_in;
  const d_arm = d_in + 2 * t_arm;
  const t_out = Math.max(1.4, 0.035 * d_arm + 0.4);
  const od = d_arm + 2 * t_out;

  const rt_sheath = params.sheath === "FRLSH PVC" ? params.rtFrlsh : (params.sheath === "Standard PVC" ? params.rtFrlsh * 0.92 : params.rtFrlsh * 1.15);
  const rhoSheath = params.sheath === "HDPE" ? 950 : 1450;

  const w_in = t_in === 0 ? 0 : (Math.PI / 4 * (Math.pow(d_in, 2) - Math.pow(d_laid, 2)) / 1e6) * 1450 * 1000;
  const rt_in = params.sheath === "FRLSH PVC" ? params.rtFrlsh : params.rtFrlsh * 0.92;

  const armFill = params.armType === "Flat Strip" ? 0.85 : 0.90;
  const w_arm = t_arm === 0 ? 0 : (Math.PI / 4 * (Math.pow(d_arm, 2) - Math.pow(d_in, 2)) / 1e6) * (params.cores === 1 ? 2700 : 7850) * armFill * 1000;
  const rt_arm = t_arm === 0 ? 0 : (params.cores === 1 ? rt_al : params.rtArmGs);

  const w_out = (Math.PI / 4 * (Math.pow(od, 2) - Math.pow(d_arm, 2)) / 1e6) * rhoSheath * 1000;

  const layers = [
    { sr: 1, name: `Conductor Metal (${params.metal})`, wt: w_cond, rt: rt_cond, costKm: w_cond * rt_cond },
    { sr: 2, name: `${params.insul} Primary Insulation`, wt: w_insul, rt: rt_insul, costKm: w_insul * rt_insul },
    { sr: 3, name: `33 kV Semicon & Cu Tape Screen`, wt: w_scr, rt: rt_scr, costKm: c_scr },
    { sr: 4, name: `PVC Inner Sheath / Bedding`, wt: w_in, rt: rt_in, costKm: w_in * rt_in },
    { sr: 5, name: params.armStatus === "Unarmoured" ? "Armouring (Unarmoured)" : `Metallic Armour (${params.armType})`, wt: w_arm, rt: rt_arm, costKm: w_arm * rt_arm },
    { sr: 6, name: `Outer Jacket (${params.sheath})`, wt: w_out, rt: rt_sheath, costKm: w_out * rt_sheath }
  ];

  const totalWt = layers.reduce((s, l) => s + l.wt, 0);
  const rmKm = layers.reduce((s, l) => s + l.costKm, 0);
  const markupKm = rmKm * (params.markupPct / 100);
  const exWorksKm = rmKm + markupKm;
  const freightKm = params.freightMode === "pct" ? exWorksKm * (params.freightVal / 100) : params.freightVal;
  const forKm = exWorksKm + freightKm;
  const orderVal = forKm * params.qty;

  return {
    layers, totalWt, rmKm, markupKm, exWorksKm, freightKm, forKm, orderVal,
    od, d_cond, t_xlpe, t_scr, t_arm, laid,
    condShare: exWorksKm > 0 ? (layers[0].costKm / exWorksKm) * 100 : 0
  };
}

function getCurrentParams() {
  return {
    metal: document.getElementById("inMetal").value,
    volt: document.getElementById("inVolt").value,
    cores: parseFloat(document.getElementById("inCores").value),
    area: parseFloat(document.getElementById("inSize").value),
    insul: document.getElementById("inInsul").value,
    armStatus: document.getElementById("inArmStatus").value,
    armType: document.getElementById("inArmType").value,
    sheath: document.getElementById("inSheath").value,
    qty: Math.max(0.01, parseFloat(document.getElementById("inQty").value) || 1),
    freightMode: document.getElementById("inFreightMode").value,
    freightVal: Math.max(0, parseFloat(document.getElementById("inFreightVal").value) || 0),
    customDia: parseFloat(document.getElementById("inCustomDia").value) || null,
    customWt: parseFloat(document.getElementById("inCustomWt").value) || null,
    lmeAl: parseFloat(document.getElementById("rtLmeAl").value) || 2824,
    lmeCu: parseFloat(document.getElementById("rtLmeCu").value) || 9200,
    fx: parseFloat(document.getElementById("rtFx").value) || 94.00,
    rodPremPct: parseFloat(document.getElementById("rtRodPrem").value) || 0,
    rtXlpe: parseFloat(document.getElementById("rtXlpe").value) || 145,
    trPremPct: parseFloat(document.getElementById("rtTrPrem").value) || 0,
    rtSemicon: parseFloat(document.getElementById("rtSemicon").value) || 175,
    rtFrlsh: parseFloat(document.getElementById("rtFrlsh").value) || 90,
    rtArmGs: parseFloat(document.getElementById("rtArmGs").value) || 85,
    markupPct: parseFloat(document.getElementById("rtMarkup").value) || 0,
    sizingPct: parseFloat(document.getElementById("rtSizing").value) || 93.5
  };
}

function fmtINR(n, dec = 0) {
  return "₹" + n.toLocaleString("en-IN", { minimumFractionDigits: dec, maximumFractionDigits: dec });
}

function recalculate() {
  const p = getCurrentParams();
  saveRatesToStorage(p);

  // Update top ticker
  document.getElementById("tickerFx").textContent = "₹" + p.fx.toFixed(2);
  document.getElementById("tickerAl").textContent = "$" + p.lmeAl.toLocaleString("en-US") + " / MT";
  document.getElementById("tickerCu").textContent = "$" + p.lmeCu.toLocaleString("en-US") + " / MT";

  const res = computeCable(p);
  latestCalcResult = { params: p, res };

  // KPIs
  document.getElementById("kpiExWorksM").textContent = fmtINR(res.exWorksKm / 1000, 2) + " / m";
  document.getElementById("kpiExWorksKm").textContent = fmtINR(res.exWorksKm, 0) + " / km (Excl. GST)";
  document.getElementById("kpiForM").textContent = fmtINR(res.forKm / 1000, 2) + " / m";
  document.getElementById("kpiFreightNote").textContent = p.freightMode === "pct"
    ? `Incl. ${p.freightVal.toFixed(1)}% Freight (${fmtINR(res.freightKm / 1000, 2)}/m)`
    : `Incl. Fixed Freight (${fmtINR(res.freightKm / 1000, 2)}/m)`;
  document.getElementById("kpiOrderVal").textContent = fmtINR(res.orderVal, 0);
  document.getElementById("kpiOrderQty").textContent = `For ${p.qty.toFixed(2)} km (${fmtINR(res.forKm, 0)}/km)`;
  document.getElementById("kpiTotalWt").textContent = `${Math.round(res.totalWt).toLocaleString("en-IN")} kg/km`;
  document.getElementById("kpiCondShare").textContent = `Conductor Share: ${res.condShare.toFixed(1)}%`;
  document.getElementById("kpiOD").textContent = `${res.od.toFixed(1)} mm`;
  document.getElementById("kpiSpecBadge").textContent = `${p.cores}C × ${p.area} ${p.metal} ${p.volt} (${p.armStatus === "Unarmoured" ? "Unarm." : p.armType})`;

  // Engineering summary
  document.getElementById("engDia").textContent = `${res.d_cond.toFixed(2)} mm ${p.customDia ? "(Custom)" : "(IS 8130)"}`;
  document.getElementById("engInsul").textContent = `${res.t_xlpe.toFixed(2)} mm (${p.insul})`;
  document.getElementById("engScreen").textContent = `${res.t_scr.toFixed(2)} mm`;
  document.getElementById("engArm").textContent = `${res.t_arm.toFixed(2)} mm`;
  document.getElementById("engLaid").textContent = res.laid.toFixed(2);

  // Cost Table
  const tbody = document.getElementById("costTableBody");
  let html = "";
  res.layers.forEach((l, i) => {
    const share = res.exWorksKm > 0 ? (l.costKm / res.exWorksKm) * 100 : 0;
    html += `
      <tr class="${i % 2 === 1 ? 'bg-slate-50' : 'bg-white'}">
        <td class="py-2 px-3 text-center text-slate-500">${l.sr}</td>
        <td class="py-2 px-3 font-medium text-slate-800">${l.name}</td>
        <td class="py-2 px-3 text-right">${l.wt.toFixed(1)}</td>
        <td class="py-2 px-3 text-right">${l.rt.toFixed(2)}</td>
        <td class="py-2 px-3 text-right">${(l.costKm / 1000).toFixed(2)}</td>
        <td class="py-2 px-3 text-right">${Math.round(l.costKm).toLocaleString("en-IN")}</td>
        <td class="py-2 px-3 text-right">${share.toFixed(1)}%</td>
      </tr>`;
  });

  const rmShare = res.exWorksKm > 0 ? (res.rmKm / res.exWorksKm) * 100 : 0;
  const mkpShare = res.exWorksKm > 0 ? (res.markupKm / res.exWorksKm) * 100 : 0;

  html += `
    <tr class="bg-[#E6EEF5] font-bold text-slate-900">
      <td class="py-2 px-3"></td>
      <td class="py-2 px-3">Total Bare Material Cost (Direct RM)</td>
      <td class="py-2 px-3 text-right">${res.totalWt.toFixed(1)}</td>
      <td class="py-2 px-3 text-right">${res.totalWt > 0 ? (res.rmKm / res.totalWt).toFixed(2) : "0.00"}</td>
      <td class="py-2 px-3 text-right">${(res.rmKm / 1000).toFixed(2)}</td>
      <td class="py-2 px-3 text-right">${Math.round(res.rmKm).toLocaleString("en-IN")}</td>
      <td class="py-2 px-3 text-right">${rmShare.toFixed(1)}%</td>
    </tr>
    <tr class="bg-white text-slate-700">
      <td class="py-2 px-3"></td>
      <td class="py-2 px-3">Conversion, Wastage, Overhead & Profit</td>
      <td class="py-2 px-3 text-right">—</td>
      <td class="py-2 px-3 text-right">${p.markupPct.toFixed(1)}%</td>
      <td class="py-2 px-3 text-right">${(res.markupKm / 1000).toFixed(2)}</td>
      <td class="py-2 px-3 text-right">${Math.round(res.markupKm).toLocaleString("en-IN")}</td>
      <td class="py-2 px-3 text-right">${mkpShare.toFixed(1)}%</td>
    </tr>
    <tr class="bg-emerald-50 font-bold text-emerald-900 border-t-2 border-emerald-600">
      <td class="py-2.5 px-3"></td>
      <td class="py-2.5 px-3">EX-WORKS CABLE COST (EXCL. GST)</td>
      <td class="py-2.5 px-3 text-right">${res.totalWt.toFixed(1)}</td>
      <td class="py-2.5 px-3 text-right">—</td>
      <td class="py-2.5 px-3 text-right">${(res.exWorksKm / 1000).toFixed(2)}</td>
      <td class="py-2.5 px-3 text-right">${Math.round(res.exWorksKm).toLocaleString("en-IN")}</td>
      <td class="py-2.5 px-3 text-right">100.0%</td>
    </tr>
    <tr class="bg-white text-slate-700">
      <td class="py-2 px-3"></td>
      <td class="py-2 px-3">Freight & Drum Packing Adder</td>
      <td class="py-2 px-3 text-right">—</td>
      <td class="py-2 px-3 text-right">${p.freightMode === "pct" ? p.freightVal.toFixed(1) + "%" : "Fixed"}</td>
      <td class="py-2 px-3 text-right">${(res.freightKm / 1000).toFixed(2)}</td>
      <td class="py-2 px-3 text-right">${Math.round(res.freightKm).toLocaleString("en-IN")}</td>
      <td class="py-2 px-3 text-right">—</td>
    </tr>
    <tr class="bg-[#E6EEF5] font-bold text-[#1B365D] border-t border-slate-400">
      <td class="py-2.5 px-3"></td>
      <td class="py-2.5 px-3">TOTAL ORDER VALUE (${p.qty.toFixed(2)} km FOR Delivered)</td>
      <td class="py-2.5 px-3 text-right">${(res.totalWt * p.qty).toFixed(1)}</td>
      <td class="py-2.5 px-3 text-right">—</td>
      <td class="py-2.5 px-3 text-right">${(res.forKm / 1000).toFixed(2)}</td>
      <td class="py-2.5 px-3 text-right">${Math.round(res.orderVal).toLocaleString("en-IN")}</td>
      <td class="py-2.5 px-3 text-right">—</td>
    </tr>`;
  tbody.innerHTML = html;

  // Bar Chart
  const chartDiv = document.getElementById("barChartContainer");
  const colors = ["#1B365D", "#2C6E7F", "#D97706", "#64748B", "#0F766E", "#475569"];
  chartDiv.innerHTML = res.layers.map((l, idx) => {
    const pct = res.exWorksKm > 0 ? (l.costKm / res.exWorksKm) * 100 : 0;
    return `
      <div>
        <div class="flex justify-between text-xs mb-1">
          <span class="font-medium text-slate-700 truncate pr-2">${l.name}</span>
          <span class="font-bold text-slate-900 num">${pct.toFixed(1)}% (${fmtINR(l.costKm / 1000, 1)}/m)</span>
        </div>
        <div class="w-full bg-slate-100 rounded-full h-2.5 overflow-hidden">
          <div class="h-2.5 rounded-full transition-all duration-300" style="width: ${Math.min(100, pct)}%; background-color: ${colors[idx]}"></div>
        </div>
      </div>`;
  }).join("");

  renderReadyReckoner(p);
}

function renderReadyReckoner(baseParams) {
  const tbody = document.getElementById("matrixTableBody");
  tbody.innerHTML = MATRIX_PRESETS.map((item, idx) => {
    const alRes = computeCable({ ...baseParams, metal: "AL", volt: item.volt, cores: item.cores, area: item.area, armStatus: item.armStatus, armType: item.armType, insul: item.insul, customDia: null, customWt: null });
    const cuRes = computeCable({ ...baseParams, metal: "CU", volt: item.volt, cores: item.cores, area: item.area, armStatus: item.armStatus, armType: item.armType, insul: item.insul, customDia: null, customWt: null });
    const isHT = item.volt === "33 kV";
    return `
      <tr class="${isHT ? 'bg-sky-50/60' : (idx % 2 === 1 ? 'bg-slate-50' : 'bg-white')} hover:bg-amber-50 transition">
        <td class="py-2 px-3 font-semibold text-slate-800">${item.label}</td>
        <td class="py-2 px-2 text-center"><span class="px-2 py-0.5 rounded text-xs font-semibold ${isHT ? 'bg-indigo-100 text-indigo-800' : 'bg-slate-200 text-slate-700'}">${item.volt}</span></td>
        <td class="py-2 px-2 text-right">${Math.round(alRes.totalWt).toLocaleString("en-IN")}</td>
        <td class="py-2 px-3 text-right font-bold text-[#1B365D]">${(alRes.exWorksKm / 1000).toFixed(2)}</td>
        <td class="py-2 px-2 text-right text-slate-600">${alRes.condShare.toFixed(1)}%</td>
        <td class="py-2 px-2 text-right">${Math.round(cuRes.totalWt).toLocaleString("en-IN")}</td>
        <td class="py-2 px-3 text-right font-bold text-[#2C6E7F]">${(cuRes.exWorksKm / 1000).toFixed(2)}</td>
        <td class="py-2 px-2 text-right text-slate-600">${cuRes.condShare.toFixed(1)}%</td>
        <td class="py-2 px-3 text-center">
          <button onclick="loadPreset(${idx})" class="bg-[#1B365D] hover:bg-[#2C6E7F] text-white text-xs px-2.5 py-1 rounded font-medium cursor-pointer">Load</button>
        </td>
      </tr>`;
  }).join("");
}

function loadPreset(idx) {
  const item = MATRIX_PRESETS[idx];
  document.getElementById("inVolt").value = item.volt;
  document.getElementById("inCores").value = String(item.cores);
  document.getElementById("inSize").value = String(item.area);
  document.getElementById("inArmStatus").value = item.armStatus;
  document.getElementById("inArmType").value = item.armType;
  document.getElementById("inInsul").value = item.insul;
  document.getElementById("inCustomDia").value = "";
  document.getElementById("inCustomWt").value = "";
  toggleArmourType();
  switchTab("calc");
}

function switchTab(tab) {
  ["calc", "matrix", "std"].forEach(t => {
    document.getElementById("tab" + t.charAt(0).toUpperCase() + t.slice(1)).classList.toggle("hidden", t !== tab);
    const btn = document.getElementById("btnTab" + t.charAt(0).toUpperCase() + t.slice(1));
    btn.className = (t === tab ? "tab-active" : "tab-inactive") + " px-4 py-2 rounded-md text-sm font-semibold border transition cursor-pointer";
  });
}

async function syncDailyRates(silent = false) {
  const btn = document.getElementById("syncFxBtn");
  const badge = document.getElementById("fxStatusBadge");
  const updatedText = document.getElementById("lastUpdatedText");
  if (!silent) btn.textContent = "Syncing...";
  try {
    const resp = await fetch("https://open.er-api.com/v6/latest/USD");
    const data = await resp.json();
    if (data && data.rates && data.rates.INR) {
      const liveInr = parseFloat(data.rates.INR.toFixed(2));
      document.getElementById("rtFx").value = liveInr.toFixed(2);
      const todayStr = new Date().toLocaleDateString("en-IN", { day: "2-digit", month: "short", year: "numeric" });
      localStorage.setItem("cable_fx_date", todayStr);
      badge.textContent = `Live USD/INR Synced (${todayStr})`;
      updatedText.textContent = `Last FX sync: ${todayStr}`;
      recalculate();
    }
  } catch (err) {
    badge.textContent = "Offline / Manual Rates Active";
    updatedText.textContent = "Using saved local rates";
  } finally {
    if (!silent) {
      btn.innerHTML = `<svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path></svg> Sync Daily USD/INR`;
    }
  }
}

function saveRatesToStorage(p) {
  try {
    localStorage.setItem("cable_rates_v4", JSON.stringify({
      lmeAl: p.lmeAl, lmeCu: p.lmeCu, fx: p.fx, rodPremPct: p.rodPremPct,
      rtXlpe: p.rtXlpe, trPremPct: p.trPremPct, rtSemicon: p.rtSemicon,
      rtFrlsh: p.rtFrlsh, rtArmGs: p.rtArmGs, markupPct: p.markupPct, sizingPct: p.sizingPct
    }));
  } catch (e) {}
}

function loadRatesFromStorage() {
  try {
    const saved = JSON.parse(localStorage.getItem("cable_rates_v4") || "null");
    if (saved) {
      document.getElementById("rtLmeAl").value = saved.lmeAl;
      document.getElementById("rtLmeCu").value = saved.lmeCu;
      document.getElementById("rtFx").value = saved.fx;
      document.getElementById("rtRodPrem").value = saved.rodPremPct;
      document.getElementById("rtXlpe").value = saved.rtXlpe;
      document.getElementById("rtTrPrem").value = saved.trPremPct;
      document.getElementById("rtSemicon").value = saved.rtSemicon;
      document.getElementById("rtFrlsh").value = saved.rtFrlsh;
      document.getElementById("rtArmGs").value = saved.rtArmGs;
      document.getElementById("rtMarkup").value = saved.markupPct;
      document.getElementById("rtSizing").value = saved.sizingPct;
    }
    const todayStr = new Date().toLocaleDateString("en-IN", { day: "2-digit", month: "short", year: "numeric" });
    if (localStorage.getItem("cable_fx_date") !== todayStr) {
      syncDailyRates(true);
    } else {
      document.getElementById("fxStatusBadge").textContent = `Live USD/INR Synced (${todayStr})`;
      document.getElementById("lastUpdatedText").textContent = `Synced today (${todayStr})`;
    }
  } catch (e) {}
}

function resetDefaultRates() {
  localStorage.removeItem("cable_rates_v4");
  document.getElementById("rtLmeAl").value = 2824;
  document.getElementById("rtLmeCu").value = 9200;
  document.getElementById("rtFx").value = 94.00;
  document.getElementById("rtRodPrem").value = 5.0;
  document.getElementById("rtXlpe").value = 145.00;
  document.getElementById("rtTrPrem").value = 18.0;
  document.getElementById("rtSemicon").value = 175.00;
  document.getElementById("rtFrlsh").value = 90.00;
  document.getElementById("rtArmGs").value = 85.00;
  document.getElementById("rtMarkup").value = 14.0;
  document.getElementById("rtSizing").value = 93.5;
  recalculate();
}

function exportQuoteCSV() {
  if (!latestCalcResult) return;
  const { params: p, res } = latestCalcResult;
  const rows = [
    ["INTERNAL CABLE COSTING QUOTE (IS 7098 / IS 8130)"],
    ["Specification", `${p.cores}C x ${p.area} sq.mm ${p.metal} ${p.volt} ${p.insul} ${p.armStatus} (${p.armType}) ${p.sheath}`],
    ["LME Aluminium (USD/MT)", p.lmeAl, "LME Copper (USD/MT)", p.lmeCu, "USD/INR", p.fx],
    [],
    ["Sr.", "Component", "Net Weight (kg/km)", "Rate (Rs./kg)", "Cost (Rs./m)", "Cost (Rs./km)", "Share (%)"],
    ...res.layers.map(l => [l.sr, l.name, l.wt.toFixed(1), l.rt.toFixed(2), (l.costKm/1000).toFixed(2), Math.round(l.costKm), ((l.costKm/res.exWorksKm)*100).toFixed(1) + "%"]),
    ["", "Total Bare Material", res.totalWt.toFixed(1), "", (res.rmKm/1000).toFixed(2), Math.round(res.rmKm), ""],
    ["", "Markup (Conv+OH+Profit)", "", p.markupPct + "%", (res.markupKm/1000).toFixed(2), Math.round(res.markupKm), ""],
    ["", "EX-WORKS CABLE COST", res.totalWt.toFixed(1), "", (res.exWorksKm/1000).toFixed(2), Math.round(res.exWorksKm), "100.0%"],
    ["", "Freight & Packing", "", "", (res.freightKm/1000).toFixed(2), Math.round(res.freightKm), ""],
    ["", `FOR Delivered Total (${p.qty} km)`, (res.totalWt*p.qty).toFixed(1), "", (res.forKm/1000).toFixed(2), Math.round(res.orderVal), ""]
  ];
  const csv = rows.map(r => r.map(v => `"${String(v).replace(/"/g, '""')}"`).join(",")).join("\\n");
  const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `Cable_Quote_${p.cores}Cx${p.area}_${p.metal}_${p.volt.replace(" ", "")}.csv`;
  a.click();
}

// Initialize
initDropdowns();
loadRatesFromStorage();
recalculate();
</script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Generated index.html successfully. Size:", len(html_content), "bytes")