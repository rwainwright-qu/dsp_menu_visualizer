import json

with open('/sessions/nifty-bold-brown/mnt/uploads/provider_saved_menu (25).json') as f:
    sample_provider_raw = f.read()

with open('/sessions/nifty-bold-brown/mnt/uploads/menu_mapping_errors (11).csv', encoding='utf-8-sig') as f:
    sample_csv_raw = f.read()

sample_provider_json = json.dumps(sample_provider_raw).replace('</', '<\\/')
sample_csv_json = json.dumps(sample_csv_raw).replace('</', '<\\/')

HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DSP menu preview</title>
<style>
:root{
  --bg:#ffffff; --surface:#ffffff; --surface-2:#f7f7f5; --border:#ececea; --border-strong:#d8d6d1;
  --text:#191919; --text-secondary:#5c5b56; --text-muted:#8c8a83;
  --accent:#eb1700; --accent-hover:#c81400; --accent-bg:#fdeceb; --accent-border:#f6bcb4;
  --warn:#8a5a00; --warn-bg:#fbf1dc; --warn-border:#e8c27a;
  --err:#9c2b1f; --err-bg:#fbeae7; --err-border:#e8a89c;
  --radius:10px; --font:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
body{margin:0;font-family:var(--font);background:var(--bg);color:var(--text);font-size:14px;line-height:1.5}
a{color:var(--accent)}
header.top{background:var(--surface);border-bottom:1px solid var(--border);padding:16px 24px}
.eyebrow{font-size:11px;letter-spacing:.04em;text-transform:uppercase;color:var(--text-muted);margin:0 0 4px;display:flex;justify-content:space-between;align-items:center}
h1{font-size:20px;margin:0 0 2px;font-weight:600}
.sub{font-size:13px;color:var(--text-secondary);margin:0}
.meta{font-size:12px;color:var(--text-muted);margin-top:8px}
nav.tabs{display:flex;gap:4px;margin-top:16px;border-bottom:1px solid var(--border)}
nav.tabs button{background:none;border:none;padding:8px 14px;font-size:13px;color:var(--text-secondary);cursor:pointer;border-bottom:2px solid transparent;font-family:var(--font)}
nav.tabs button.active{color:var(--accent);border-bottom-color:var(--accent);font-weight:600}
main{padding:20px 24px;max-width:1200px;margin:0 auto}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.chip{background:var(--surface-2);border:1px solid var(--border);border-radius:999px;padding:4px 12px;font-size:12px;color:var(--text-secondary)}
.chip.warn{background:var(--warn-bg);border-color:var(--warn-border);color:var(--warn)}
.chip.err{background:var(--err-bg);border-color:var(--err-border);color:var(--err)}
.tabcount{display:inline-block;margin-left:4px;font-size:11px}
.clip-card{background:var(--surface);border:1px solid var(--err-border);border-radius:12px;padding:14px 16px;margin-bottom:12px}
.clip-card .clip-title{font-weight:700;font-size:14px;margin:0 0 4px;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.clip-card .clip-tag{font-size:11px;font-weight:600;color:var(--err);background:var(--err-bg);border:1px solid var(--err-border);border-radius:999px;padding:2px 9px}
.clip-card .crumb{font-size:12px;color:var(--text-secondary);margin:6px 0}
.clip-card .crumb .seg.missing{font-style:italic;color:var(--text-muted)}
.clip-card .crumb .sep{color:var(--text-muted);margin:0 4px}
.clip-card .clip-msg{font-size:12px;color:var(--text-muted);margin:6px 0 10px;font-family:ui-monospace,Menlo,Consolas,monospace}
.clip-card .clip-why,.clip-card .clip-fix{font-size:13px;margin:6px 0 0}
.clip-card .clip-fix{color:var(--text-secondary)}
.clip-card .clip-fix b{color:var(--text)}
.layout{display:grid;grid-template-columns:220px 1fr;gap:20px;margin-top:8px}
.sidebar{position:sticky;top:20px;align-self:start;max-height:calc(100vh - 40px);overflow-y:auto}
.sidebar button{display:flex;justify-content:space-between;align-items:center;width:100%;text-align:left;padding:9px 12px;border-radius:var(--radius);border:1px solid transparent;background:none;cursor:pointer;font-size:13px;color:var(--text);margin-bottom:2px;font-family:var(--font)}
.sidebar button:hover{background:var(--surface-2)}
.sidebar button.active{background:var(--accent-bg);border-color:var(--accent-border);color:var(--accent-hover);font-weight:700}
.sidebar .count{font-size:11px;color:var(--text-muted)}
.dot{width:6px;height:6px;border-radius:50%;background:var(--warn);display:inline-block;margin-left:6px}
.searchbar{margin-bottom:14px}
.searchbar input{width:100%;max-width:320px;padding:8px 12px;border:1px solid var(--border);border-radius:var(--radius);font-size:13px;font-family:var(--font)}
.cat-section{margin-bottom:28px;scroll-margin-top:12px}
.cat-heading{font-size:19px;font-weight:700;margin:0 0 14px;padding-bottom:10px;border-bottom:1px solid var(--border)}
.empty-note{color:var(--text-muted);font-size:13px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.pathable{cursor:help}
.pathable:hover{text-decoration:underline dotted var(--text-muted)}
.path-tooltip{position:fixed;z-index:50;background:#26261f;color:#fff;border-radius:6px;padding:6px 8px;font-size:11px;display:none;align-items:center;gap:8px;box-shadow:0 2px 10px rgba(0,0,0,.3);max-width:340px}
.path-tooltip .path-text{font-family:ui-monospace,Menlo,Consolas,monospace;word-break:break-all;color:#fff}
.path-tooltip .copy-btn{background:rgba(255,255,255,.15);border:1px solid rgba(255,255,255,.3);color:#fff;font-size:10px;padding:3px 7px;border-radius:4px;cursor:pointer;flex-shrink:0;font-family:var(--font)}
.path-tooltip .copy-btn:hover{background:rgba(255,255,255,.28)}
.card{background:var(--surface);border:1px solid var(--border);border-radius:16px;overflow:hidden;cursor:pointer;transition:box-shadow .15s,border-color .15s}
.card:hover{border-color:var(--border-strong);box-shadow:0 4px 14px rgba(0,0,0,.08)}
.card .imgwrap{height:128px;background:var(--surface-2);display:flex;align-items:center;justify-content:center;overflow:hidden}
.card img{width:100%;height:100%;object-fit:cover}
.card .imgwrap.empty{color:var(--text-muted);font-size:11px}
.card .body{padding:12px 14px}
.card .name{font-size:14px;font-weight:700;margin:0 0 4px;line-height:1.3}
.card .price{font-size:13px;color:var(--text-secondary);margin:0 0 6px}
.badge{display:inline-flex;align-items:center;gap:4px;font-size:11px;font-weight:600;color:var(--warn);background:var(--warn-bg);border:1px solid var(--warn-border);border-radius:999px;padding:2px 8px}
.overlay{position:fixed;inset:0;background:rgba(20,20,18,.5);display:flex;align-items:center;justify-content:center;padding:24px;z-index:10}
.panel{background:var(--surface);border-radius:20px;max-width:560px;width:100%;max-height:85vh;overflow-y:auto;padding:0 0 24px}
.panel .hero-img{width:100%;height:220px;background:var(--surface-2);display:flex;align-items:center;justify-content:center;overflow:hidden;color:var(--text-muted);font-size:12px}
.panel .hero-img img{width:100%;height:100%;object-fit:cover}
.panel .head{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;padding:20px 24px 0}
.panel h2{font-size:18px;font-weight:700;margin:0 0 4px}
.panel .desc{font-size:13px;color:var(--text-secondary);margin:8px 24px}
.panel .desc.missing{color:var(--text-muted);font-style:italic}
.panel .priceline,.panel .warnlist,.panel .extra,.panel .no-mods{margin-left:24px;margin-right:24px}
.closebtn{background:var(--surface);border:1px solid var(--border);border-radius:50%;width:30px;height:30px;cursor:pointer;font-size:14px;color:var(--text-secondary);box-shadow:0 1px 4px rgba(0,0,0,.12)}
.priceline{font-size:15px;font-weight:700;margin:10px 0}
.warnlist{margin:12px 0;display:flex;flex-direction:column;gap:6px}
.warnitem{font-size:12px;color:var(--warn);background:var(--warn-bg);border:1px solid var(--warn-border);border-radius:6px;padding:6px 10px}
.extra{border-top:1px solid var(--border);padding-top:10px;margin-top:10px}
.extra .exname{font-size:13px;font-weight:600;margin:0 0 6px;display:flex;align-items:baseline;gap:6px;flex-wrap:wrap}
.extra .exrule{color:var(--text-muted);font-weight:400;font-size:11px;text-transform:none;letter-spacing:0}
.opt-row{display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:13px;padding:4px 0;cursor:default}
.opt-row .optleft{display:flex;align-items:center;gap:8px;min-width:0}
.fake-radio,.fake-checkbox{width:17px;height:17px;flex-shrink:0;box-sizing:border-box;border:2px solid var(--text-secondary);position:relative}
.fake-radio{border-radius:50%}
.fake-checkbox{border-radius:4px}
.fake-radio.checked,.fake-checkbox.checked{border-color:var(--accent)}
.fake-checkbox.checked{background:var(--accent)}
.fake-radio.checked::after{content:"";position:absolute;inset:3px;border-radius:50%;background:var(--accent)}
.fake-checkbox.checked::after{content:"";position:absolute;left:5px;top:1px;width:4px;height:8px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(40deg)}
.opt-row .oname{color:var(--text)}
.opt-row .oname.default{font-weight:600}
.opt-row .oprice{color:var(--text-secondary);white-space:nowrap}
.stepper{display:flex;align-items:center;gap:6px}
.stepper button{width:24px;height:24px;border:1.5px solid var(--text-secondary);background:var(--surface);border-radius:50%;font-size:13px;line-height:1;color:var(--text);cursor:default}
.stepper .qty{min-width:16px;text-align:center;font-size:13px;font-weight:600}
details.nested{margin:6px 0 6px 12px;border-left:2px solid var(--border);padding-left:10px}
details.nested summary{cursor:pointer;font-size:12px;color:var(--accent);font-weight:600;margin-bottom:4px}
table.datatable{width:100%;border-collapse:collapse;font-size:13px}
table.datatable td,table.datatable th{padding:6px 10px;border-bottom:1px solid var(--border);text-align:left}
table.datatable th{color:var(--text-muted);font-weight:600;font-size:11px;text-transform:uppercase;letter-spacing:.03em}
.callout{background:var(--surface-2);border:1px solid var(--border);border-radius:var(--radius);padding:10px 14px;font-size:12px;color:var(--text-secondary);margin-top:14px}
.card-block{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:16px 20px;margin-bottom:16px}
footer{padding:24px;text-align:center;font-size:11px;color:var(--text-muted)}
.load-wrap{max-width:640px;margin:48px auto;padding:0 24px}
.load-card{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:24px 28px}
.field{margin-bottom:14px}
.field label{display:block;font-size:12px;color:var(--text-secondary);margin-bottom:4px}
.field input{width:100%;padding:9px 12px;border:1px solid var(--border);border-radius:var(--radius);font-size:13px;font-family:var(--font)}
.load-actions{display:flex;align-items:center;gap:12px;margin-top:18px}
.load-actions button.primary{background:var(--accent);color:#fff;border:1px solid var(--accent);padding:9px 16px;border-radius:var(--radius);font-size:13px;cursor:pointer;font-family:var(--font)}
.load-actions button.secondary{background:none;border:none;color:var(--accent);font-size:13px;cursor:pointer;font-family:var(--font);padding:9px 4px}
.status{margin-top:14px;font-size:12px;color:var(--text-secondary)}
.status.err{color:var(--err)}
.hint{font-size:11px;color:var(--text-muted);margin-top:10px}
.headlink{background:none;border:none;color:var(--accent);font-size:11px;cursor:pointer;font-family:var(--font);padding:0}
</style>
</head>
<body>

<div class="load-wrap" id="load-panel">
  <div class="load-card">
    <p class="eyebrow" style="margin-bottom:10px">DSP menu preview &middot; prototype</p>
    <h1 style="margin-bottom:6px">Load a menu</h1>
    <p class="sub" style="margin-bottom:18px">Point this at a provider menu export and its matching validation report, and it renders that store &mdash; no hardcoded location.</p>
    <div class="field">
      <label for="provider-url">Provider menu URL (the transformed DoorDash menu JSON)</label>
      <input id="provider-url" type="url" placeholder="https://.../provider_saved_menu.json">
    </div>
    <div class="field">
      <label for="csv-url">Validation report URL (the menu_mapping_errors CSV)</label>
      <input id="csv-url" type="url" placeholder="https://.../menu_mapping_errors.csv">
    </div>
    <div class="field">
      <label for="proxy-url">Proxy URL (only needed for Google Drive links)</label>
      <input id="proxy-url" type="url" placeholder="https://your-worker.workers.dev">
    </div>
    <div class="load-actions">
      <button class="primary" id="load-btn">Load menu</button>
      <button class="secondary" id="sample-btn">Load sample data instead</button>
    </div>
    <p class="status" id="load-status"></p>
    <p class="hint">Non-Drive URLs are fetched directly from your browser and need to allow cross-origin requests (CORS) from this page's origin. Google Drive links are routed through the proxy URL above, since Drive itself doesn't support cross-origin fetches — see drive_proxy_worker.js for a proxy you can deploy in a few minutes. The proxy URL is remembered on this device.</p>
  </div>
</div>

<div id="app" style="display:none">
<header class="top">
  <p class="eyebrow"><span>DSP menu preview &middot; prototype</span><button class="headlink" id="change-menu-btn">Load a different menu</button></p>
  <h1 id="menu-title"></h1>
  <p class="sub" id="menu-sub"></p>
  <p class="meta" id="menu-meta"></p>
  <div class="chips" id="chips"></div>
  <nav class="tabs" id="tabs">
    <button data-tab="storefront" class="active">Storefront preview</button>
    <button data-tab="data">Menu data</button>
    <button data-tab="validation">Validation report</button>
    <button data-tab="clipped">Clipped items <span class="tabcount" id="clip-count"></span></button>
  </nav>
</header>
<main id="main"></main>
<div id="modal-root"></div>
<footer>Renders whatever provider menu and validation report you point it at &mdash; generic layout only, not a DoorDash product surface.</footer>
</div>

<div class="path-tooltip" id="path-tooltip">
  <code class="path-text"></code>
  <button class="copy-btn" type="button">Copy</button>
</div>

<script type="application/json" id="sample-provider">__SAMPLE_PROVIDER__</script>
<script type="application/json" id="sample-csv">__SAMPLE_CSV__</script>
<script>
var SAMPLE_PROVIDER = JSON.parse(document.getElementById("sample-provider").textContent);
var SAMPLE_CSV = JSON.parse(document.getElementById("sample-csv").textContent);
var WARN_LABEL = {
  MissingTitle: "No merchant-facing title set for DoorDash",
  MissingDescription: "No description set",
  MissingImage: "No image configured — DoorDash requires one",
  MissingCalories: "No calorie count set"
};
// Categories that cause an item (or its whole branch) to be removed from the
// transformed DoorDash menu entirely, rather than just flagged as a warning.
// Confirmed against the real transformation logic — see "DoorDash - Selection
// Logic, Menu Clipping and Optional Warnings".
var CLIP_REASONS = {
  Depth: {
    label: "Menu depth exceeded",
    why: "This item's modifier structure goes deeper than DoorDash's 11-level limit (portioned items count as two levels each). Rather than show a broken ordering flow, DoorDash removes the item.",
    fix: "Flatten the modifier structure for this item so its deepest path fits within 11 levels."
  },
  VirtualGroup: {
    label: "Virtual group not supported",
    why: "This item's modifier structure includes a virtual group, which DoorDash's ordering integration doesn't support. The item is removed to avoid an invalid menu structure.",
    fix: "Reconfigure the item so its modifier hierarchy doesn't rely on a virtual group."
  },
  DoubleItemGroup: {
    label: "Stacked modifier groups",
    why: "This item has two modifier groups stacked directly on top of each other with no selectable item between them, which DoorDash can't render or validate selections for.",
    fix: "Restructure the modifiers so there's always a selectable item between any two modifier groups."
  },
  RequiredSelection: {
    label: "No eligible options for a required choice",
    why: "This item has a required modifier group, but every option in that group is currently disabled — a customer would have no valid way to complete the order. The item is removed until a valid choice exists.",
    fix: "Enable at least one option in the required group, or remove the requirement."
  }
};
var FULL_PATH_INDEX = {};
var ID_INDEX = {};
var DATA = null;
var state = { tab: "storefront", catIdx: 0, search: "", selected: null };

function money(n){ return "$" + Number(n).toFixed(2); }

function toDollars(cents){
  if(cents == null) return 0;
  return Math.round(cents) / 100;
}

function stripSuffix(msid){
  return (msid || "").replace(/_\d+$/, "");
}

// Walks the raw provider menu tree (categories -> items -> extras -> options
// -> nested extras...) and records every node's stripped path and its bare
// trailing id, so clipped-item paths (which point at nodes that no longer
// exist in the transformed output) can still be resolved to a human-readable
// name where the same id appears elsewhere in the menu.
function indexTree(node){
  var msid = stripSuffix(node.merchant_supplied_id || "");
  if(msid){
    if(!(msid in FULL_PATH_INDEX)) FULL_PATH_INDEX[msid] = node.name;
    var segs = msid.split("-");
    var lastId = segs[segs.length - 1];
    if(lastId && !(lastId in ID_INDEX)) ID_INDEX[lastId] = node.name;
  }
  (node.items || []).forEach(indexTree);
  (node.extras || []).forEach(indexTree);
  (node.options || []).forEach(indexTree);
}

// Builds a best-effort breadcrumb for a clipped item's path. The first
// segment is the location id and is skipped. Each remaining segment is
// resolved against the exact cumulative path first (still present in the
// current menu), then falls back to matching just that id anywhere else in
// the tree (present, but not at this position — i.e. moved or removed from
// this branch), then falls back to the raw id if it can't be resolved at all.
function pathBreadcrumb(fullPath){
  var segs = (fullPath || "").split("-");
  var cum = "";
  var out = [];
  segs.forEach(function(seg, i){
    cum = cum ? cum + "-" + seg : seg;
    if(i === 0) return;
    if(FULL_PATH_INDEX[cum]){
      out.push({ name: FULL_PATH_INDEX[cum], id: seg, present: true });
    } else if(ID_INDEX[seg]){
      out.push({ name: ID_INDEX[seg], id: seg, present: false });
    } else {
      out.push({ name: null, id: seg, present: false });
    }
  });
  return out;
}

function parseCsvLine(line){
  var result = [];
  var cur = "";
  var inQuotes = false;
  for(var i=0;i<line.length;i++){
    var ch = line[i];
    if(inQuotes){
      if(ch === '"'){
        if(line[i+1] === '"'){ cur += '"'; i++; }
        else inQuotes = false;
      } else cur += ch;
    } else {
      if(ch === '"') inQuotes = true;
      else if(ch === ','){ result.push(cur); cur = ""; }
      else cur += ch;
    }
  }
  result.push(cur);
  return result;
}

function parseValidationCsv(text){
  var lines = text.split(/\r?\n/).filter(function(l){ return l.length > 0; });
  var headerIdx = -1;
  for(var i=0;i<lines.length;i++){
    if(lines[i].indexOf("ErrorType") === 0){ headerIdx = i; break; }
  }
  if(headerIdx === -1){
    throw new Error("couldn't find the 'ErrorType' header row in the validation report");
  }
  var meta = {};
  for(var i=0;i<headerIdx;i++){
    var idx = lines[i].indexOf(":");
    if(idx > -1) meta[lines[i].slice(0, idx).trim()] = lines[i].slice(idx + 1).trim();
  }
  var header = parseCsvLine(lines[headerIdx]);
  var rows = [];
  for(var i=headerIdx+1;i<lines.length;i++){
    var cells = parseCsvLine(lines[i]);
    var row = {};
    header.forEach(function(h, idx){ row[h] = cells[idx] !== undefined ? cells[idx] : ""; });
    rows.push(row);
  }
  return { meta: meta, rows: rows };
}

function transformOption(op, selector, maxChoiceQty){
  var isDefault = !!op.default;
  var out = {
    name: op.name,
    path: op.merchant_supplied_id || "",
    price: toDollars(op.price || 0),
    base_price: toDollars(op.base_price || 0),
    default: isDefault,
    active: op.active !== false,
    extras: (op.extras || []).map(transformExtra)
  };
  if(selector === "stepper"){
    out.qty = isDefault ? 1 : 0;
    out.max_qty = maxChoiceQty;
  }
  return out;
}

function transformExtra(ex){
  var minNum = ex.min_num_options || 0;
  var maxNum = ex.max_num_options;
  var maxChoiceQty = ex.max_option_choice_quantity;
  var selector;
  if(maxChoiceQty && maxChoiceQty > 1) selector = "stepper";
  else if(maxNum === 1) selector = "radio";
  else selector = "checkbox";
  return {
    name: ex.name,
    path: ex.merchant_supplied_id || "",
    min: minNum,
    max: maxNum,
    free: ex.num_free_options,
    required: minNum >= 1,
    selector: selector,
    max_choice_qty: maxChoiceQty,
    options: (ex.options || []).map(function(op){ return transformOption(op, selector, maxChoiceQty); })
  };
}

function transformItem(it, byPath){
  var pathkey = stripSuffix(it.merchant_supplied_id);
  var warnings = byPath[pathkey] || [];
  return {
    name: it.name,
    path: it.merchant_supplied_id || "",
    description: it.description || "",
    price: toDollars(it.price || 0),
    base_price: toDollars(it.base_price || 0),
    image: it.original_image_url,
    is_alcohol: !!it.is_alcohol,
    active: it.active !== false,
    pathkey: pathkey,
    warnings: warnings,
    extras: (it.extras || []).map(transformExtra)
  };
}

function escapeAttr(s){
  return String(s == null ? "" : s).replace(/&/g,"&amp;").replace(/"/g,"&quot;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
}

function buildDataset(providerDoc, csvText){
  if(!providerDoc || !providerDoc.menu || !providerDoc.menu.categories){
    throw new Error("the provider menu JSON doesn't have the expected menu.categories structure");
  }
  var parsed = parseValidationCsv(csvText);
  var byPath = {};
  parsed.rows.forEach(function(r){
    var key = r.MenuItemPath;
    if(!byPath[key]) byPath[key] = [];
    byPath[key].push({ category: r.ErrorCategory, message: r.ErrorMessage });
  });
  var categories = providerDoc.menu.categories.map(function(c){
    var items = (c.items || []).map(function(it){ return transformItem(it, byPath); });
    var warningCount = items.reduce(function(a, it){ return a + it.warnings.length; }, 0);
    return { name: c.name, items: items, warning_count: warningCount };
  });
  FULL_PATH_INDEX = {};
  ID_INDEX = {};
  providerDoc.menu.categories.forEach(indexTree);
  var clippedItems = parsed.rows.filter(function(r){ return !!CLIP_REASONS[r.ErrorCategory]; }).map(function(r){
    return {
      category: r.ErrorCategory,
      title: r.MenuItemTitle,
      path: r.MenuItemPath,
      message: r.ErrorMessage,
      crumbs: pathBreadcrumb(r.MenuItemPath)
    };
  });
  return {
    store: providerDoc.store || {},
    open_hours: providerDoc.open_hours || [],
    special_hours: providerDoc.special_hours || [],
    reference: providerDoc.reference || "",
    menu: { name: providerDoc.menu.name, subtitle: providerDoc.menu.subtitle, categories: categories },
    validation_meta: parsed.meta,
    validation_report: parsed.rows,
    clipped_items: clippedItems
  };
}

function setStatus(msg, isError){
  var el = document.getElementById("load-status");
  el.textContent = msg || "";
  el.className = isError ? "status err" : "status";
}

function showApp(){
  document.getElementById("load-panel").style.display = "none";
  document.getElementById("app").style.display = "block";
  render();
}

function backToLoad(){
  DATA = null;
  document.getElementById("app").style.display = "none";
  document.getElementById("load-panel").style.display = "block";
  setStatus("", false);
}

function handleFetchJson(res){
  if(!res.ok) throw new Error("provider menu request failed with status " + res.status);
  return res.json();
}

function handleFetchText(res){
  if(!res.ok) throw new Error("validation report request failed with status " + res.status);
  return res.text();
}

function describeFetchError(err){
  var msg = err && err.message ? err.message : String(err);
  return "Couldn't load those files (" + msg + "). If both URLs are correct, this is usually a CORS restriction — the hosting server needs to allow cross-origin requests from this page.";
}

var DRIVE_HOSTS = ["drive.google.com", "docs.google.com", "drive.usercontent.google.com"];

function isDriveUrl(url){
  try {
    var host = new URL(url).hostname;
    return DRIVE_HOSTS.indexOf(host) !== -1;
  } catch(e){
    return false;
  }
}

function getProxyUrl(){
  return (document.getElementById("proxy-url").value || "").trim();
}

function resolveFetchUrl(url){
  if(!isDriveUrl(url)) return url;
  var proxy = getProxyUrl();
  if(!proxy) throw new Error(url + " is a Google Drive link, but no proxy URL is set — Drive doesn't allow direct cross-origin fetches, so paste your deployed proxy's URL into the Proxy URL field first");
  return proxy.replace(/\/$/, "") + "?url=" + encodeURIComponent(url);
}

function loadFromUrls(){
  var providerUrl = document.getElementById("provider-url").value.trim();
  var csvUrl = document.getElementById("csv-url").value.trim();
  if(!providerUrl || !csvUrl){
    setStatus("Enter both a provider menu URL and a validation report URL.", true);
    return;
  }
  var proxyUrl = getProxyUrl();
  if(proxyUrl) localStorage.setItem("dsp-preview-proxy-url", proxyUrl);
  var providerFetchUrl, csvFetchUrl;
  try {
    providerFetchUrl = resolveFetchUrl(providerUrl);
    csvFetchUrl = resolveFetchUrl(csvUrl);
  } catch(e){
    setStatus(e.message, true);
    return;
  }
  setStatus("Loading…", false);
  Promise.all([
    fetch(providerFetchUrl).then(handleFetchJson),
    fetch(csvFetchUrl).then(handleFetchText)
  ]).then(function(results){
    try {
      DATA = buildDataset(results[0], results[1]);
    } catch(e){
      setStatus("Loaded the files, but couldn't parse them (" + e.message + ").", true);
      return;
    }
    state = { tab: "storefront", catIdx: 0, search: "", selected: null };
    showApp();
  }).catch(function(err){
    setStatus(describeFetchError(err), true);
  });
}

function loadSample(){
  setStatus("Loading sample data…", false);
  try {
    DATA = buildDataset(JSON.parse(SAMPLE_PROVIDER), SAMPLE_CSV);
    state = { tab: "storefront", catIdx: 0, search: "", selected: null };
    showApp();
  } catch(e){
    setStatus("Couldn't load sample data (" + e.message + ").", true);
  }
}

function warnBadge(count){
  if(!count) return "";
  return '<span class="badge">' + count + " warning" + (count===1?"":"s") + "</span>";
}

function renderChips(){
  var counts = {};
  DATA.menu.categories.forEach(function(c){
    c.items.forEach(function(it){
      it.warnings.forEach(function(w){ counts[w.category] = (counts[w.category]||0)+1; });
    });
  });
  var totalItems = DATA.menu.categories.reduce(function(a,c){return a+c.items.length},0);
  var totalWarn = Object.keys(counts).reduce(function(a,k){return a+counts[k]},0);
  var html = '<span class="chip">' + totalItems + " items</span>";
  html += '<span class="chip">' + DATA.menu.categories.length + " categories</span>";
  html += '<span class="chip warn">' + totalWarn + " total warnings</span>";
  if(DATA.clipped_items.length){
    html += '<span class="chip err">' + DATA.clipped_items.length + " item" + (DATA.clipped_items.length === 1 ? "" : "s") + " clipped</span>";
  }
  Object.keys(counts).forEach(function(k){
    html += '<span class="chip warn">' + k + ": " + counts[k] + "</span>";
  });
  document.getElementById("chips").innerHTML = html;
  var clipCountEl = document.getElementById("clip-count");
  if(clipCountEl) clipCountEl.textContent = "(" + DATA.clipped_items.length + ")";
}

function renderSidebar(){
  var html = "";
  DATA.menu.categories.forEach(function(c, i){
    html += '<button data-cat="' + i + '" class="' + (i===state.catIdx?"active":"") + '">' +
      "<span>" + c.name + "</span>" +
      '<span class="count">' + c.items.length + (c.warning_count?'<span class="dot"></span>':"") + "</span>" +
      "</button>";
  });
  return html;
}

function itemMatches(it, term){
  if(!term) return true;
  return it.name.toLowerCase().indexOf(term.toLowerCase()) !== -1;
}

function cardHtml(it, catIdx, itemIdx){
  var html = '<div class="card" data-cat="' + catIdx + '" data-item="' + itemIdx + '">';
  if(it.image){
    html += '<div class="imgwrap"><img src="' + it.image + '" loading="lazy" alt=""></div>';
  } else {
    html += '<div class="imgwrap empty">No image</div>';
  }
  html += '<div class="body">';
  html += '<p class="name pathable" data-path="' + escapeAttr(it.path) + '">' + it.name + "</p>";
  html += '<p class="price">' + money(it.price) + (it.base_price!==it.price ? " delivery &middot; " + money(it.base_price) + " pickup" : "") + "</p>";
  html += warnBadge(it.warnings.length);
  html += "</div></div>";
  return html;
}

function renderSections(){
  var search = state.search;
  var anyShown = false;
  var html = "";
  DATA.menu.categories.forEach(function(cat, catIdx){
    var items = cat.items.filter(function(it){ return itemMatches(it, search); });
    if(search && !items.length) return;
    anyShown = true;
    html += '<section class="cat-section" id="cat-' + catIdx + '" data-cat-idx="' + catIdx + '">';
    html += '<h2 class="cat-heading">' + cat.name + "</h2>";
    html += '<div class="grid">';
    if(items.length){
      items.forEach(function(it){
        html += cardHtml(it, catIdx, cat.items.indexOf(it));
      });
    } else {
      html += '<p class="empty-note">No items in this category.</p>';
    }
    html += "</div></section>";
  });
  if(!anyShown){
    html = '<p style="color:var(--text-muted);font-size:13px">No items match your search.</p>';
  }
  return html;
}

var groupCounter = 0;

function extraRule(ex){
  var rule = "";
  if(ex.selector === "stepper"){
    rule = "add up to " + ex.max_choice_qty + " of each, " + ex.max + " total";
  } else if(ex.selector === "radio"){
    rule = ex.required ? "required, pick 1" : "optional, pick up to 1";
  } else {
    if(ex.required) rule = "pick " + ex.min + (ex.max!=null ? "–" + ex.max : "+");
    else rule = "optional, up to " + (ex.max!=null ? ex.max : "any");
  }
  if(ex.free) rule += " · " + ex.free + " free";
  return rule;
}

function renderOptionRow(op, selector){
  var nameSpan = '<span class="oname pathable' + (op.default?" default":"") + '" data-path="' + escapeAttr(op.path) + '">' + op.name + "</span>";
  var left = "";
  if(selector === "radio"){
    left = '<span class="fake-radio' + (op.default ? " checked" : "") + '" role="radio" aria-checked="' + (op.default ? "true" : "false") + '"></span>' + nameSpan;
  } else if(selector === "checkbox"){
    left = '<span class="fake-checkbox' + (op.default ? " checked" : "") + '" role="checkbox" aria-checked="' + (op.default ? "true" : "false") + '"></span>' + nameSpan;
  } else {
    left = nameSpan + '<div class="stepper"><button disabled>−</button><span class="qty">' + op.qty + '</span><button disabled>+</button></div>';
  }
  return '<div class="opt-row"><div class="optleft">' + left + '</div>' +
    '<span class="oprice">' + (op.price ? "+" + money(op.price) : "included") + "</span></div>";
}

function renderExtras(extras, depth){
  var html = "";
  extras.forEach(function(ex){
    groupCounter++;
    var wrap = depth > 0;
    var header = '<span class="pathable" data-path="' + escapeAttr(ex.path) + '">' + ex.name + '</span> <span class="exrule">(' + extraRule(ex) + ')</span>';
    if(wrap) html += '<details class="nested"><summary>' + header + "</summary>";
    else html += '<div class="extra"><p class="exname">' + header + "</p>";
    ex.options.forEach(function(op){
      html += renderOptionRow(op, ex.selector);
      if(op.extras && op.extras.length){
        html += renderExtras(op.extras, depth+1);
      }
    });
    html += wrap ? "</details>" : "</div>";
  });
  return html;
}

function renderModal(){
  if(state.selected == null){ document.getElementById("modal-root").innerHTML = ""; return; }
  var cat = DATA.menu.categories[state.selected.cat];
  var it = cat.items[state.selected.item];
  var html = '<div class="overlay" id="overlay"><div class="panel">';
  html += '<div class="hero-img">' + (it.image ? '<img src="' + it.image + '" alt="">' : "No image") + "</div>";
  html += '<div class="head"><div><h2 class="pathable" data-path="' + escapeAttr(it.path) + '">' + it.name + "</h2></div>" +
    '<button class="closebtn" id="closebtn">&times;</button></div>';
  html += it.description ?
    '<p class="desc">' + it.description + "</p>" :
    '<p class="desc missing">No description set</p>';
  html += '<p class="priceline">' + money(it.price) + " delivery &middot; " + money(it.base_price) + " pickup</p>";
  if(it.warnings.length){
    html += '<div class="warnlist">';
    it.warnings.forEach(function(w){
      html += '<div class="warnitem">' + (WARN_LABEL[w.category] || w.message) + "</div>";
    });
    html += "</div>";
  }
  if(it.extras.length){
    groupCounter = groupCounter;
    html += renderExtras(it.extras, 0);
  } else {
    html += '<p class="no-mods" style="color:var(--text-muted);font-size:13px;margin-top:10px">No modifiers on this item.</p>';
  }
  html += "</div></div>";
  document.getElementById("modal-root").innerHTML = html;
  document.getElementById("overlay").addEventListener("click", function(e){
    if(e.target.id === "overlay"){ state.selected = null; renderModal(); }
  });
  document.getElementById("closebtn").addEventListener("click", function(){
    state.selected = null; renderModal();
  });
}

function renderDataTab(){
  var html = '<div class="card-block">';
  html += '<table class="datatable">';
  html += "<tr><th>Field</th><th>Value</th></tr>";
  html += "<tr><td>Merchant supplied id</td><td>" + (DATA.store.merchant_supplied_id||"") + "</td></tr>";
  html += "<tr><td>Provider type</td><td>" + (DATA.store.provider_type||"") + "</td></tr>";
  html += "<tr><td>Timezone</td><td>" + (DATA.store.timezone||"") + "</td></tr>";
  html += "<tr><td>Menu</td><td>" + DATA.menu.name + " &mdash; " + DATA.menu.subtitle + "</td></tr>";
  html += "<tr><td>Reference</td><td>" + DATA.reference + "</td></tr>";
  html += "</table></div>";
  html += '<div class="card-block"><p style="font-weight:600;margin:0 0 8px">Open hours</p><table class="datatable"><tr><th>Day</th><th>Hours</th></tr>';
  DATA.open_hours.forEach(function(h){
    html += "<tr><td>" + h.day_index + "</td><td>" + h.start_time + " – " + h.end_time + "</td></tr>";
  });
  html += "</table></div>";
  if(DATA.special_hours.length){
    html += '<div class="card-block"><p style="font-weight:600;margin:0 0 8px">Special hours</p><table class="datatable">';
    DATA.special_hours.forEach(function(h){ html += "<tr><td>" + JSON.stringify(h) + "</td></tr>"; });
    html += "</table></div>";
  }
  html += '<div class="callout">Tax and discount configuration live on the Qu side only &mdash; they never appear in the DoorDash menu payload, so there is nothing to show for them here.<br><br>DoorDash has ignored item-level sort order since 2022 (items rank by their own popularity signal) &mdash; only category and modifier-group order carry through. Item order in the storefront preview reflects the source menu order, not the live storefront order.</div>';
  return html;
}

function renderValidationTab(){
  var html = '<div class="card-block">';
  html += "<p style='font-size:12px;color:var(--text-muted);margin:0 0 12px'>" + DATA.validation_report.length + " warnings from the validation report" + (DATA.validation_meta["LocationId"] ? " for location " + DATA.validation_meta["LocationId"] : "") + ".</p>";
  html += '<table class="datatable"><tr><th>Category</th><th>Item</th><th>Path</th><th>Message</th></tr>';
  DATA.validation_report.forEach(function(r){
    html += "<tr><td>" + r.ErrorCategory + "</td><td>" + r.MenuItemTitle + "</td><td>" + r.MenuItemPath + "</td><td>" + r.ErrorMessage + "</td></tr>";
  });
  html += "</table></div>";
  return html;
}

function crumbHtml(crumbs){
  if(!crumbs || !crumbs.length) return "";
  return crumbs.map(function(seg){
    var label = seg.name ? escapeAttr(seg.name) : seg.id;
    var cls = "seg" + (seg.present ? "" : " missing");
    var suffix = seg.present ? "" : (seg.name ? " (not here anymore)" : "");
    return '<span class="' + cls + '">' + label + suffix + "</span>";
  }).join('<span class="sep">›</span>');
}

function renderClippedTab(){
  var items = DATA.clipped_items;
  var html = '<div class="card-block">';
  if(!items.length){
    html += "<p style='font-size:13px;color:var(--text-muted);margin:0'>No items are being clipped from this menu right now — nothing in the validation report matches a menu-removal rule.</p>";
    html += "</div>";
    return html;
  }
  html += "<p style='font-size:12px;color:var(--text-muted);margin:0 0 14px'>" + items.length + " item" + (items.length === 1 ? "" : "s") + " removed from the transformed DoorDash menu because of a hard menu-clipping rule. These won't appear anywhere in the storefront preview or on the live DoorDash menu until fixed.</p>";
  html += "</div>";
  items.forEach(function(row){
    var reason = CLIP_REASONS[row.category] || { label: row.category, why: row.message, fix: "" };
    html += '<div class="clip-card">';
    html += '<p class="clip-title"><span>' + escapeAttr(row.title) + '</span><span class="clip-tag">' + escapeAttr(reason.label) + "</span></p>";
    html += '<div class="crumb">' + crumbHtml(row.crumbs) + "</div>";
    html += '<div class="clip-msg">' + escapeAttr(row.message) + ' &middot; <span class="pathable" data-path="' + escapeAttr(row.path) + '">path</span></div>';
    html += '<p class="clip-why">' + escapeAttr(reason.why) + "</p>";
    if(reason.fix) html += '<p class="clip-fix"><b>How to fix:</b> ' + escapeAttr(reason.fix) + "</p>";
    html += "</div>";
  });
  return html;
}

function renderSectionsOnly(){
  var el = document.getElementById("sections");
  if(el){ el.innerHTML = renderSections(); bindItemClicks(); setupScrollSpy(); }
}

function bindCategoryClicks(){
  document.querySelectorAll(".sidebar button").forEach(function(b){
    b.addEventListener("click", function(){
      var idx = b.getAttribute("data-cat");
      state.catIdx = parseInt(idx);
      document.querySelectorAll(".sidebar button").forEach(function(x){ x.classList.remove("active"); });
      b.classList.add("active");
      var target = document.getElementById("cat-" + idx);
      if(target) target.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });
}

function bindItemClicks(){
  document.querySelectorAll(".card").forEach(function(b){
    b.addEventListener("click", function(){
      state.selected = { cat: parseInt(b.getAttribute("data-cat")), item: parseInt(b.getAttribute("data-item")) };
      renderModal();
    });
  });
}

var sectionObserver = null;

function setupScrollSpy(){
  if(typeof IntersectionObserver === "undefined") return;
  if(sectionObserver) sectionObserver.disconnect();
  var sections = document.querySelectorAll(".cat-section");
  if(!sections.length) return;
  sectionObserver = new IntersectionObserver(function(entries){
    entries.forEach(function(entry){
      if(!entry.isIntersecting) return;
      var idx = entry.target.getAttribute("data-cat-idx");
      state.catIdx = parseInt(idx);
      document.querySelectorAll(".sidebar button").forEach(function(b){
        b.classList.toggle("active", b.getAttribute("data-cat") === idx);
      });
    });
  }, { rootMargin: "-10% 0px -70% 0px", threshold: 0 });
  sections.forEach(function(s){ sectionObserver.observe(s); });
}

var tooltipHideTimer = null;
var currentPath = "";

function showPathTooltip(el, path){
  if(!path) return;
  clearTimeout(tooltipHideTimer);
  currentPath = path;
  var tip = document.getElementById("path-tooltip");
  tip.querySelector(".path-text").textContent = path;
  tip.querySelector(".copy-btn").textContent = "Copy";
  tip.style.display = "flex";
  var rect = el.getBoundingClientRect();
  var tipRect = tip.getBoundingClientRect();
  var top = rect.bottom + 6;
  var left = rect.left;
  if(left + tipRect.width > window.innerWidth - 8) left = Math.max(8, window.innerWidth - tipRect.width - 8);
  if(top + tipRect.height > window.innerHeight - 8) top = rect.top - tipRect.height - 6;
  tip.style.top = top + "px";
  tip.style.left = left + "px";
}

function hidePathTooltipSoon(){
  clearTimeout(tooltipHideTimer);
  tooltipHideTimer = setTimeout(function(){
    document.getElementById("path-tooltip").style.display = "none";
  }, 200);
}

function cancelHidePathTooltip(){
  clearTimeout(tooltipHideTimer);
}

function copyToClipboard(text){
  if(navigator.clipboard && navigator.clipboard.writeText){
    return navigator.clipboard.writeText(text);
  }
  return new Promise(function(resolve, reject){
    try {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      document.body.removeChild(ta);
      resolve();
    } catch(e){ reject(e); }
  });
}

function render(){
  document.getElementById("menu-title").textContent = DATA.menu.name;
  document.getElementById("menu-sub").textContent = DATA.menu.subtitle;
  document.getElementById("menu-meta").textContent = "Store " + (DATA.store.merchant_supplied_id||"") + " · " + DATA.reference;
  renderChips();
  var tabs = document.querySelectorAll("#tabs button");
  tabs.forEach(function(b){ b.classList.toggle("active", b.getAttribute("data-tab")===state.tab); });
  var main = document.getElementById("main");
  if(state.tab === "storefront"){
    main.innerHTML = '<div class="searchbar"><input id="search" placeholder="Search all items" value="' + escapeAttr(state.search) + '"></div>' +
      '<div class="layout"><div class="sidebar">' + renderSidebar() + '</div><div id="sections">' + renderSections() + "</div></div>";
    document.getElementById("search").addEventListener("input", function(e){ state.search = e.target.value; renderSectionsOnly(); });
    bindCategoryClicks();
    bindItemClicks();
    setupScrollSpy();
  } else if(state.tab === "data"){
    main.innerHTML = renderDataTab();
  } else if(state.tab === "clipped"){
    main.innerHTML = renderClippedTab();
  } else {
    main.innerHTML = renderValidationTab();
  }
  renderModal();
}

try {
  var savedProxy = localStorage.getItem("dsp-preview-proxy-url");
  if(savedProxy) document.getElementById("proxy-url").value = savedProxy;
} catch(e){}

document.getElementById("load-btn").addEventListener("click", loadFromUrls);
document.getElementById("sample-btn").addEventListener("click", loadSample);
document.getElementById("change-menu-btn").addEventListener("click", backToLoad);
document.querySelectorAll("#tabs button").forEach(function(b){
  b.addEventListener("click", function(){
    state.tab = b.getAttribute("data-tab");
    state.selected = null;
    render();
  });
});

document.addEventListener("mouseover", function(e){
  var target = e.target.closest ? e.target.closest("[data-path]") : null;
  if(target) showPathTooltip(target, target.getAttribute("data-path"));
});
document.addEventListener("mouseout", function(e){
  var target = e.target.closest ? e.target.closest("[data-path]") : null;
  if(target) hidePathTooltipSoon();
});
document.getElementById("path-tooltip").addEventListener("mouseover", cancelHidePathTooltip);
document.getElementById("path-tooltip").addEventListener("mouseout", hidePathTooltipSoon);
document.querySelector("#path-tooltip .copy-btn").addEventListener("click", function(){
  var btn = document.querySelector("#path-tooltip .copy-btn");
  copyToClipboard(currentPath).then(function(){
    btn.textContent = "Copied";
    setTimeout(function(){ btn.textContent = "Copy"; }, 1200);
  }).catch(function(){
    btn.textContent = "Copy failed";
  });
});
</script>
</body>
</html>
"""

HTML = HTML.replace("__SAMPLE_PROVIDER__", sample_provider_json)
HTML = HTML.replace("__SAMPLE_CSV__", sample_csv_json)

with open('/sessions/nifty-bold-brown/mnt/outputs/dsp_menu_preview.html', 'w') as f:
    f.write(HTML)

print("wrote", len(HTML), "bytes")
