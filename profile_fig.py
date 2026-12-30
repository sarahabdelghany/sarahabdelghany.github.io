# Research profile, version 6: the stages sit on the central avenue of a balanced planned-city layout
# (grid, avenues, diagonals and plazas, stylised after the plan of La Plata), built by build_grid.py.
# The map grows outward from the five stage junctions. Selecting a stage grows its keyword streets as dashed
# connectors along real streets to the stages that share the keyword; line weight = number of stages sharing it.
import json, math, random
D=json.load(open("profile_net.json")); random.seed(5)
X0,Y0,X1,Y1=D["band"]; ST=D["stages"]; H=702
VERB=["Plan","Measure","Optimise","Infer","Simulate"]
FIELD=["Urban planning practice","Urban analytics and GIS","Parametrisation and decision support","Data-driven statistical modelling","Simulation"]
TEXT=["The basis: urban planning theories and concepts, practised as an urban planner in consultancy offices and in planning work for Alexandria Governorate. <a href=\"https://www.linkedin.com/in/sarah-mika-il-abdelghany-82b780157/overlay/Position/2584627798/treasury/?profileId=ACoAACWq0KMB_BSb6kHEIjN9Mf0kHP4C6QoYqbE\" target=\"_blank\" rel=\"noopener\">Urban planning portfolio</a>",
      "The base that extends to everything after it, practised in workshops, vocational GIS training, CUBID, field surveying and UC-URBAN LAB.",
      "Planning rules turned into parameters: evidence-based models that support decisions. The MSc thesis, and the entry into transport planning.",
      "Data-driven approaches and statistical modelling, applied to urban planning challenges.",
      "Builds on all four: current doctoral research on simulating how people travel."]
W={1:1.2,2:1.9,3:2.8,4:3.8,5:4.8}
UP=[k%2==1 for k in range(5)]
def P(pts): return "M"+" L".join(f"{x:g},{y:g}" for x,y in pts)
def plen(pts): return sum(math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(pts,pts[1:]))
def dashed(pts, dash, gap):          # a dashed line that can be revealed from its start: returns (dasharray, hidden offset)
    L=plen(pts); n=math.ceil(L/(dash+gap))+1
    return " ".join([f"{dash} {gap}"]*n)+f" 0 {math.ceil(L)+20}", n*(dash+gap)

# base map: every line draws itself from the end the growth reaches first
fab=''.join(f'<path class="c{e["c"]}" pathLength="1" style="--t:{e["t"]}s;--d:{max(0.25,min(1.4,plen(e["pts"])/90)):.2f}s" d="{P(e["pts"])}"/>' for e in sorted(D["edges"], key=lambda e:-e["c"]))
PLZ=''.join(f'<circle class="plz" cx="{x:g}" cy="{y:g}" r="5.5"/>' for x,y in D.get("plazas",[]))
da,off=dashed(D["spine"],5,4)
spine=f'<path class="spine" style="stroke-dasharray:{da};--o:{off}" d="{P(D["spine"])}"/>'

ICON=['<path d="M-8,7 H8 L-8,-8 Z"/><path d="M-4.6,3.8 H1 L-4.6,-1.6 Z"/>',
      '<path d="M0,9 L-5.3,0.8 A6.5,6.5 0 1,1 5.3,0.8 Z"/><circle cx="0" cy="-3" r="2.2"/>',
      '<path d="M-8,-5.5 H8 M-8,0 H8 M-8,5.5 H8"/><circle class="kn" cx="-3" cy="-5.5" r="2.2"/><circle class="kn" cx="4" cy="0" r="2.2"/><circle class="kn" cx="-1" cy="5.5" r="2.2"/>',
      '<path d="M-9,6.5 H9"/><path d="M-9,5 C-4,5 -3.6,-7 0,-7 C3.6,-7 4,5 9,5"/>',
      '<path d="M-6,5 L0,-6 L6,5 Z"/><circle class="kn" cx="-6" cy="5" r="2.3"/><circle class="kn" cx="6" cy="5" r="2.3"/><circle class="kn" cx="0" cy="-6" r="2.3"/>']
defs=[]; groups=[]
for k,s in enumerate(D["states"]):
    g=[]; lab=[]
    for p in sorted(s["parts"], key=lambda p:p["n"]):
        da,off=dashed(p["pts"],7,4)
        g.append(f'<path class="kw {p["dir"]}" style="stroke-width:{W[p["n"]]};stroke-dasharray:{da};--o:{off}" d="{P(p["pts"])}"/>')
        if p["n"]==1: g.append(f'<circle class="end" cx="{p["pts"][-1][0]}" cy="{p["pts"][-1][1]}" r="3"/>')
    for i,(name,l) in enumerate(s["labels"].items()):
        if l["t"]=="along":
            a,b,c,d=l["p"]; defs.append(f'<path id="lb{k}_{i}" d="M{a},{b} L{c},{d}"/>')
            lab.append(f'<text class="kl" dy="-4.5"><textPath href="#lb{k}_{i}" startOffset="4">{name}</textPath></text>')
        else:
            lab.append(f'<circle class="kd" cx="{l["d"][0]}" cy="{l["d"][1]}" r="2.3"/><text class="kl" x="{l["p"][0]}" y="{l["p"][1]}" text-anchor="{l["a"]}">{name}</text>')
    groups.append(f'<g class="kws k{k}">'+''.join(g)+''.join(lab)+'</g>')

nodes=[]; hits=[]; lead=[]
KWL=json.load(open("keywords.json"))
for k,(x,y) in enumerate(ST):
    vy,fy=((Y0-32,Y0-16) if UP[k] else (Y1+34,Y1+50))
    ly=Y0-8 if UP[k] else Y1+8
    lead.append(f'<path class="lead l{k}" d="M{x},{y} V{ly}"/>')
    nodes.append(f'<g class="st s{k}" style="--k:{k}"><circle class="nd" cx="{x}" cy="{y}" r="15"/><g class="ic" transform="translate({x},{y}) scale(0.88)">{ICON[k]}</g>'
                 f'<text class="verb" x="{x}" y="{vy}" text-anchor="middle">{VERB[k]}</text><text class="field" x="{x}" y="{fy}" text-anchor="middle">{FIELD[k]}</text></g>')
    words=", ".join(n for n,st in KWL if k in st)
    ty=Y0-54 if UP[k] else Y1+12
    hits.append(f'<g class="hit" data-k="{k}" tabindex="0" role="button" aria-label="{VERB[k]}: {FIELD[k]}. Keywords: {words}"><circle cx="{x}" cy="{y}" r="30"/><rect x="{x-92}" y="{ty}" width="184" height="46"/></g>')

ag=[]
for a in D["agents"]:
    dur=a["L"]/26*2
    ag.append(f'<circle r="3"><animateMotion dur="{dur:.1f}s" begin="-{random.uniform(0,dur):.1f}s" repeatCount="indefinite" calcMode="linear" keyPoints="0;1;0" keyTimes="0;0.5;1" path="{P(a["pts"])}"/></circle>')

key=('<g class="key" transform="translate(20,18)"><text x="0" y="4">Dashed streets are keywords. Width: number of stages sharing the keyword</text>'
     +''.join(f'<path d="M{372+i*44},0 h20" style="stroke-width:{W[n]}"/><text x="{372+i*44+25}" y="4">{n}</text>' for i,n in enumerate((1,2,3,4)))
     +'<path class="kf" d="M566,0 h20"/><text x="591" y="4">leads on to later stages</text><path class="kb" d="M722,0 h20"/><text x="747" y="4">comes from earlier stages</text></g>')
FIG=(f'<svg class="citymap" id="pf" data-on="-1" viewBox="0 0 1000 {H}" role="group" aria-label="A planned-city street layout (grid, avenues, diagonals and plazas) with five stages placed along its central avenue: plan, measure, optimise, infer and simulate. Keywords are dashed streets that link the stages sharing them.">'
     f'<defs><filter id="pfb" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="9"/></filter>'
     f'<mask id="pfm" maskUnits="userSpaceOnUse" x="0" y="{Y0-20}" width="1000" height="{Y1-Y0+40}"><rect x="{X0+16}" y="{Y0+14}" width="{X1-X0-32}" height="{Y1-Y0-28}" fill="#fff" filter="url(#pfb)"/></mask>{"".join(defs)}</defs>'
     f'<g class="fab" mask="url(#pfm)">{fab}{PLZ}</g>{"".join(lead)}{spine}<g class="agents">{"".join(ag)}</g>'
     +''.join(groups)+''.join(nodes)+key
     +f'<text class="attr" x="980" y="{H-8}" text-anchor="end">{D.get("credit","")}</text>'+''.join(hits)+'</svg>')
def note(k):
    pos=f'bottom:{(H-(Y0-54))/H*100:.1f}%' if UP[k] else f'top:{(Y1+60)/H*100:.1f}%'
    return f'<p class="nt n{k}" style="left:{ST[k][0]/10:.1f}%;{pos}">{TEXT[k]}</p>'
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
  setTimeout(function () { if (i < 0 && fig.getAttribute("data-on") === "-1") { next(); timer = setInterval(next, 4200); } }, 7400);
})();
</script>'''
