# Builds the Research Profile figure (one drawing that grows through five stages) and writes index.qmd
import random, math, numpy as np
import contourpy
random.seed(7)
W, H = 640, 380
xs = [40,108,170,236,296,362,424,488,548,604]; ys = [30,150,200,252,300,348]
COAST = "M0,74 C110,40 230,96 350,84 S540,120 640,96"
A, Bp = (70,372), (612,116)                       # avenue with the tram line
def along(t): return (A[0]+(Bp[0]-A[0])*t, A[1]+(Bp[1]-A[1])*t)
stops = [along(t) for t in (0.2,0.43,0.66,0.88)] + [(170,200),(424,150),(488,300)]
drop = {(4,0),(4,8),(0,0)}
PLAN = [("#eceef1",.55),("#dde2e7",.2),("#c5ccd4",.12),("#cfe5d8",.13)]
ACC = ["#74b092","#9cc8b0","#bfdccd","#dcece4","#edf1ef"]
def pick():
    r=random.random(); c=0
    for col,p in PLAN:
        c+=p
        if r<=c: return col
    return PLAN[0][0]
blocks=[]; k=0
for r in range(5):
    for c in range(9):
        if (r,c) in drop: continue
        x0,x1,y0,y1 = xs[c]+3.5, xs[c+1]-3.5, ys[r]+3.5, ys[r+1]-3.5
        cx,cy=(x0+x1)/2,(y0+y1)/2 if r else (y0+y1)/2+25
        d=min(math.hypot(cx-sx,cy-sy) for sx,sy in stops)
        a=ACC[sum(d>t for t in (42,70,100,135))]
        blocks.append(dict(x0=x0,x1=x1,y0=y0,y1=y1,p=pick(),a=a,d=d,k=k,r=r,c=c)); k+=1
far=sorted([b for b in blocks if b["r"]>0], key=lambda b:-b["d"])
chg=set(id(b) for b in random.sample(far[:16], 8))
svg=[]
svg.append(f'<defs><clipPath id="land"><path d="{COAST} L640,380 L0,380 Z"/></clipPath></defs>')
# sea
svg.append('<g class="sea">'+''.join(f'<path d="M{x},{y} q14,-6 28,0 t28,0 t28,0"/>' for x,y in [(60,26),(190,44),(300,22),(40,52)])+'</g>')
g=['<g clip-path="url(#land)">','<g class="blocks">']
for b in blocks:
    cls="blk chg" if id(b) in chg else "blk"
    g.append(f'<rect class="{cls}" style="--p:{b["p"]};--a:{b["a"]};--k:{b["k"]}" x="{b["x0"]}" y="{b["y0"]}" width="{b["x1"]-b["x0"]}" height="{b["y1"]-b["y0"]}"/>')
g.append('</g><g class="parcels">')
for b in blocks:
    w,h=b["x1"]-b["x0"],b["y1"]-b["y0"]
    if random.random()<.7:
        n=random.choice([1,1,2])
        for i in range(1,n+1):
            if w>h: x=b["x0"]+w*i/(n+1)+random.uniform(-4,4); g.append(f'<path d="M{x:.1f},{b["y0"]} V{b["y1"]}"/>')
            else: y=b["y0"]+h*i/(n+1)+random.uniform(-4,4); g.append(f'<path d="M{b["x0"]},{y:.1f} H{b["x1"]}"/>')
    if random.random()<.35:
        if w>h: y=b["y0"]+h*random.uniform(.4,.6); g.append(f'<path d="M{b["x0"]},{y:.1f} H{b["x1"]}"/>')
        else: x=b["x0"]+w*random.uniform(.4,.6); g.append(f'<path d="M{x:.1f},{b["y0"]} V{b["y1"]}"/>')
g.append('</g>')
g.append(f'<path class="carve" d="M{A[0]},{A[1]} L{Bp[0]},{Bp[1]}"/><path class="carve" d="{COAST}" transform="translate(0,4)"/>')
g.append(f'<path class="tram" d="M{A[0]},{A[1]} L{Bp[0]},{Bp[1]}"/>')
# optimise: outlines of the blocks whose use changes
g.append('<g class="l-opt">'+''.join(f'<rect class="chgo" x="{b["x0"]}" y="{b["y0"]}" width="{b["x1"]-b["x0"]}" height="{b["y1"]-b["y0"]}"/>' for b in blocks if id(b) in chg)+'</g>')
# infer: contour lines of a fitted surface
X,Y=np.meshgrid(np.linspace(0,W,161),np.linspace(0,H,96))
F=1.0*np.exp(-(((X-250)*0.94+(Y-228)*0.34)**2/(2*78**2)+(-(X-250)*0.34+(Y-228)*0.94)**2/(2*40**2)))+0.82*np.exp(-((X-462)**2/(2*58**2)+(Y-262)**2/(2*38**2)))
cg=contourpy.contour_generator(X,Y,F)
def lines(level):
    out=[]
    for ln in cg.lines(level):
        pts=ln[::2]; out.append("M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)+("Z" if np.allclose(ln[0],ln[-1]) else ""))
    return out
g.append('<g class="l-inf">'+''.join(f'<path class="iso unc" d="{d}"/>' for d in lines(0.12))+''.join(f'<path class="iso" d="{d}"/>' for lv in (0.3,0.5,0.7,0.9) for d in lines(lv))+'<path class="peak" d="M246,228 h8 M250,224 v8 M458,262 h8 M462,258 v8"/></g>')
g.append('</g>')
svg+=g
svg.append(f'<path class="shore" d="{COAST}"/>')
# measure: catchments, a shortest route, stops
m=['<g class="l-meas">','<g class="rings" clip-path="url(#land)">']+[f'<circle cx="{x:.1f}" cy="{y:.1f}" r="44"/>' for x,y in stops]+['</g>']
m.append('<path class="route" pathLength="1" d="M296,300 V200 H170"/><rect class="home" x="292" y="296" width="8" height="8"/>')
m+= [f'<circle class="stop" cx="{x:.1f}" cy="{y:.1f}" r="4"/>' for x,y in stops]+['</g>']
svg+=m
# optimise: the Pareto front, drawn over the sea
pts=[(468+10.2*i+random.uniform(-2,2), 14+46*(i/14)**1.9+random.uniform(-1.5,1.5)) for i in range(15)]
svg.append('<g class="l-opt pareto"><path class="axis" d="M456,8 V70 H628"/>'+''.join(f'<circle class="{"pick" if i in (2,5,7,11,14) else "sol"}" cx="{x:.1f}" cy="{y:.1f}" r="{3.4 if i in (2,5,7,11,14) else 2.6}"/>' for i,(x,y) in enumerate(pts))+'</g>')
# simulate: agents on the streets and a tram on the avenue
streets=[f"M{xs[0]},{y} H{xs[9]}" for y in ys[1:5]]+[f"M{x},{ys[1]} V{ys[5]}" for x in xs[1:9]]
ag=[]
for i in range(26):
    p=random.choice(streets); d=random.uniform(9,18); b=-random.uniform(0,18)
    ag.append(f'<circle class="{"ag g" if i%3==0 else "ag"}" r="2.5"><animateMotion path="{p}" dur="{d:.1f}s" begin="{b:.1f}s" keyPoints="0;1;0" keyTimes="0;0.5;1" calcMode="linear" repeatCount="indefinite"/></circle>')
ag.append(f'<rect class="tramcar" x="-9" y="-3.5" width="18" height="7" rx="3"><animateMotion path="M{A[0]},{A[1]} L{Bp[0]},{Bp[1]}" dur="16s" keyPoints="0;1;0" keyTimes="0;0.5;1" calcMode="linear" rotate="auto" repeatCount="indefinite"/></rect>')
svg.append('<g class="l-sim" clip-path="url(#land)">'+''.join(ag)+'</g>')
FIG=f'<svg class="fig" id="fig" data-stage="0" viewBox="0 0 {W} {H}" role="img" aria-label="A neighbourhood drawn as a land-use plan, to which accessibility measures, optimised alternatives, a statistical surface and moving agents are added in turn">'+''.join(svg)+'</svg>'

STAGES=[("Plan","Urban planning and design","Training in architecture and urban planning: how neighbourhoods are laid out, and the standards a plan is expected to meet. It left one question open: how can a planner show that a plan performs as intended?"),
 ("Measure","Spatial and network analysis","The first answer is measurement. Accessibility, walkability and network efficiency are computed in GIS on real street and transit networks, so that a plan can be scored."),
 ("Optimise","Multi-objective optimisation","Once a plan can be scored, alternatives can be searched. Planning standards and bylaws become objectives and constraints, and an evolutionary algorithm generates and compares land-use plans on real city maps."),
 ("Infer","Bayesian spatial statistics","Measures and optimised plans describe a city at one moment. Bayesian spatial models relate urban form to outcomes such as heat, street violence and commuting, and state how certain each estimate is."),
 ("Simulate","Agent-based simulation","Current doctoral research moves from static models to simulation: agent-based models of individual travel, and how reliable they can be in cities where mobility data are scarce.")]
steps=''.join(f'<button class="step" role="tab" id="step-{i}" aria-controls="step-text" aria-selected="false" tabindex="-1"><span class="verb">{v}</span><span class="field">{f}</span></button>' for i,(v,f,_) in enumerate(STAGES))
import json
TEXTS=json.dumps([t for _,_,t in STAGES])

def item(href, title, date, desc):
    return f'<article class="item"><div class="head"><p class="title"><a href="{href}">{title}</a></p><span class="date">{date}</span></div><p class="desc">{desc}</p></article>'
ITEMS=''.join([
 item("research/thesis.html","MSc Thesis: Adopting Land-use Optimisation Models to achieve Spatial Sustainability","2021 – 2024","A decision-support model that writes planning standards as constraints and searches real city maps for better land-use plans. Alexandria University."),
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
  <div class="grow">
    {FIG}
    <div class="side">
      <div class="steps" role="tablist" aria-label="How the research scope developed" style="--n:0">{steps}</div>
      <p class="text" id="step-text" role="tabpanel" aria-live="polite"></p>
    </div>
  </div>
</section>

<section aria-labelledby="research">
  <h2 id="research">Research Experience</h2>
  <div class="work-list">{ITEMS}</div>
</section>

<script>
(function () {{
  var T = {TEXTS};
  var fig = document.getElementById("fig"), list = document.querySelector(".steps");
  var tabs = Array.prototype.slice.call(document.querySelectorAll(".step"));
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches, timer = null;
  function show(i) {{
    fig.setAttribute("data-stage", i); list.style.setProperty("--n", i);
    tabs.forEach(function (t, k) {{
      t.classList.toggle("on", k === i); t.classList.toggle("done", k < i);
      t.setAttribute("aria-selected", k === i ? "true" : "false"); t.tabIndex = k === i ? 0 : -1;
    }});
    var p = document.getElementById("step-text"); p.textContent = T[i]; p.setAttribute("aria-labelledby", "step-" + i);
  }}
  function stop() {{ if (timer) {{ clearInterval(timer); timer = null; }} }}
  tabs.forEach(function (t, k) {{
    t.addEventListener("mouseenter", function () {{ stop(); show(k); }});
    t.addEventListener("click", function () {{ stop(); show(k); }});
    t.addEventListener("keydown", function (e) {{
      var d = (e.key === "ArrowDown" || e.key === "ArrowRight") ? 1 : (e.key === "ArrowUp" || e.key === "ArrowLeft") ? -1 : 0;
      if (!d) return; e.preventDefault(); stop();
      var n = Math.max(0, Math.min(tabs.length - 1, k + d)); show(n); tabs[n].focus();
    }});
  }});
  if (still) {{ if (fig.pauseAnimations) fig.pauseAnimations(); show(4); return; }}
  var i = 0; show(0);
  timer = setInterval(function () {{ i += 1; show(i); if (i >= 4) stop(); }}, 3200);
}})();
</script>
```
'''
open("index.qmd","w").write(home); print("index.qmd written", len(FIG)//1000, "kB figure;", len(blocks), "blocks")
