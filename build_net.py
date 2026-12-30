# Builds the street-plan data for the research profile from the Alexandria OSM extract.
# Output: profile_net.json (edges with growth order, stage nodes, spine, keyword routes, labels, agents), all in SVG units.
import json, math, random, heapq, sys
import networkx as nx
random.seed(11)
d = json.load(open("alex_ways.json")); nodes = d["nodes"]; ways = d["ways"]
la0, lo0, TH = 31.200, 29.905, math.radians(24)
RESLEN, NEAR, DEAD, TOL, LINK = 95, 5, 16, 2.2, 40      # abstraction: shortest minor line kept, merge distance of twin lines, shortest stub, simplification
X0, X1, Y0, Y1, S, LEFT, TOP = -1750, 1450, -580, 490, 0.3, 20, 168
def xy(n):
    la, lo = nodes[n]; x = (lo - lo0) * math.cos(math.radians(la0)) * 111320; y = (la - la0) * 110540
    X = x * math.cos(TH) + y * math.sin(TH); Y = -x * math.sin(TH) + y * math.cos(TH)
    return (LEFT + (X - X0) * S, TOP + (Y1 - Y) * S)
W, H0, H1 = LEFT + (X1 - X0) * S, TOP, TOP + (Y1 - Y0) * S            # map band: x 20..980, y 168..489
P = {n: xy(n) for n in nodes}
inside = lambda p, m=0: LEFT - m <= p[0] <= W + m and H0 - m <= p[1] <= H1 + m
CLS = {"motorway": 0, "trunk": 0, "primary": 0, "secondary": 0, "tertiary": 1, "motorway_link": 1, "trunk_link": 1, "primary_link": 1, "secondary_link": 1, "tertiary_link": 1}
# 1. raw segments
use = {}
segs = []
for w in ways:
    run = []
    for n in w["nd"] + [None]:
        if n is not None and n in P and inside(P[n], 6): run.append(n)
        else:
            if len(run) > 1: segs.append((run, CLS.get(w["hw"], 2)))
            run = []
for run, c in segs:
    for i, n in enumerate(run): use[n] = use.get(n, 0) + (2 if i in (0, len(run) - 1) else 1)
G = nx.MultiGraph()
for run, c in segs:
    cur = [run[0]]
    for n in run[1:]:
        cur.append(n)
        if use[n] > 1 or n == run[-1]:
            if cur[0] != cur[-1]: G.add_edge(cur[0], cur[-1], pts=[P[m] for m in cur], c=c)
            cur = [n]
# 2. merge chains through degree-2 nodes, drop short dead ends, keep the largest component
def plen(pts): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
changed = True
while changed:
    changed = False
    for n in list(G.nodes):
        if n in G and G.degree(n) == 2:
            es = list(G.edges(n, keys=True, data=True))
            if len(es) == 2 and es[0][1] != n and es[1][1] != n and es[0][1] != es[1][1]:
                (_, a, k1, d1), (_, b, k2, d2) = es
                p1 = d1["pts"] if d1["pts"][-1] == P[n] else d1["pts"][::-1]
                p2 = d2["pts"] if d2["pts"][0] == P[n] else d2["pts"][::-1]
                G.remove_node(n); G.add_edge(a, b, pts=p1 + p2[1:], c=min(d1["c"], d2["c"])); changed = True
    for n in list(G.nodes):
        if n in G and G.degree(n) == 1:
            (_, b, k, dd), = list(G.edges(n, keys=True, data=True))
            if plen(dd["pts"]) < 9: G.remove_node(n); changed = True
G = G.subgraph(max(nx.connected_components(G), key=len)).copy()
# 2b. abstraction: keep only the long continuous lines of the plan (the sense of the network, not every street)
def merge2(G):
    changed = True
    while changed:
        changed = False
        for n in list(G.nodes):
            if n in G and G.degree(n) == 2:
                es = list(G.edges(n, keys=True, data=True))
                if len(es) == 2 and es[0][1] != n and es[1][1] != n and es[0][1] != es[1][1]:
                    (_, a, k1, d1), (_, b, k2, d2) = es
                    p1 = d1["pts"] if d1["pts"][-1] == P[n] else d1["pts"][::-1]
                    p2 = d2["pts"] if d2["pts"][0] == P[n] else d2["pts"][::-1]
                    G.remove_node(n); G.add_edge(a, b, pts=p1 + p2[1:], c=min(d1["c"], d2["c"])); changed = True
        for n in list(G.nodes):
            if n in G and G.degree(n) == 1:
                (_, b, k, dd), = list(G.edges(n, keys=True, data=True))
                if plen(dd["pts"]) < DEAD: G.remove_node(n); changed = True
    return G
def leave(pts):
    acc = 0
    for a, b in zip(pts, pts[1:]):
        acc += math.hypot(b[0] - a[0], b[1] - a[1])
        if acc >= 8: return math.atan2(b[1] - pts[0][1], b[0] - pts[0][0])
    return math.atan2(pts[-1][1] - pts[0][1], pts[-1][0] - pts[0][0])
EL = list(G.edges(keys=True, data=True)); par = list(range(len(EL)))
def find(i):
    while par[i] != i: par[i] = par[par[i]]; i = par[i]
    return i
inc = {}
for i, (u, v, k, dd) in enumerate(EL):
    pu = dd["pts"] if dd["pts"][0] == P[u] else dd["pts"][::-1]
    inc.setdefault(u, []).append((i, leave(pu))); inc.setdefault(v, []).append((i, leave(pu[::-1])))
for n, lst in inc.items():
    prs = sorted((abs(math.pi - abs((a1 - a2 + math.pi) % (2 * math.pi) - math.pi)), i, j) for x, (i, a1) in enumerate(lst) for (j, a2) in lst[x + 1:] if i != j)
    done = set()
    for dfl, i, j in prs:
        if dfl > math.radians(26): break
        if i in done or j in done: continue
        done |= {i, j}; par[find(i)] = find(j)
strokes = {}
for i in range(len(EL)): strokes.setdefault(find(i), []).append(i)
info = []
for sid, mem in strokes.items():
    L = sum(plen(EL[i][3]["pts"]) for i in mem); Lmaj = sum(plen(EL[i][3]["pts"]) for i in mem if EL[i][3]["c"] < 2)
    cls = min(EL[i][3]["c"] for i in mem) if Lmaj > 0.5 * L else 2
    info.append((L, cls, mem))
KEEPLEN = {0: 45, 1: 80, 2: RESLEN}
grid = set(); kept = []
for L, cls, mem in sorted(info, key=lambda t: (t[1] > 1, -t[0])):
    if L < KEEPLEN[cls]: continue
    sm = []
    for i in mem:
        pts = EL[i][3]["pts"]
        for a, b in zip(pts, pts[1:]):
            d = math.hypot(b[0] - a[0], b[1] - a[1]); sm += [(a[0] + (b[0] - a[0]) * t / max(1, int(d / 4)), a[1] + (b[1] - a[1]) * t / max(1, int(d / 4))) for t in range(max(1, int(d / 4)))]
    near = sum(1 for x, y in sm if any((int(x / NEAR) + dx, int(y / NEAR) + dy) in grid for dx in (-1, 0, 1) for dy in (-1, 0, 1)))
    if sm and near / len(sm) > 0.6: continue
    kept += mem
    for x, y in sm: grid.add((int(x / NEAR), int(y / NEAR)))
on = {n for i in kept for n in EL[i][:2]}; ks = set(kept)          # short links between kept lines come back, so the plan stays connected
K = nx.Graph()
for i in kept: K.add_edge(EL[i][0], EL[i][1], L=plen(EL[i][3]["pts"]))
for L, i in sorted((plen(dd["pts"]), i) for i, (u, v, k, dd) in enumerate(EL) if i not in ks and u in on and v in on and u != v):
    if L >= LINK: break
    u, v = EL[i][:2]
    try: far = nx.shortest_path_length(K, u, v, weight="L") > 8 * L + 40
    except nx.NetworkXNoPath: far = True
    if far: kept.append(i); K.add_edge(u, v, L=L)
G2 = nx.MultiGraph()
for i in kept:
    u, v, k, dd = EL[i]; G2.add_edge(u, v, pts=dd["pts"], c=dd["c"])
G = merge2(G2); G = G.subgraph(max(nx.connected_components(G), key=len)).copy()
def dp(pts, tol):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]; ch = math.hypot(b[0] - a[0], b[1] - a[1]) or 1e-9
    dmax, im = max((abs((b[0] - a[0]) * (a[1] - p[1]) - (a[0] - p[0]) * (b[1] - a[1])) / ch, i) for i, p in enumerate(pts[1:-1], 1))
    return [a, b] if dmax <= tol else dp(pts[:im + 1], tol)[:-1] + dp(pts[im:], tol)
for u, v, k, dd in G.edges(keys=True, data=True): dd["pts"] = dp(dd["pts"], TOL)
# simple graph for routing (keep the shorter of parallel edges), edge ids
E = []; R = nx.Graph()
for u, v, k, dd in G.edges(keys=True, data=True):
    L = plen(dd["pts"]); eid = len(E)
    pts = dd["pts"] if dd["pts"][0] == P[u] else dd["pts"][::-1]
    E.append({"u": u, "v": v, "pts": pts, "c": dd["c"], "L": L})
    if not R.has_edge(u, v) or R[u][v]["L"] > L: R.add_edge(u, v, L=L, id=eid, base=L * (0.75, 0.95, 1.9)[dd["c"]])
print("nodes", R.number_of_nodes(), "edges", len(E), "routing edges", R.number_of_edges())
def epts(a, b):
    e = E[R[a][b]["id"]]; return e["pts"] if e["u"] == a else e["pts"][::-1]
def path_pts(path):
    out = [P[path[0]]]
    for a, b in zip(path, path[1:]): out += epts(a, b)[1:]
    return out
# 3. stage nodes: busy junctions near the target positions (odd stages in the upper part)
TX = [130, 315, 500, 685, 870]
stage = []
for k in range(5):
    lo, hi = (H0 + 14, H0 + 135) if k % 2 else (H1 - 150, H1 - 22)
    cand = []
    for dx, dg in ((34, 4), (50, 4), (50, 3), (80, 3)):
        cand = [n for n in R.nodes if abs(P[n][0] - TX[k]) < dx and lo <= P[n][1] <= hi and R.degree(n) >= dg]
        if cand: break
    best = max(cand, key=lambda n: (sum(1 for m in R[n] if E[R[n][m]["id"]]["c"] < 2), R.degree(n), -abs(P[n][0] - TX[k])))
    stage.append(best)
print("stages", [(round(P[n][0]), round(P[n][1]), R.degree(n)) for n in stage])
# 4. spine and keyword routes (each keyword takes its own streets where it can)
KW = json.load(open("keywords.json"))
used = {}
def head(a, b):                      # direction of travel when leaving a towards b, and when arriving at b
    p = epts(a, b); return (math.atan2(p[1][1] - p[0][1], p[1][0] - p[0][0]), math.atan2(p[-1][1] - p[-2][1], p[-1][0] - p[-2][0]))
HEAD = {}
def turn(prev, cur, nxt):
    if prev is None: return 0
    h1 = HEAD.setdefault((prev, cur), head(prev, cur))[1]; h2 = HEAD.setdefault((cur, nxt), head(cur, nxt))[0]
    a = abs((h2 - h1 + math.pi) % (2 * math.pi) - math.pi)
    return 0 if a < 0.35 else 14 + 22 * a
SHARE = 2.2
def route(a, b, own=()):
    best = {(a, None): 0}; pq = [(0, a, None)]; back = {}
    while pq:
        c, n, pv = heapq.heappop(pq)
        if c > best.get((n, pv), math.inf): continue
        if n == b:
            path = [n]; st = (n, pv)
            while st in back: st = back[st]; path.append(st[0])
            return path[::-1]
        for m in R[n]:
            if m == pv: continue
            dd = R[n][m]
            nc = c + dd["base"] * (1 + SHARE * used.get(dd["id"], 0)) * (3 if dd["id"] in own else 1) + turn(pv, n, m)
            if nc < best.get((m, n), math.inf): best[(m, n)] = nc; back[(m, n)] = (n, pv); heapq.heappush(pq, (nc, m, n))
    raise RuntimeError("no route")
def mark(path, w=1):
    for a, b in zip(path, path[1:]): used[R[a][b]["id"]] = used.get(R[a][b]["id"], 0) + w
spine_legs = [route(stage[i], stage[i + 1]) for i in range(4)]
for p in spine_legs: mark(p, 1)
spine_e = {R[a][b]["id"] for p in spine_legs for a, b in zip(p, p[1:])}
routes = {}
for name, st in sorted([k for k in KW if len(k[1]) > 1], key=lambda k: -len(k[1])):
    legs = []; own = set()
    for i, j in zip(st, st[1:]):
        p = route(stage[i], stage[j], own); legs.append(p); own |= {R[a][b]["id"] for a, b in zip(p, p[1:])}
    for p in legs: mark(p)
    routes[name] = legs
# dead-end streets for keywords of one stage
dead = {}
for name, st in [k for k in KW if len(k[1]) == 1]:
    n = stage[st[0]]; need = len(name) * 6.3 + 46; path = [n]; L = 0; prev = None
    while L < need:
        cur = path[-1]; opts = [m for m in R[cur] if m not in path and inside(P[m], -12)]
        if not opts: break
        def cost(m):
            u = used.get(R[cur][m]["id"], 0) * 100
            if prev is None: return u - R[cur][m]["L"] * 0.2
            a1 = math.atan2(P[cur][1] - P[prev][1], P[cur][0] - P[prev][0]); a2 = math.atan2(P[m][1] - P[cur][1], P[m][0] - P[cur][0])
            return u + abs((a2 - a1 + math.pi) % (2 * math.pi) - math.pi) * 40
        m = min(opts, key=cost); L += R[cur][m]["L"]; prev = cur; path.append(m)
    mark(path, 3); dead[name] = path
# 5. what each stage shows, and where its labels sit
def eids(path): return [R[a][b]["id"] for a, b in zip(path, path[1:])]
def straight(pts, need, busy_at):
    # windows of the polyline that are nearly straight and at least `need` long; returns (start_dist, a, b, on_busy)
    out = []; cum = [0]
    for a, b in zip(pts, pts[1:]): cum.append(cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    for i in range(len(pts) - 1):
        for j in range(i + 1, len(pts)):
            a, b = pts[i], pts[j]; ch = math.hypot(b[0] - a[0], b[1] - a[1])
            if ch < 1: continue
            dev = max(abs((b[0] - a[0]) * (a[1] - p[1]) - (a[0] - p[0]) * (b[1] - a[1])) / ch for p in pts[i:j + 1])
            if dev > 3.2: break
            if ch >= need: out.append((cum[i], a, b, any(busy_at[i:j]))); break
    return out
states = []
for k in range(5):
    parts = []                                         # (name, n stages, direction, points, edge ids per segment)
    for name, st in KW:
        if k not in st: continue
        if len(st) == 1: parts.append((name, 1, "fw", dead[name])); continue
        i = st.index(k); legs = routes[name]
        fw = [stage[k]]; [fw.extend(p[1:]) for p in legs[i:]]
        bw = [stage[k]]; [bw.extend(p[::-1][1:]) for p in legs[:i][::-1]]
        if len(fw) > 1: parts.append((name, len(st), "fw", fw))
        if len(bw) > 1: parts.append((name, len(st), "bw", bw))
    count = {}
    for _, _, _, path in parts:
        for e in set(eids(path)): count[e] = count.get(e, 0) + 1
    placed = []; labels = {}
    names = []
    for name, n, dr, path in parts:
        if name not in names: names.append(name)
    side = lambda q: H0 if stage.index(q) % 2 else H1
    def clear(sm, gap):
        if any(math.hypot(q[0] - s[0], q[1] - s[1]) < gap for q in placed for s in sm): return False
        if any(math.hypot(P[s2][0] - s[0], P[s2][1] - s[1]) < (25 if gap > 7 else 17) for s2 in stage for s in sm): return False
        if any(abs(P[s2][0] - s[0]) < 7 and min(P[s2][1], side(s2)) - 4 <= s[1] <= max(P[s2][1], side(s2)) + 4 for s2 in stage for s in sm): return False
        return all(inside(s, -9 if gap > 7 else -2) for s in sm)
    for name in sorted(names, key=lambda nm: -len(dict(KW)[nm])):
        mine = [p for p in parts if p[0] == name]; tw = len(name) * 6.2; need = tw + 8; cands = []
        for _, n, dr, path in mine:
            pts = [P[path[0]]]; busy = []
            for a, b in zip(path, path[1:]):
                seg = epts(a, b)[1:]; e = R[a][b]["id"]; pts += seg; busy += [count[e] > 1 or e in spine_e] * len(seg)
            pen = 500 if dr == "bw" and len(mine) > 1 else 0
            for sd, a, b, onb in straight(pts, need, busy):
                if sd < 18: continue
                L = math.hypot(b[0] - a[0], b[1] - a[1]); b = (a[0] + (b[0] - a[0]) * need / L, a[1] + (b[1] - a[1]) * need / L)
                if a[0] > b[0]: a, b = b, a
                if abs(math.atan2(b[1] - a[1], b[0] - a[0])) > math.radians(38): continue
                sm = [(a[0] + (b[0] - a[0]) * t / 10, a[1] + (b[1] - a[1]) * t / 10 - 5) for t in range(11)]
                cands.append((0 if not onb else 2, sd + pen, {"t": "along", "p": [round(v, 1) for v in (*a, *b)]}, sm))
            cum = 0
            for (a, b), bz in zip(zip(pts, pts[1:]), busy):
                L = math.hypot(b[0] - a[0], b[1] - a[1])
                for f in [x / L for x in range(0, int(L), 9)] if L >= 1 else []:
                    q = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); sd = cum + L * f
                    if sd < 26: continue
                    for anc, x0, dy in (("start", q[0] + 7, 4), ("end", q[0] - 7 - tw, 4), ("middle", q[0] - tw / 2, -6), ("middle", q[0] - tw / 2, 15)):
                        sm = [(x0 + tw * t / 10, q[1] + dy - 4) for t in range(11)]
                        tx = q[0] + 7 if anc == "start" else q[0] - 7 if anc == "end" else q[0]
                        cands.append((1 if not bz else 3, sd + pen, {"t": "tag", "p": [round(tx, 1), round(q[1] + dy, 1)], "a": anc, "d": [round(q[0], 1), round(q[1], 1)]}, sm))
                cum += L
        best = None
        for gap in (13, 9, 6):
            ok = [c for c in cands if clear(c[3], gap)]
            if ok: best = min(ok, key=lambda c: (c[0], c[1])); break
        if not best:                     # last resort: the tag that keeps furthest from the labels and stages already there
            tags = [c for c in cands if c[2]["t"] == "tag" and all(LEFT + 4 <= q[0] <= W - 4 for q in c[3])]
            far = lambda c: min([math.hypot(q[0] - p[0], q[1] - p[1]) for q in c[3] for p in placed + [P[n] for n in stage]] or [99])
            if tags: best = max(tags, key=far)
        if best: placed += best[3]; labels[name] = best[2]
        else: print("no label place:", k, name)
    states.append({"parts": [{"name": nm, "n": n, "dir": dr, "pts": [[round(x, 1), round(y, 1)] for x, y in path_pts(path)]} for nm, n, dr, path in parts], "labels": labels})
# 6. growth order of the base map: random spread from the five stage nodes, in every direction
t = {n: math.inf for n in R.nodes}; pq = []
for n in stage: t[n] = 0; heapq.heappush(pq, (0, n))
speed = {}
while pq:
    tt, n = heapq.heappop(pq)
    if tt > t[n]: continue
    for m in R[n]:
        sp = speed.setdefault(R[n][m]["id"], random.uniform(0.55, 2.2)); nt = tt + R[n][m]["L"] * sp
        if nt < t[m]: t[m] = nt; heapq.heappush(pq, (nt, m))
tmax = max(v for v in t.values() if v < math.inf)
edges = []
for e in E:
    a, b = e["u"], e["v"]; pts = e["pts"]
    if t[b] < t[a]: a, b, pts = b, a, pts[::-1]
    edges.append({"c": e["c"], "t": round(t[a] / tmax * 4.6, 2), "pts": [[round(x, 1), round(y, 1)] for x, y in pts]})
# 7. agents for the Simulate stage: trips between random places, there and back
agents = []; ns = [n for n in R.nodes if inside(P[n], -10)]
while len(agents) < 40:
    a, b = random.sample(ns, 2)
    if math.hypot(P[a][0] - P[b][0], P[a][1] - P[b][1]) < 240: continue
    p = path_pts(nx.shortest_path(R, a, b, weight="base"))
    agents.append({"L": round(plen(p)), "pts": [[round(x, 1), round(y, 1)] for x, y in p]})
json.dump({"band": [LEFT, H0, W, H1], "stages": [[round(P[n][0], 1), round(P[n][1], 1)] for n in stage],
           "spine": [[round(x, 1), round(y, 1)] for p in spine_legs for x, y in path_pts(p)], "edges": edges, "states": states, "agents": agents},
          open("profile_net.json", "w"), separators=(",", ":"))
print("written; edges", len(edges))
