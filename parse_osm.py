# Reads the OSM XML extract (data only) and writes ways inside a bounding box as JSON.
import sys, json, xml.etree.ElementTree as ET
src, out = sys.argv[1], sys.argv[2]
S, W, N, E = 31.180, 29.870, 31.222, 29.945
KEEP = {"motorway","trunk","primary","secondary","tertiary","unclassified","residential","living_street","pedestrian",
        "motorway_link","trunk_link","primary_link","secondary_link","tertiary_link"}
nodes = {}; ways = []; cnt = {}
allb = [90, 180, -90, -180]
for ev, el in ET.iterparse(src, events=("end",)):
    if el.tag == "node":
        la, lo = float(el.get("lat")), float(el.get("lon"))
        allb = [min(allb[0], la), min(allb[1], lo), max(allb[2], la), max(allb[3], lo)]
        if S <= la <= N and W <= lo <= E: nodes[el.get("id")] = (la, lo)
        el.clear()
    elif el.tag == "way":
        tags = {t.get("k"): t.get("v") for t in el.findall("tag")}
        hw = tags.get("highway")
        cnt[hw] = cnt.get(hw, 0) + 1
        if hw in KEEP:
            nd = [n.get("ref") for n in el.findall("nd")]
            if sum(1 for n in nd if n in nodes) >= 2:
                ways.append({"hw": hw, "name": tags.get("name:en") or tags.get("name") or "", "nd": nd})
        el.clear()
used = {n for w in ways for n in w["nd"] if n in nodes}
json.dump({"nodes": {n: nodes[n] for n in used}, "ways": ways}, open(out, "w"))
print("extent of file", allb); print("ways kept", len(ways), "nodes", len(used)); print(sorted(cnt.items(), key=lambda t: -t[1])[:14])
