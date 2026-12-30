# Builds index.qmd: hero, the research profile drawn as paths that join, and the research list.
import json
S=[130,320,510,700,890]
LANE=[150,139,161,128,172]
LINES=["M62,150 H975",
       "M240,74 C240,118 268,139 300,139 H975",
       "M430,222 C430,186 458,161 490,161 H975",
       "M620,70 C620,108 648,128 680,128 H975",
       "M810,228 C810,196 838,172 870,172 H975"]
ICONS=[  # small line drawings at the start of each path
 '<path d="M18,172 L18,128 L60,172 Z"/><path d="M28,163 L28,150 L41,163 Z"/><path d="M24,120 l22,-14 l6,9 l-22,14 z M24,120 l-5,11 l11,-2"/>',
 '<path d="M240,22 c-11,0 -18,8 -18,18 c0,12 18,30 18,30 c0,0 18,-18 18,-30 c0,-10 -7,-18 -18,-18 z"/><circle cx="240" cy="40" r="6"/><path d="M268,30 h34 v12 h-34 z M276,30 v5 M284,30 v7 M292,30 v5"/>',
 '<rect x="404" y="224" width="52" height="42" rx="6"/><path d="M412,236 h36 M412,245 h36 M412,254 h36"/><circle cx="422" cy="236" r="3.4" class="fillw"/><circle cx="440" cy="245" r="3.4" class="fillw"/><circle cx="430" cy="254" r="3.4" class="fillw"/>',
 '<path d="M590,66 C606,66 608,20 620,20 C632,20 634,66 650,66"/><path d="M586,66 H654"/><circle cx="604" cy="52" r="2"/><circle cx="614" cy="38" r="2"/><circle cx="627" cy="34" r="2"/><circle cx="636" cy="54" r="2"/><circle cx="620" cy="46" r="2"/>',
 '<circle cx="796" cy="238" r="5"/><path d="M796,243 v15 m0,-9 l-7,6 m7,-6 l7,4 m-7,5 l-6,12 m6,-12 l7,11"/><circle cx="824" cy="244" r="4"/><path d="M824,248 v12 m0,-7 l-6,5 m6,-5 l6,3 m-6,4 l-5,10 m5,-10 l6,9"/><path d="M838,262 h14 m-5,-5 l5,5 l-5,5"/>']
VERB=["Plan","Measure","Optimise","Infer","Simulate"]
FIELD=["Urban planning practice","Urban analytics and GIS","Parametrisation and decision support","Data-driven statistical modelling","Simulation"]
LABY=[196,196,96,206,96]   # label baselines: below, below, above, below, above
TEXT=["The basis: urban planning theories and concepts, practised as an urban planner in consultancy offices and in planning work for Alexandria Governorate.",
      "The base that extends to everything after it: spatial analysis, geodatabases and field surveying, used in research, training and practice.",
      "Planning rules turned into parameters: evidence-based models that support decisions. The MSc thesis, and the entry into transport planning.",
      "Data-driven approaches and statistical modelling, applied to urban planning challenges.",
      "Builds on all four: current doctoral research on simulating how people travel."]
CHIPS=[["Urban planner in consultancy offices","Plans for Alexandria Governorate"],
       ["Workshops","Vocational GIS training","CUBID","Field surveying","UC-URBAN LAB"],
       ["MSc thesis","Transport planning"],
       ["Bayesian spatial modelling of urban systems"],
       ["Doctoral research"]]
svg=['<defs><filter id="hand" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.6"/></filter></defs>']
svg.append('<g class="art" filter="url(#hand)">')
for k,p in enumerate(LINES): svg.append(f'<path class="ln ln{k}" pathLength="1" style="--k:{k}" d="{p}"/><path class="tip ln{k}" style="--k:{k}" d="M968,{LANE[k]-4} l7,4 l-7,4"/>')
for k,i in enumerate(ICONS): svg.append(f'<g class="ic ic{k}" style="--k:{k}">{i}</g>')
for k,x in enumerate(S):
    ys=[LANE[j] for j in range(k+1)]; y0,y1=min(ys)-9,max(ys)+9
    svg.append(f'<rect class="stn stn{k}" style="--k:{k}" x="{x-9}" y="{y0}" width="18" height="{y1-y0}" rx="9"/>')
svg.append('</g>')
for k,x in enumerate(S):
    svg.append(f'<g class="lab lab{k}" style="--k:{k}"><text class="verb" x="{x}" y="{LABY[k]}" text-anchor="middle">{VERB[k]}</text><text class="field" x="{x}" y="{LABY[k]+17}" text-anchor="middle">{FIELD[k]}</text></g>')
HIT=[(0,95,225),(225,95,190),(415,10,190),(605,10,190),(795,10,205)]
for k,(x,y,w) in enumerate(HIT):
    svg.append(f'<rect class="hit" data-k="{k}" x="{x}" y="10" width="{w}" height="280" tabindex="0" role="button" aria-label="{VERB[k]}: {FIELD[k]}"/>')
FIG='<svg class="path-fig" id="pf" data-on="4" viewBox="0 0 1000 300" role="group" aria-label="Five paths that join in turn: urban planning practice, urban analytics and GIS, parametrisation and decision support, statistical modelling, and simulation">'+''.join(svg)+'</svg>'

def item(href, title, date, desc):
    return f'<article class="item"><div class="head"><p class="title"><a href="{href}">{title}</a></p><span class="date">{date}</span></div><p class="desc">{desc}</p></article>'
ITEMS=''.join([
 item("research/thesis.html","MSc Thesis: Adopting Land-use Optimisation Models to achieve Spatial Sustainability","2021 – 2024","A decision-support model that writes planning standards as constraints and searches real city maps for better land-use plans. Alexandria University. <a href=\"research/thesis.html#optimised-plans-brownfield-case-study\">Explore the plans</a>"),
 item("research/cocities.html","CO-CITIES: Interurban Synergies Between Existing And New Egyptian Cities","Aug 2025 – Jul 2026","Part of the thesis method rebuilt as a land-use efficiency toolbox in ArcGIS Pro and applied to three cities. UNDP and the General Organization for Physical Planning."),
 item("research/bayesian.html","Bayesian Spatial Modelling Of Urban Systems","Aug – Dec 2026",'Three self-designed studies: nocturnal urban heat in Zurich, land use and street violence in Chicago, job accessibility and commuting in Chicago. KAUST. <a href="research/bayesian.html#dashboard">Interactive dashboard</a> · <a href="https://github.com/sarahabdelghany/bayesian-spatial-models">Code</a>'),
 item("research/heritage.html","Adopting GIS to Enhance Alexandrian Urban Cultural Heritage: The Case of Alexandria, Egypt","2025",'Walking catchments and shortest walking-time routes between heritage sites and transit stops, with a walkability index from field audits. Alexandria University, UC-URBAN LAB. <a href="https://doi.org/10.25034/ijcua.2025.v9n1-12">Article</a>'),
 item("research/bus.html","Urban Planning Researcher (Part-Time), Cortex Innovations","Feb 2023 – present","Bus network optimisation for the KAUST campus: network efficiency metrics, stop siting and vehicle routing with GIS solvers."),
])
D=json.dumps([{"t":VERB[k]+" · "+FIELD[k],"x":TEXT[k],"c":CHIPS[k]} for k in range(5)])
home=f'''---
title: "Sarah Mika'il Abdelghany"
pagetitle: "Sarah Mika'il Abdelghany"
---

```{{=html}}
<section class="hero">
  <img src="assets/portrait.jpg" alt="Sarah Mika'il Abdelghany" width="640" height="800">
  <div>
    <h1>Sarah Mika'il Abdelghany</h1>
    <p class="post">PhD Student, Environmental Science And Engineering, King Abdullah University of Science and Technology (KAUST)</p>
    <p class="post">Assistant Lecturer, Alexandria University, Faculty of Engineering</p>
    <p class="lead">Urban planner and geospatial researcher in land-use and transport planning, developing decision-support models that bring computational methods into standard planning practice.</p>
    <ul class="links">
      <li><a href="mailto:sarah.abdelghany@kaust.edu.sa">Email</a></li>
      <li><a href="https://scholar.google.com/citations?hl=en&user=HlzPQDEAAAAJ">Google Scholar</a></li>
      <li><a href="https://orcid.org/0000-0003-1304-6860">ORCID</a></li>
      <li><a href="https://www.linkedin.com/in/sarah-mika-il-abdelghany-82b780157/">LinkedIn</a></li>
      <li><a href="https://github.com/sarahabdelghany">GitHub</a></li>
    </ul>
  </div>
</section>

<section class="journey" aria-labelledby="research-profile">
  <h2 id="research-profile">Research Profile</h2>
  <div class="pf-wrap">{FIG}</div>
  <div class="pf-card" id="pf-card" aria-live="polite">
    <p class="pf-t" id="pf-t"></p>
    <p class="pf-x" id="pf-x"></p>
    <p class="pf-c" id="pf-c"></p>
  </div>
</section>

<section aria-labelledby="research">
  <h2 id="research">Research Experience</h2>
  <div class="work-list">{ITEMS}</div>
</section>

<script>
(function () {{
  var D = {D};
  var fig = document.getElementById("pf"), hits = Array.prototype.slice.call(fig.querySelectorAll(".hit"));
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches, timer = null;
  function show(k) {{
    fig.setAttribute("data-on", k);
    document.getElementById("pf-t").textContent = D[k].t;
    document.getElementById("pf-x").textContent = D[k].x;
    document.getElementById("pf-c").innerHTML = D[k].c.map(function (c) {{ return "<span>" + c + "</span>"; }}).join("");
  }}
  function stop() {{ if (timer) {{ clearInterval(timer); timer = null; }} }}
  hits.forEach(function (h) {{
    var k = +h.dataset.k;
    h.addEventListener("mouseenter", function () {{ stop(); show(k); }});
    h.addEventListener("focus", function () {{ stop(); show(k); }});
    h.addEventListener("click", function () {{ stop(); show(k); }});
  }});
  if (still) {{ fig.classList.add("drawn"); show(4); return; }}
  var i = 0; show(0);
  timer = setInterval(function () {{ i += 1; show(i); if (i >= 4) stop(); }}, 1500);
}})();
</script>
```
'''
open("index.qmd","w").write(home); print("index.qmd written")
