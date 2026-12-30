# Builds index.qmd: hero, the research profile drawn as paths that join, and the research list.
import json
X=[110,300,490,680,870]; Y=200; R=26
VERB=["Plan","Measure","Optimise","Infer","Simulate"]
FIELD=[["Urban planning","practice"],["Urban analytics","and GIS"],["Parametrisation and","decision support"],["Data-driven","statistical modelling"],["Simulation",""]]
TEXT=["The basis: urban planning theories and concepts, practised as an urban planner in consultancy offices and in planning work for Alexandria Governorate.",
      "The base that extends to everything after it: spatial analysis, geodatabases and field surveying, used in research, training and practice.",
      "Planning rules turned into parameters: evidence-based models that support decisions. The MSc thesis, and the entry into transport planning.",
      "Data-driven approaches and statistical modelling, applied to urban planning challenges.",
      "Builds on all four: current doctoral research on simulating how people travel."]
SAT=[["Consultancy offices","Alexandria Governorate plans"],
     ["Workshops","Vocational GIS training","CUBID","Field surveying","UC-URBAN LAB"],
     ["MSc thesis","Transport planning"],
     ["Bayesian spatial modelling"],
     ["Doctoral research"]]
ICON=[  # clean line icons, drawn around (0,0)
 '<rect x="-11" y="-11" width="22" height="22"/><path d="M-3,-11 V11 M-3,1 H11 M-11,-3 H-3"/>',
 '<circle r="8"/><circle r="1.6" class="dot"/><path d="M0,-13 V-8 M0,8 V13 M-13,0 H-8 M8,0 H13"/>',
 '<path d="M-12,-7 H12 M-12,0 H12 M-12,7 H12"/><circle cx="-5" cy="-7" r="2.6" class="knob"/><circle cx="5" cy="0" r="2.6" class="knob"/><circle cx="-1" cy="7" r="2.6" class="knob"/>',
 '<path d="M-13,9 H13"/><path d="M-13,7 C-6,7 -5,-10 0,-10 C5,-10 6,7 13,7"/>',
 '<circle cx="-9" cy="6" r="2.6" class="knob"/><circle cx="0" cy="-6" r="2.6" class="knob"/><circle cx="9" cy="4" r="2.6" class="knob"/><path d="M-7,4 L-2,-4 M2,-4 L7,2"/>']
svg=[]
# links: each stage is joined to every earlier one; neighbours by the base line, the rest by arcs
for j in range(5):
    for i in range(j):
        if j-i==1: d=f"M{X[i]+R},{Y} H{X[j]-R}"
        else:
            rx=(X[j]-X[i])/2; ry=rx*0.45
            d=f"M{X[i]},{Y-R} A{rx:.0f},{ry:.0f} 0 0 1 {X[j]},{Y-R}"
        svg.append(f'<path class="lk f{i} t{j}" pathLength="1" style="--k:{j}" d="{d}"/>')
for k in range(5):
    n=len(SAT[k]); y0=Y+92
    svg.append(f'<g class="br b{k}" style="--k:{k}"><path class="stem" d="M{X[k]},{Y+R} V{Y+40} M{X[k]},{y0-14} V{y0+(n-1)*22}"/>'+''.join(f'<circle class="sat" cx="{X[k]}" cy="{y0+m*22}" r="4"/><text class="satl" x="{X[k]+11}" y="{y0+m*22+4}">{t}</text>' for m,t in enumerate(SAT[k]))+'</g>')
    svg.append(f'<g class="hub h{k}" style="--k:{k}"><circle cx="{X[k]}" cy="{Y}" r="{R}"/><g class="ico" transform="translate({X[k]},{Y})">{ICON[k]}</g>'
               f'<text class="verb" x="{X[k]}" y="{Y+50}" text-anchor="middle">{VERB[k]}</text>'
               f'<text class="field" x="{X[k]}" y="{Y+66}" text-anchor="middle">{FIELD[k][0]}</text><text class="field" x="{X[k]}" y="{Y+80}" text-anchor="middle">{FIELD[k][1]}</text></g>')
    svg.append(f'<rect class="hit" data-k="{k}" x="{X[k]-90}" y="{Y-40}" width="180" height="{130+len(SAT[k])*22+20}" tabindex="0" role="button" aria-label="{VERB[k]}: {" ".join(FIELD[k]).strip()}"/>')
svg.append(f'<g class="key"><path class="kg" d="M30,392 h22"/><text x="58" y="396">feeds into</text><path class="kd" d="M132,392 h22"/><text x="160" y="396">builds on</text></g>')
FIG='<svg class="net-fig" id="pf" data-on="4" viewBox="0 0 1000 410" role="group" aria-label="A network of five stages; each new stage is linked to all the earlier ones">'+''.join(svg)+'</svg>'
NOTES=''.join(f'<div class="note n{k}" id="pf-n{k}" style="left:{X[k]/10:.1f}%"><p><b>{VERB[k]}</b> {TEXT[k]}</p></div>' for k in range(5))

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
  <div class="pf-wrap"><div class="pf-in">{FIG}{NOTES}</div></div>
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
