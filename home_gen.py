# Builds index.qmd: hero, the research profile drawn as paths that join, and the research list.
import json
# Version 2: a playful little street network that grows district by district
PL=[(120,385),(300,265),(500,375),(690,245),(880,345)]        # the five roundabouts
VERB=["Plan","Measure","Optimise","Infer","Simulate"]
FIELD=["Urban planning practice","Urban analytics and GIS","Parametrisation and decision support","Data-driven statistical modelling","Simulation"]
TEXT=["The basis: urban planning theories and concepts, practised as an urban planner in consultancy offices and in planning work for Alexandria Governorate.",
      "The base that extends to everything after it: spatial analysis, geodatabases and field surveying, used in research, training and practice.",
      "Planning rules turned into parameters: evidence-based models that support decisions. The MSc thesis, and the entry into transport planning.",
      "Data-driven approaches and statistical modelling, applied to urban planning challenges.",
      "Builds on all four: current doctoral research on simulating how people travel."]
SAT=[["Consultancy offices","Alexandria Governorate plans"],["Workshops","Vocational GIS training","CUBID","Field surveying","UC-URBAN LAB"],["MSc thesis","Transport planning"],["Bayesian spatial modelling"],["Doctoral research"]]
ROADS=[  # (from, to, path)
 (-1,0,"M30,427 C70,415 95,400 120,385"),(0,1,"M120,385 C160,355 215,280 300,265"),(1,2,"M300,265 C385,250 420,355 500,375"),
 (2,3,"M500,375 C580,395 610,260 690,245"),(3,4,"M690,245 C770,230 810,325 880,345 C920,355 955,351 985,345"),
 (0,2,"M120,385 C200,485 420,485 500,375"),(1,3,"M300,265 C380,145 610,135 690,245"),(2,4,"M500,375 C590,485 800,475 880,345")]
LANES=[(0,"M120,385 C98,376 82,372 58,374"),(1,"M300,265 C262,252 232,222 196,168"),(2,"M500,375 C520,352 540,338 562,326"),(3,"M690,245 L752,212"),(4,"M880,345 L930,392")]
HOUSES=[[(84,362),(50,366)],[(262,226),(236,246),(226,196),(200,214),(186,160)],[(552,314),(578,318)],[(768,204)],[(946,402)]]
TREES=[(60,300),(205,330),(410,250),(620,330),(610,490),(782,300),(945,250),(385,492),(822,478),(44,488),(705,402),(258,448),(432,150),(560,160),(845,180)]
LM=[  # landmark caricatures, drawn upward from their base point
 '<rect x="-30" y="-40" width="60" height="40" class="w"/><path d="M-35,-40 L0,-60 L35,-40 Z" class="g2"/><rect x="-6" y="-17" width="12" height="17" class="g3"/><rect x="-24" y="-31" width="10" height="10" class="g1"/><rect x="14" y="-31" width="10" height="10" class="g1"/><path d="M32,0 L32,-54 L68,0 Z" class="y"/><path d="M38,-7 L38,-30 L53,-7 Z" class="w"/>',
 '<rect x="-16" y="-7" width="32" height="7" class="g2"/><rect x="-9" y="-72" width="18" height="65" class="w"/><path d="M-9,-17 h7 M-9,-27 h4 M-9,-37 h7 M-9,-47 h4 M-9,-57 h7 M-9,-67 h4" class="n"/><path d="M0,-70 c-15,-17 -13,-38 0,-38 c13,0 15,21 0,38 z" class="y"/><circle cx="0" cy="-94" r="4.5" class="w"/>',
 '<rect x="-34" y="-44" width="68" height="44" rx="4" class="w"/><rect x="-39" y="-53" width="78" height="9" rx="2" class="g2"/><path d="M-24,-34 H24 M-24,-23 H24 M-24,-12 H24" class="n"/><circle cx="-10" cy="-34" r="4.5" class="y"/><circle cx="12" cy="-23" r="4.5" class="y"/><circle cx="-2" cy="-12" r="4.5" class="y"/><path d="M22,-53 V-70" class="n"/><circle cx="22" cy="-73" r="3.5" class="g3"/>',
 '<path d="M-48,0 C-23,0 -19,-64 0,-64 C19,-64 23,0 48,0 Z" class="g1"/><circle cx="-14" cy="-17" r="2.8" class="g3"/><circle cx="-5" cy="-34" r="2.8" class="g3"/><circle cx="7" cy="-22" r="2.8" class="g3"/><circle cx="15" cy="-9" r="2.8" class="g3"/><circle cx="1" cy="-48" r="2.8" class="g3"/><path d="M0,-64 V-88" class="n"/><path d="M0,-88 L18,-81 L0,-74 Z" class="y"/>',
 '<path d="M-27,0 V-34 M27,0 V-34" class="n"/><path d="M-40,-34 Q0,-66 40,-34 Z" class="g2"/><rect x="-33" y="-5" width="66" height="5" class="w"/><circle cx="0" cy="-42" r="7.5" class="w"/><path d="M0,-42 V-47 M0,-42 H4" class="n"/><circle cx="-13" cy="-21" r="4" class="y"/><path d="M-13,-17 V-6" class="n"/><circle cx="4" cy="-23" r="4" class="y"/><path d="M4,-19 V-6" class="n"/><circle cx="17" cy="-20" r="4" class="y"/><path d="M17,-16 V-6" class="n"/>']
svg=['<g class="trees">'+''.join(f'<g class="tree" style="--k:{i%5}"><path d="M{x},{y} v-9" class="n"/><circle cx="{x}" cy="{y-15}" r="{8+(i%3)}" /></g>' for i,(x,y) in enumerate(TREES))+'</g>']
for layer in ("c","s","d"):
    svg.append(f'<g class="rd rd-{layer}">'+''.join(f'<path class="{"f%d "%a if a>=0 else ""}t{b}" pathLength="1" style="--k:{b}" d="{d}"/>' for a,b,d in ROADS)+'</g>')
svg.append('<g class="lanes">'+''.join(f'<path style="--k:{k}" d="{d}"/>' for k,d in LANES)+'</g>')
for k,(x,y) in enumerate(PL):
    hs=''.join(f'<path class="house" d="M{hx-7},{hy} v-9 l7,-7 l7,7 v9 z"/>' for hx,hy in HOUSES[k])
    svg.append(f'<g class="dist d{k}" style="--k:{k}"><g class="houses">{hs}</g><circle class="rb" cx="{x}" cy="{y}" r="23"/><circle class="isl" cx="{x}" cy="{y}" r="9"/>'
               f'<g class="lm" transform="translate({x},{y-31})"><g class="lmi">{LM[k]}</g></g>'
               f'<text class="verb" x="{x}" y="{y+47}" text-anchor="middle">{VERB[k]}</text><text class="field" x="{x}" y="{y+62}" text-anchor="middle">{FIELD[k]}</text></g>')
bus='<g class="veh"><rect x="-11" y="-6.5" width="22" height="13" rx="3.5" class="y"/><path d="M-6,-6.5 V6.5 M1,-6.5 V6.5" class="n"/></g>'
main="M30,427 C70,415 95,400 120,385 C160,355 215,280 300,265 C385,250 420,355 500,375 C580,395 610,260 690,245 C770,230 810,325 880,345 C920,355 955,351 985,345"
svg.append(f'<g class="traffic">{bus.replace("<g class=\"veh\">","<g class=\"veh\"><animateMotion path=\""+main+"\" dur=\"24s\" rotate=\"auto\" repeatCount=\"indefinite\"/>")}'
           f'<g class="veh small"><animateMotion path="M690,245 C610,135 380,145 300,265" dur="15s" rotate="auto" repeatCount="indefinite"/><rect x="-8" y="-5" width="16" height="10" rx="3" class="g2"/></g>'
           f'<g class="veh small"><animateMotion path="M120,385 C200,485 420,485 500,375 C590,485 800,475 880,345" dur="19s" rotate="auto" repeatCount="indefinite"/><rect x="-8" y="-5" width="16" height="10" rx="3" class="w"/></g>'
           +''.join(f'<circle class="walker" r="3"><animateMotion path="M880,345 m-16,0 a16,16 0 1,1 32,0 a16,16 0 1,1 -32,0" dur="{d}s" begin="-{b}s" repeatCount="indefinite"/></circle>' for d,b in ((6,0),(6,2),(6,4)))+'</g>')
for k,(x,y) in enumerate(PL):
    svg.append(f'<circle class="hit" data-k="{k}" cx="{x}" cy="{y-20}" r="78" tabindex="0" role="button" aria-label="{VERB[k]}: {FIELD[k]}"/>')
FIG='<svg class="town" id="pf" data-on="4" viewBox="0 0 1000 530" role="group" aria-label="A small street network that grows district by district: plan, measure, optimise, infer and simulate">'+''.join(svg)+'</svg>'
TIP=[(120,268),(322,176),(500,258),(690,120),(880,418)]
CLS=['',' side','','',' below']
NOTES=''.join(f'<div class="bub n{k}{CLS[k]}" style="left:{TIP[k][0]/10:.1f}%;top:{TIP[k][1]/5.3:.1f}%"><p class="bt">{VERB[k]} · {FIELD[k]}</p><p class="bx">{TEXT[k]}</p><p class="bc">'+''.join(f'<span>{c}</span>' for c in SAT[k])+'</p></div>' for k in range(5))

def item(href, title, date, desc):
    return f'<article class="item"><div class="head"><p class="title"><a href="{href}">{title}</a></p><span class="date">{date}</span></div><p class="desc">{desc}</p></article>'
ITEMS=''.join([
 item("research/thesis.html","MSc Thesis: Adopting Land-use Optimisation Models to achieve Spatial Sustainability","2021 – 2024","A decision-support model that writes planning standards as constraints and searches real city maps for better land-use plans. Alexandria University. <a href=\"research/thesis.html#optimised-plans-brownfield-case-study\">Explore the plans</a>"),
 item("research/cocities.html","CO-CITIES: Interurban Synergies Between Existing And New Egyptian Cities","Aug 2025 – Jul 2026","Part of the thesis method rebuilt as a land-use efficiency toolbox in ArcGIS Pro and applied to three cities. UNDP and the General Organization for Physical Planning."),
 item("research/bayesian.html","Bayesian Spatial Modelling Of Urban Systems","Aug – Dec 2026",'Three self-designed studies: nocturnal urban heat in Zurich, land use and street violence in Chicago, job accessibility and commuting in Chicago. KAUST. <a href="research/bayesian.html#dashboard">Interactive dashboard</a> · <a href="https://github.com/sarahabdelghany/bayesian-spatial-models">Code</a>'),
 item("research/heritage.html","Adopting GIS to Enhance Alexandrian Urban Cultural Heritage: The Case of Alexandria, Egypt","2025",'Walking catchments and shortest walking-time routes between heritage sites and transit stops, with a walkability index from field audits. Alexandria University, UC-URBAN LAB. <a href="https://doi.org/10.25034/ijcua.2025.v9n1-12">Article</a>'),
 item("research/bus.html","Urban Planning Researcher (Part-Time), Cortex Innovations","Feb 2023 – present","Bus network optimisation for the KAUST campus: network efficiency metrics, stop siting and vehicle routing with GIS solvers."),
])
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
  <div class="pf-wrap"><div class="pf-in"><div class="pf-stage">{FIG}{NOTES}</div></div></div>
</section>

<section aria-labelledby="research">
  <h2 id="research">Research Experience</h2>
  <div class="work-list">{ITEMS}</div>
</section>

<script>
(function () {{
  var fig = document.getElementById("pf"), box = fig.parentNode, hits = Array.prototype.slice.call(fig.querySelectorAll(".hit"));
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches, timer = null;
  function show(k) {{ fig.setAttribute("data-on", k); box.setAttribute("data-on", k); }}
  function stop() {{ if (timer) {{ clearInterval(timer); timer = null; fig.classList.add("drawn"); }} }}
  hits.forEach(function (h) {{
    var k = +h.dataset.k;
    h.addEventListener("mouseenter", function () {{ stop(); show(k); }});
    h.addEventListener("focus", function () {{ stop(); show(k); }});
    h.addEventListener("click", function () {{ stop(); show(k); }});
  }});
  if (still) {{ fig.classList.add("drawn"); show(4); return; }}
  var i = 0; show(0);
  timer = setInterval(function () {{ i += 1; show(i); if (i >= 4) {{ clearInterval(timer); timer = null; }} }}, 1700);
}})();
</script>
```
'''
open("index.qmd","w").write(home); print("index.qmd written")
