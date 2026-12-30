# Builds the thesis page: the measure (framework) and the explorer of the 15 optimised plans.
import json, re
d=json.load(open("/home/claude/msc/data.json"))
base=d["base"]; plans=d["plans"]; fit=d["fit"]
NAMES={1:"Low Density Residential",2:"Medium Density Residential",3:"High Density Residential",4:"Commercial Services",5:"Hotels and Chalets",6:"Warehouses and Storages",
7:"Elementary Schools",8:"Middle Schools",9:"Secondary Schools",10:"Elementary and Middle Schools",11:"Middle and Secondary School",12:"Elementary, Middle and Secondary School",
13:"Healthcare Unit",14:"Healthcare Center",15:"Open Court B",16:"Open Court C",17:"Sportive Club",18:"Banks",19:"Tourism",20:"Factories and Companies",21:"Administrative",
22:"Churches",23:"Mosques",24:"Cultural Services",25:"Parking",26:"NBHD Park",27:"Cluster Park",28:"Low Density Mixed Commercial Residential",29:"Medium Density Mixed Commercial Residential",
30:"High Density Mixed Commercial Residential",31:"Low Density Mixed Residential A",32:"Medium Density Mixed Residential A",33:"High Density Mixed Residential A",
34:"Low Density Mixed Residential B",35:"Medium Density Mixed Residential B",36:"High Density Mixed Residential B",37:"Low Density Mixed Services Residential",
38:"Medium Density Mixed Services Residential",39:"High Density Mixed Services Residential",40:"Vacant Lands",41:"Telecommunications Services",42:"Youth Services",43:"Public Amenities",
44:"Regional Education",45:"Regional Scale Healthcare",46:"Regional Scale Mosques",47:"Regional Scale Churches"}
COL={1:"#fbf3c0",2:"#f6e07a",3:"#e8bd2f",4:"#d9483b",5:"#f09a8f",6:"#9a9a9a",7:"#d3e4f5",8:"#aecdea",9:"#86b3dd",10:"#5b97cf",11:"#3a7bb8",12:"#245f99",44:"#143f6b",
13:"#f6bcd4",14:"#e17aa4",45:"#b23a6c",15:"#bfe5de",16:"#84cdc1",17:"#43a795",18:"#a04fb0",19:"#f59f2a",20:"#6d5a4e",21:"#5d6c75",22:"#d8c8ec",23:"#b79ddb",46:"#8f6dbf",47:"#6b4c9c",
24:"#9b6427",25:"#cfd2d6",26:"#93cc78",27:"#4f9f3e",28:"#fbd3a6",29:"#f5aa62",30:"#e07f28",31:"#eedac9",32:"#d9ad88",33:"#b97e50",34:"#e9dcae",35:"#cfb76c",36:"#a88e33",
37:"#d8e4b6",38:"#b8ce7a",39:"#92b041",40:"#f3f3f3",41:"#3e415c",42:"#12a5a5",43:"#7b8c99"}
GROUPS=[("Residential",[1,2,3]),("Mixed residential and commercial",[28,29,30,31,32,33,34,35,36]),("Mixed residential and services",[37,38,39]),("Commercial, hotels, banks, tourism",[4,5,18,19]),
("Education",[7,8,9,10,11,12,44]),("Healthcare",[13,14,45]),("Sport and youth",[15,16,17,42]),("Religious and cultural",[22,23,46,47,24]),("Parks",[26,27]),
("Administrative and public amenities",[21,43,41]),("Industry, storage, parking, vacant",[20,6,25,40])]
STD={7:(10336,15504),8:(4204,6306),9:(7206,7206),10:(14540,21810),11:(11265,15771),12:(24185,33859),13:(901,6490),14:(1202,3756),15:(12019,24039),16:(18029,36058),
     17:(30049,66107),24:(601,1202),26:(48078,99761),27:(18029,48078),42:(12019,24039)}
ROLE={3:"Least deficiency",6:"Optimum suitability",8:"Optimum compactness",12:"Least surplus",15:"Optimum accessibility"}
cells=[(r,c) for r,row in enumerate(base) for c,v in enumerate(row) if v!=-9999]
bvec=[base[r][c] for r,c in cells]
def areas(vec):
    a={}
    for v in vec: a[v]=a.get(v,0)+625
    return a
P=[]
for k,g in enumerate(plans):
    vec=[g[r][c] for r,c in cells]; a=areas(vec); s=dn=0; rows=[]
    for code,(mn,mx) in STD.items():
        x=a.get(code,0); st="within"; pc=0
        if x>mx: pc=(x-mx)/mx*100; s+=pc; st="surplus"
        elif x<mn: pc=(mn-x)/mn*100; dn+=pc; st="deficiency"
        rows.append([code,x,st,round(pc,2)])
    P.append(dict(v=vec,f=fit[k],s=round(s,2),d=round(dn,2),ch=sum(1 for x,y in zip(bvec,vec) if x!=y),std=rows,role=ROLE.get(k+1,"")))
import math
def utm2ll(E,N,zone=36):
    a=6378137.0; f=1/298.257223563; k0=0.9996; e2=f*(2-f); ep2=e2/(1-e2)
    x=E-500000.0; M=N/k0
    mu=M/(a*(1-e2/4-3*e2**2/64-5*e2**3/256)); e1=(1-math.sqrt(1-e2))/(1+math.sqrt(1-e2))
    p1=mu+(3*e1/2-27*e1**3/32)*math.sin(2*mu)+(21*e1**2/16-55*e1**4/32)*math.sin(4*mu)+(151*e1**3/96)*math.sin(6*mu)+(1097*e1**4/512)*math.sin(8*mu)
    C1=ep2*math.cos(p1)**2; T1=math.tan(p1)**2; N1=a/math.sqrt(1-e2*math.sin(p1)**2); R1=a*(1-e2)/(1-e2*math.sin(p1)**2)**1.5; Dd=x/(N1*k0)
    lat=p1-(N1*math.tan(p1)/R1)*(Dd**2/2-(5+3*T1+10*C1-4*C1**2-9*ep2)*Dd**4/24+(61+90*T1+298*C1+45*T1**2-252*ep2-3*C1**2)*Dd**6/720)
    lon=(Dd-(1+2*T1+C1)*Dd**3/6+(5-2*C1+28*T1-3*C1**2+8*ep2+24*T1**2)*Dd**5/120)/math.cos(p1)
    return [round(math.degrees(lat),7), round((zone*6-183)+math.degrees(lon),7)]
XLL,YLL,CS,NR,NC=209321.8887,3458957.748,25.0,53,66
TH=math.radians(30)   # the map is turned 30 degrees clockwise so the study area lies horizontally
cx0,cy0=XLL+NC*CS/2,YLL+NR*CS/2
sx=[];sy=[]
for r,c in cells:
    for dc,dr in ((0,0),(1,0),(0,1),(1,1)):
        dx=XLL+(c+dc)*CS-cx0; dy=YLL+(NR-(r+dr))*CS-cy0
        sx.append(dx*math.cos(TH)+dy*math.sin(TH)); sy.append(-dx*math.sin(TH)+dy*math.cos(TH))
csx,csy=(min(sx)+max(sx))/2,(min(sy)+max(sy))/2
ctr=utm2ll(cx0+csx*math.cos(TH)-csy*math.sin(TH), cy0+csx*math.sin(TH)+csy*math.cos(TH))
GEO=dict(nw=utm2ll(XLL,YLL+NR*CS),ne=utm2ll(XLL+NC*CS,YLL+NR*CS),sw=utm2ll(XLL,YLL),se=utm2ll(XLL+NC*CS,YLL),nr=NR,nc=NC,ctr=ctr,w=round(max(sx)-min(sx)),h=round(max(sy)-min(sy)),rot=30)
print("rotated extent m:",GEO["w"],GEO["h"],"centre",ctr)
used=sorted(set(bvec)|{v for p in P for v in p["v"]})
DATA=dict(geo=GEO,cells=cells,base=bvec,plans=P,names={k:NAMES[k] for k in used},col={k:COL[k] for k in used},std={k:list(v) for k,v in STD.items()},
          groups=[[n,[c for c in cs if c in used]] for n,cs in GROUPS])
chips=''.join(f'<button class="chip{" key" if (i+1) in ROLE else ""}" data-i="{i}" aria-pressed="false">PS{i+1}</button>' for i in range(15))

def col(title, how, items):
    return f'<div class="fw-col"><p class="fw-obj">{title}</p><p class="fw-how">{how}</p><ul>'+''.join(f'<li><span class="fw-sub">{a}</span><span class="fw-m">{b}</span></li>' for a,b in items)+'</ul></div>'
FW=''.join([
 col("Accessibility","Sub-objectives combined by mean weighting",[("Job accessibility","Advanced potential accessibility measure"),("Accessibility to healthcare and educational services","Advanced potential accessibility measure"),
     ("Accessibility to commercial and religious services","Contour accessibility measure"),("Accessibility to open spaces","Contour accessibility measure, walking isochrone"),("Accessibility to transit","Distance to closest facility")]),
 col("Urban Compactness","Sub-objectives combined by mean weighting",[("Population density","Residential floor area ratio"),("Density distribution","Gini coefficient"),("Population clustering","Global Moran's index"),
     ("Land-use diversity","Entropy index"),("Vertical mix","Number of uses per land unit"),("Jobs distribution","Gini coefficient"),("Jobs clustering and job-housing balance","Moran's index, global and local bivariate")]),
 col("Land-use Suitability","Suitability analysis",[("Land unit area","Area ranges from planning regulations"),("Distance to infrastructure","Highways, railways and high-voltage lines"),("Distance to pollution","Distance to pollution sources"),
     ("Overall","Suitability score based on planning regulations")])])

B='[← Research Experience](../index.qmd#research){.back}'
page=f'''---
title: "MSc Thesis: Adopting Land-use Optimisation Models to achieve Spatial Sustainability"
---

{B}

# MSc Thesis: Adopting Land-use Optimisation Models to achieve Spatial Sustainability

::: meta
Alexandria University, Faculty of Engineering · 2021 – 2024 · Supervisors: Prof. Hany M. Ayad, Dr. Ingy ElCherif
:::

[Role, Methods And Tools:]{{.lbl}} sole researcher, responsible for the conceptual framework, model formulation and experiment design; composite indicator of spatial sustainability (accessibility, urban compactness, land-use suitability); planning standards and bylaws expressed as optimisation constraints; multi-objective evolutionary optimisation (NSGA-II, CoMOLA) on real city maps, with sensitivity analysis; ArcGIS Pro; implementation with a software engineer.

## Contribution

- **A comprehensive measure of spatial sustainability.** The New Urban Agenda names spatial sustainability as a fourth pillar of sustainability. The thesis defines a single measure for it that combines accessibility, urban compactness and land-use suitability, and that is computed from the existing data of a city.
- **Planning rules as model constraints.** Official planning standards, bylaws and national policy are translated into quantitative metrics and into constraints on the optimisation: which land uses may change into which, and the smallest and largest area each class may take.
- **Real maps.** The model works on the parcels of two neighbourhoods in Alexandria, one brownfield and one greenfield, and the chain from GIS layers to optimised plans runs as one automated workflow.

## The Measure Of Spatial Sustainability

Three objectives, each built from sub-objectives with their own measurement.

```{{=html}}
<div class="fw">{FW}</div>
```

## Optimised Plans, Brownfield Case Study

The optimisation with area constraints returned 15 Pareto-optimal plans. Select a plan to see its land-use map beside the existing one, its three objective values, and how far it departs from the area standards.

```{{=html}}
<div class="ex" id="ex">
  <div class="ex-top">
    <div class="ex-chart">
      <svg id="ex-sc" viewBox="0 0 460 300" role="img" aria-label="The 15 plans by accessibility and suitability; circle size shows compactness"></svg>
      <p class="ex-key"><span class="k1"></span>shortlisted in the thesis <span class="k2"></span>other plans · circle size: compactness</p>
      <div class="chips" role="group" aria-label="Plans">{chips}</div>
    </div>
    <div class="ex-info" aria-live="polite">
      <p class="ex-name" id="ex-name"></p>
      <dl class="ex-vals" id="ex-vals"></dl>
      <p class="ex-chg" id="ex-chg"></p>
    </div>
  </div>
  <div class="ex-maps">
    <figure><figcaption>Existing land use (model input)</figcaption><div class="mapbox" role="img" aria-label="Existing land-use map"><div class="maprot" id="ex-m0"></div><span class="north" aria-hidden="true"></span></div></figure>
    <figure><figcaption id="ex-cap">Plan</figcaption><div class="mapbox" role="img" aria-label="Land-use map of the selected plan; changed cells have a dark outline"><div class="maprot" id="ex-m1"></div><span class="north" aria-hidden="true"></span></div></figure>
  </div>
  <p class="ex-hint" id="ex-tip">Point at a cell to read its land use. Cells whose use changes have a dark outline in the plan.</p>
  <p class="ex-attr">North is turned 30° to the right. Base map © OpenStreetMap contributors © CARTO.</p>
  <details class="ex-more"><summary>Land-use legend</summary><div class="ex-legend" id="ex-legend"></div></details>
  <details class="ex-more"><summary>Area standards for the selected plan</summary>
    <table class="b-table ex-std"><thead><tr><th scope="col">Land use</th><th scope="col">Standard, m²</th><th scope="col">Plan, m²</th><th scope="col">Status</th></tr></thead><tbody id="ex-std"></tbody></table></details>
  <p class="ex-note">Grid of 25 m cells; 1,278 cells in 404 patches. No plan meets every area standard, so each is reported with its surplus and deficiency, the summed percentages by which land uses exceed their maximum or fall short of their minimum area. Totals follow the thesis, which assesses 15 land uses. Shortlisted plans carry the names the thesis gives them.</p>
</div>
<link rel="stylesheet" href="../assets/leaflet/leaflet.css">
<script src="../assets/leaflet/leaflet.js"></script>
<script>
(function () {{
  var D = {json.dumps(DATA,separators=(",",":"))};
  var NS = "http://www.w3.org/2000/svg", sel = 2;
  function el(n, a, p) {{ var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }}
  function fmt(x) {{ return Math.round(x).toLocaleString("en-GB"); }}
  // maps: two fixed Leaflet views, turned 30 degrees, with one polygon per 25 m cell
  var G = D.geo, tip = document.getElementById("ex-tip"), defTip = tip.textContent, maps = [], lay = [[], []];
  function ll(r, c) {{ var u = c / G.nc, v = r / G.nr;
    return [(1 - v) * ((1 - u) * G.nw[0] + u * G.ne[0]) + v * ((1 - u) * G.sw[0] + u * G.se[0]), (1 - v) * ((1 - u) * G.nw[1] + u * G.ne[1]) + v * ((1 - u) * G.sw[1] + u * G.se[1])]; }}
  function over(i) {{ var b = D.base[i], n = D.plans[sel].v[i];
    tip.textContent = b === n ? "Unchanged: " + D.names[b] : "Existing: " + D.names[b] + "  →  Plan: " + D.names[n]; }}
  ["ex-m0", "ex-m1"].forEach(function (id, m) {{
    var map = L.map(id, {{ zoomControl: false, attributionControl: false, dragging: false, scrollWheelZoom: false, doubleClickZoom: false, boxZoom: false, keyboard: false, touchZoom: false, zoomSnap: 0, renderer: L.svg({{ padding: 1 }}) }});
    L.tileLayer("https://{{s}}.basemaps.cartocdn.com/light_nolabels/{{z}}/{{x}}/{{y}}{{r}}.png", {{ subdomains: "abcd", maxZoom: 20 }}).addTo(map);
    D.cells.forEach(function (rc, i) {{
      var p = L.polygon([ll(rc[0], rc[1]), ll(rc[0], rc[1] + 1), ll(rc[0] + 1, rc[1] + 1), ll(rc[0] + 1, rc[1])], {{ color: "#aab2bb", weight: 0.6, fillColor: D.col[D.base[i]], fillOpacity: 0.93, className: "cell" }}).addTo(map);
      p.on("mouseover", function () {{ over(i); }}); lay[m].push(p);
    }});
    map.getContainer().addEventListener("mouseleave", function () {{ tip.textContent = defTip; }});
    maps.push(map);
  }});
  function fit() {{
    maps.forEach(function (map) {{
      var box = map.getContainer().parentNode, w = box.clientWidth, h = box.clientHeight, side = Math.ceil(Math.sqrt(w * w + h * h)) + 4, el0 = map.getContainer();
      el0.style.width = side + "px"; el0.style.height = side + "px"; el0.style.left = (w - side) / 2 + "px"; el0.style.top = (h - side) / 2 + "px";
      map.invalidateSize(false);
      var mpp = Math.max(G.w * 1.07 / w, G.h * 1.07 / h);
      map.setView(G.ctr, Math.log(156543.03392 * Math.cos(G.ctr[0] * Math.PI / 180) / mpp) / Math.LN2, {{ animate: false }});
    }});
  }}
  fit(); var rt = null; window.addEventListener("resize", function () {{ clearTimeout(rt); rt = setTimeout(fit, 150); }});
  // scatter
  var sc = document.getElementById("ex-sc"), X0 = 46, X1 = 448, Y0 = 258, Y1 = 14;
  var cs = D.plans.map(function (p) {{ return p.f[2]; }}), cmin = Math.min.apply(null, cs), cmax = Math.max.apply(null, cs);
  function sx(v) {{ return X0 + (X1 - X0) * v / 12; }} function sy(v) {{ return Y0 + (Y1 - Y0) * (v - 860) / 60; }}
  [0, 2, 4, 6, 8, 10, 12].forEach(function (v) {{ el("line", {{ x1: sx(v), x2: sx(v), y1: Y0, y2: Y1, "class": "grid" }}, sc); var t = el("text", {{ x: sx(v), y: Y0 + 15, "class": "tick", "text-anchor": "middle" }}, sc); t.textContent = v; }});
  [860, 880, 900, 920].forEach(function (v) {{ el("line", {{ x1: X0, x2: X1, y1: sy(v), y2: sy(v), "class": "grid" }}, sc); var t = el("text", {{ x: X0 - 7, y: sy(v) + 4, "class": "tick", "text-anchor": "end" }}, sc); t.textContent = v; }});
  var tx = el("text", {{ x: (X0 + X1) / 2, y: 295, "class": "axis", "text-anchor": "middle" }}, sc); tx.textContent = "Urban accessibility (objective value)";
  var ty = el("text", {{ x: 12, y: (Y0 + Y1) / 2, "class": "axis", "text-anchor": "middle", transform: "rotate(-90 12 " + (Y0 + Y1) / 2 + ")" }}, sc); ty.textContent = "Suitability";
  var pts = D.plans.map(function (p, i) {{
    var g = el("g", {{ "class": "pt" + (p.role ? " key" : ""), tabindex: -1 }}, sc);
    el("circle", {{ cx: sx(p.f[0]), cy: sy(p.f[1]), r: 4 + 6 * (p.f[2] - cmin) / (cmax - cmin) }}, g);
    var t = el("text", {{ x: sx(p.f[0]) + 11, y: sy(p.f[1]) - 8, "class": "lab" }}, g); t.textContent = "PS" + (i + 1);
    g.addEventListener("click", function () {{ show(i); }}); g.addEventListener("mouseenter", function () {{ show(i); }});
    return g;
  }});
  var chips = Array.prototype.slice.call(document.querySelectorAll("#ex .chip"));
  chips.forEach(function (c, i) {{ c.addEventListener("click", function () {{ show(i); }}); }});
  // legend
  var lg = document.getElementById("ex-legend");
  D.groups.forEach(function (g) {{ if (!g[1].length) return;
    var h = '<div class="lg"><p>' + g[0] + '</p>' + g[1].map(function (c) {{ return '<span><i style="background:' + D.col[c] + '"></i>' + D.names[c] + '</span>'; }}).join("") + '</div>';
    lg.insertAdjacentHTML("beforeend", h); }});
  function bar(v, lo, hi) {{ return '<span class="bar"><span style="width:' + Math.max(4, 100 * (v - lo) / (hi - lo)) + '%"></span></span>'; }}
  var R = [0, 1, 2].map(function (k) {{ var a = D.plans.map(function (p) {{ return p.f[k]; }}); return [Math.min.apply(null, a), Math.max.apply(null, a)]; }});
  function show(i) {{
    sel = i; var p = D.plans[i];
    lay[1].forEach(function (q, k) {{ var ch = p.v[k] !== D.base[k];
      q.setStyle({{ fillColor: D.col[p.v[k]], color: ch ? "#1c2430" : "#aab2bb", weight: ch ? 1.3 : 0.6 }}); if (ch) q.bringToFront(); }});
    pts.forEach(function (g, k) {{ g.classList.toggle("on", k === i); }}); sc.appendChild(pts[i]);
    chips.forEach(function (c, k) {{ c.classList.toggle("on", k === i); c.setAttribute("aria-pressed", k === i ? "true" : "false"); }});
    document.getElementById("ex-name").innerHTML = "Pareto Solution " + (i + 1) + (p.role ? ' <span>' + p.role + '</span>' : "");
    document.getElementById("ex-cap").textContent = "Pareto Solution " + (i + 1);
    document.getElementById("ex-vals").innerHTML =
      "<div><dt>Urban accessibility</dt><dd>" + p.f[0].toFixed(2) + bar(p.f[0], 0, R[0][1]) + "</dd></div>" +
      "<div><dt>Suitability</dt><dd>" + p.f[1].toFixed(0) + bar(p.f[1], 860, R[1][1]) + "</dd></div>" +
      "<div><dt>Urban compactness</dt><dd>" + p.f[2].toFixed(3) + bar(p.f[2], 0.565, R[2][1]) + "</dd></div>" +
      "<div><dt>Surplus violation</dt><dd>" + p.s.toFixed(1) + "%</dd></div>" +
      "<div><dt>Deficiency</dt><dd>" + p.d.toFixed(1) + "%</dd></div>";
    document.getElementById("ex-chg").textContent = p.ch + " of 1,278 cells change use.";
    document.getElementById("ex-std").innerHTML = p.std.map(function (r) {{
      var s = D.std[r[0]]; return '<tr class="' + r[2] + '"><th scope="row">' + D.names[r[0]] + "</th><td>" + fmt(s[0]) + " – " + fmt(s[1]) + "</td><td>" + fmt(r[1]) + "</td><td>" +
        (r[2] === "within" ? "within" : r[2] + " " + r[3].toFixed(1) + "%") + "</td></tr>"; }}).join("");
  }}
  show(2);
}})();
</script>
```

## Outputs

- Abdelghany, S. M., Ayad, H. M., & Elcherif, I. A. (2022). Sustainable Multi-objective Optimisation in Land-use Planning based on Non-dominated Sorting Genetic Algorithm NSGA-II: A Case Study in Alexandria, Egypt. *REAL CORP 2022*, Vienna.
- Oral presentation of the MSc research, IDS3GEO, 7th International Doctoral Seminar on Geodesy, Geoinformatics and Geospace, Zagreb, June 2024.
- Applied in practice in [CO-CITIES](cocities.qmd), a UNDP project with the General Organization for Physical Planning.

## Code And Credits

The objective functions and constraints were implemented in Python with a software engineer. Planning standards and base data: General Organization for Physical Planning (GOPP), Egypt. The code is not publicly released. All rights reserved; it can be shown on request.
'''
open("research/thesis.qmd","w").write(page)
print("thesis page written; data", len(json.dumps(DATA))//1000, "kB; check totals PS3:", P[2]["s"], P[2]["d"], "PS12:", P[11]["s"], P[11]["d"], "PS8:", P[7]["s"], P[7]["d"])
