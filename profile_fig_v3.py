# Research profile, version 3: a street plan in single lines.
# Five stages sit on one avenue. Each keyword is a side street; selecting a stage grows its keyword
# streets out of the node to the other stages that share the keyword. Line weight = number of stages sharing it.
import math, random
NX=[130,315,500,685,870]; NY=[350,320,350,320,350]
KN=[(16,340)]+list(zip(NX,NY))+[(984,340)]
VERB=["Plan","Measure","Optimise","Infer","Simulate"]
FIELD=["Urban planning practice","Urban analytics and GIS","Parametrisation and decision support","Data-driven statistical modelling","Simulation"]
TEXT=["The basis: urban planning theories and concepts, practised as an urban planner in consultancy offices and in planning work for Alexandria Governorate.",
      "The base that extends to everything after it, practised in workshops, vocational GIS training, CUBID, field surveying and UC-URBAN LAB.",
      "Planning rules turned into parameters: evidence-based models that support decisions. The MSc thesis, and the entry into transport planning.",
      "Data-driven approaches and statistical modelling, applied to urban planning challenges.",
      "Builds on all four: current doctoral research on simulating how people travel."]
# keyword, stages that share it, lane (signed: negative above the avenue)
KW=[("GIS",[1,2,3,4],-1),("Spatial Analysis",[1,2,3,4],1),
    ("Network Analysis",[1,2,3],-2),("Accessibility",[1,2,3],2),
    ("Land-Use Planning",[0,1,2],-3),("Planning Standards",[0,2],3),
    ("Transport Planning",[2,3,4],-4),("Decision Support",[2,4],4),
    ("Statistical Modelling",[3,4],-3),("Data-Driven Methods",[3,4],3),
    ("Urban Design",[0],0),("Field Surveying",[1],0),("Multi-Objective Optimisation",[2],0),("Mobility Simulation",[4],0)]
OFF=lambda lane: (1 if lane>0 else -1)*(30+23*(abs(lane)-1))
W={1:1.2,2:1.9,3:2.8,4:3.8,5:4.8}

def f(x):
    for (x0,y0),(x1,y1) in zip(KN,KN[1:]):
        if x0<=x<=x1:
            u=(x-x0)/(x1-x0)
            return y0+(y1-y0)*(1-math.cos(math.pi*u))/2, (y1-y0)*math.pi/2*math.sin(math.pi*u)/(x1-x0)
    raise ValueError(x)
def pt(x,d):
    y,s=f(x); n=math.hypot(1,s)
    return (x-d*s/n, y+d/n)
def lane(x0,x1,d,step=12):
    n=max(1,round(abs(x1-x0)/step)); return [pt(x0+(x1-x0)*i/n,d) for i in range(n+1)]
def P(pts): return "M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)

random.seed(7)
fab=[]
for d in [OFF(l) for l in (-5,-4,-3,-2,-1,1,2,3,4,5)]:
    a,b=(16,984) if abs(d)<100 else (16+random.choice([0,30,70]),984-random.choice([0,40,80]))
    fab.append(P(lane(a,b,d)))
x=34
while x<975:
    if all(abs(x-n)>16 for n in NX):
        lo=random.choice([-5,-5,-4,-3,-2,1]); hi=random.choice([5,5,4,3,2,-1])
        if hi-lo>=3: fab.append(P([pt(x,OFF(lo) if lo else 0),pt(x,OFF(hi) if hi else 0)]))
    x+=random.choice([30,36,42,50])
UP=[k%2==1 for k in range(5)]                  # title above the plan for stages on a crest
cross=[P([(NX[k],NY[k]-(134 if UP[k] else 122)),(NX[k],NY[k]+(122 if UP[k] else 134))]) for k in range(5)]
AVE=P(lane(16,984,0,8))

ICON=['<path d="M-8,7 H8 L-8,-8 Z"/><path d="M-4.6,3.8 H1 L-4.6,-1.6 Z"/>',
      '<path d="M0,9 L-5.3,0.8 A6.5,6.5 0 1,1 5.3,0.8 Z"/><circle cx="0" cy="-3" r="2.2"/>',
      '<path d="M-8,-5.5 H8 M-8,0 H8 M-8,5.5 H8"/><circle class="kn" cx="-3" cy="-5.5" r="2.2"/><circle class="kn" cx="4" cy="0" r="2.2"/><circle class="kn" cx="-1" cy="5.5" r="2.2"/>',
      '<path d="M-9,6.5 H9"/><path d="M-9,5 C-4,5 -3.6,-7 0,-7 C3.6,-7 4,5 9,5"/>',
      '<path d="M-6,5 L0,-6 L6,5 Z"/><circle class="kn" cx="-6" cy="5" r="2.3"/><circle class="kn" cx="6" cy="5" r="2.3"/><circle class="kn" cx="0" cy="-6" r="2.3"/>']

defs=[]; groups=[]
for k in range(5):
    g=[]; labels=[]
    mine=sorted([w for w in KW if k in w[1]], key=lambda w: len(w[1]))
    for name,st,ln in mine:
        n=len(st); wid=W[n]; kid=f"l{k}_{[w[0] for w in KW].index(name)}"
        node=(NX[k],NY[k])
        if n==1:                                   # a dead-end street on the side away from the title
            d=122 if UP[k] else -122; back=k==4; L=len(name)*6.3+34
            x1=NX[k]-L if back else NX[k]+L
            g.append(f'<path class="kw fw" pathLength="1" style="stroke-width:{wid}" d="{P([node]+lane(NX[k],x1,d))}"/>')
            ex,ey=pt(x1,d); g.append(f'<circle class="end" cx="{ex:.1f}" cy="{ey:.1f}" r="3.2"/>')
            fw=not back
        else:
            d=OFF(ln); F=[j for j in st if j>k]; B=[j for j in st if j<k]
            for tg,cls in ((F,"fw"),(B,"bw")):
                if not tg: continue
                far=max(tg) if cls=="fw" else min(tg)
                g.append(f'<path class="kw {cls}" pathLength="1" style="stroke-width:{wid}" d="{P([node]+lane(NX[k],NX[far],d)+[(NX[far],NY[far])])}"/>')
                for j in tg:
                    if j!=far:
                        g.append(f'<path class="kw {cls} stub" pathLength="1" style="stroke-width:{wid};--d:{0.25+0.3*abs(j-k):.2f}s" d="{P([pt(NX[j],d),(NX[j],NY[j])])}"/>')
            fw=bool(F)
        a,b=(NX[k]+14,NX[k]+200) if fw else (NX[k]-200,NX[k]-14)
        a,b=max(a,17),min(b,983)
        defs.append(f'<path id="{kid}" d="{P(lane(a,b,d,10))}"/>')
        anc='' if fw else ' text-anchor="end"'
        labels.append(f'<text class="kl" dy="-4.5"{anc}><textPath href="#{kid}" startOffset="{"0" if fw else "100%"}">{name}</textPath></text>')
    groups.append(f'<g class="kws k{k}">'+''.join(g)+''.join(labels)+'</g>')

nodes=[]; hits=[]
for k in range(5):
    x,y=NX[k],NY[k]
    vy,fy=((y-160,y-144) if UP[k] else (y+156,y+172))
    nodes.append(f'<g class="st s{k}" style="--k:{k}"><circle class="nd" cx="{x}" cy="{y}" r="17"/><g class="ic" transform="translate({x},{y})">{ICON[k]}</g>'
                 f'<text class="verb" x="{x}" y="{vy}" text-anchor="middle">{VERB[k]}</text><text class="field" x="{x}" y="{fy}" text-anchor="middle">{FIELD[k]}</text></g>')
    words=", ".join(w[0] for w in KW if k in w[1])
    ty=y-182 if UP[k] else y+138
    hits.append(f'<g class="hit" data-k="{k}" tabindex="0" role="button" aria-label="{VERB[k]}: {FIELD[k]}. Keywords: {words}"><circle cx="{x}" cy="{y}" r="40"/><rect x="{x-92}" y="{ty}" width="184" height="44"/></g>')

key=('<g class="key" transform="translate(18,18)"><text x="0" y="4">Street width: number of stages sharing the keyword</text>'
     +''.join(f'<path d="M{262+i*44},0 h20" style="stroke-width:{W[n]}"/><text x="{262+i*44+25}" y="4">{n}</text>' for i,n in enumerate((1,2,3,4)))
     +'<path class="kf" d="M462,0 h20"/><text x="487" y="4">leads on to later stages</text><path class="kb" d="M622,0 h20"/><text x="647" y="4">comes from earlier stages</text></g>')
H=640
FIG=(f'<svg class="streets" id="pf" data-on="-1" viewBox="0 0 1000 {H}" role="group" aria-label="A street plan with five stages on one avenue: plan, measure, optimise, infer and simulate. Keywords are side streets that link the stages sharing them.">'
     f'<defs>{"".join(defs)}</defs><g class="fab">{"".join(f"<path d=%r/>"%p for p in fab).replace(chr(39),chr(34))}</g><g class="crs">{"".join(f"<path class=%r d=%r/>"%("c%d"%k,p) for k,p in enumerate(cross)).replace(chr(39),chr(34))}</g>'
     f'<path class="ave" pathLength="1" d="{AVE}"/><circle class="car" r="3.6"><animateMotion path="{AVE}" dur="30s" repeatCount="indefinite"/></circle>'
     +''.join(groups)+''.join(nodes)+key+''.join(hits)+'</svg>')
def note(k):
    pos=f'bottom:{(H-(NY[k]-182))/H*100:.1f}%' if UP[k] else f'top:{(NY[k]+184)/H*100:.1f}%'
    return f'<p class="nt n{k}" style="left:{NX[k]/10:.1f}%;{pos}">{TEXT[k]}</p>'
NOTES=''.join(note(k) for k in range(5))
SCRIPT='''<script>
(function () {
  var fig = document.getElementById("pf"), box = fig.parentNode, hits = Array.prototype.slice.call(fig.querySelectorAll(".hit"));
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches, timer = null, i = -1;
  function show(k) { fig.setAttribute("data-on", k); box.setAttribute("data-on", k); }
  function stop() { if (timer) { clearInterval(timer); timer = null; } }
  hits.forEach(function (h) {
    var k = +h.dataset.k;
    ["mouseenter", "focus", "click"].forEach(function (e) { h.addEventListener(e, function () { stop(); show(k); }); });
  });
  if (still) { show(2); return; }
  function next() { i = (i + 1) % 5; show(i); }
  setTimeout(function () { if (i < 0 && fig.getAttribute("data-on") === "-1") { next(); timer = setInterval(next, 3800); } }, 2700);
})();
</script>'''
