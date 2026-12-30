# Street layout for the research profile: a balanced planned-city diagram (grid, avenues, diagonals and plazas,
# in the manner of the plan of La Plata), drawn from geometry. The routing, labels, growth and agents reuse build_net.py.
import json, math, random, heapq
import networkx as nx
random.seed(11)
LEFT, W, H0, H1 = 20, 980, 168, 489
CX, CY, NC, NR = 46.25, 36, 20, 8                      # block size; number of blocks across and down
gx = lambda c: 37.5 + CX * c; gy = lambda r: 184 + CY * r
inside = lambda p, m=0: LEFT - m <= p[0] <= W + m and H0 - m <= p[1] <= H1 + m
def plen(pts): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
SC = [2, 6, 10, 14, 18]                                 # stage columns, all on the central avenue (row 4)
lines = []                                              # (a, b, class): 0 avenues and diagonals, 1 edge streets, 2 streets
for c in range(NC + 1): lines.append(((c, 0), (c, NR), 0 if c in SC else 1 if c in (0, NC) else 2))
for r in range(NR + 1): lines.append(((0, r), (NC, r), 0 if r == NR // 2 else 1 if r in (0, NR) else 2))
DIAG = [((2, 8), (18, 0)), ((2, 0), (18, 8)), ((2, 4), (10, 0)), ((10, 0), (18, 4)), ((2, 4), (10, 8)), ((10, 8), (18, 4))]
lines += [(a, b, 0) for a, b in DIAG]
def cross(a, b, c, d):
    x1, y1, x2, y2, x3, y3, x4, y4 = *a, *b, *c, *d; den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(den) < 1e-9: return None
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den; u = ((x1 - x3) * (y1 - y2) - (y1 - y3) * (x1 - x2)) / den
    return (round(x1 + t * (x2 - x1), 4), round(y1 + t * (y2 - y1), 4)) if -1e-9 <= t <= 1 + 1e-9 and -1e-9 <= u <= 1 + 1e-9 else None
key = lambda p: (round(p[0], 3), round(p[1], 3))
P = {}; G = nx.MultiGraph()
for i, (a, b, c) in enumerate(lines):
    pts = {key(a), key(b)}
    for j, (a2, b2, c2) in enumerate(lines):
        if i != j:
            q = cross(a, b, a2, b2)
            if q: pts.add(key(q))
    pts = sorted(pts, key=lambda p: (p[0] - a[0]) ** 2 + (p[1] - a[1]) ** 2)
    for p, q in zip(pts, pts[1:]):
        for n in (p, q): P[n] = (round(gx(n[0]), 1), round(gy(n[1]), 1))
        if not G.has_edge(p, q): G.add_edge(p, q, pts=[P[p], P[q]], c=c)
stage = [(float(c), float(NR // 2)) for c in SC]
FACT = (0.8, 1.0, 1.0)
src = open("build_net.py").read()
a = src.index("# simple graph for routing"); b = src.index("# 3. stage nodes"); c = src.index("# 4. spine and keyword routes")
code = (src[a:b] + src[c:]).replace("(0.75, 0.95, 1.9)", "FACT")
exec(compile(code, "build_net_generic", "exec"))
d = json.load(open("profile_net.json"))
d["plazas"] = [[gx(c), gy(r)] for c, r in [(10, 0), (10, 8), (2, 0), (2, 8), (18, 0), (18, 8), (6, 2), (6, 6), (14, 2), (14, 6)]]
d["credit"] = "Street layout stylised after the plan of La Plata: a grid with avenues, diagonals and plazas"
json.dump(d, open("profile_net.json", "w"), separators=(",", ":"))
