# gapx.py -- export an engine basis (basis.py) to the words2gap.sage format (ZvK relators g_j^beta g_j^-1 for every
# factor beta; EVTS = [factor, alpha, local generators g_s . gamma^-1]) plus ETYPE, and run ff.g level by level.
import os, re, subprocess, time
import paths  # noqa: F401
import freegrp as F

HERE = os.path.dirname(os.path.abspath(__file__))
SCAN_G = os.path.join(paths.JC2, "research/coord-20260922/existential-generation/scan.g")
FF_G = os.path.join(HERE, "..", "gap", "ff.g")


def gw(w):
    return "One(F)" if not w else "*".join(f"g[{a}]" if a > 0 else f"g[{-a}]^-1" for a in w)


def etype(pc):
    m, e, cy = len(pc["strands"]), pc["expsum"], pc["cycles"]
    if m == 2 and e == 2 and cy == 2 and len(pc["alpha"]) == 2: return "node"
    if cy == 1 and e > m - 1: return "uni"
    if cy == 1 and e == m - 1: return "fold"
    return "multi"


def export(seed, path, header=""):
    n = seed["n"]; rels = []
    for b in seed["words"]:
        for j in range(1, n + 1):
            r = F.reduce(F.mul(F.act(n, [j], b), [-j]))
            if r: rels.append(r)
    ev = [(pc["braid"], pc["alpha"], pc["X"], etype(pc)) for pc in seed["pieces"]]
    with open(path, "w") as fh:
        fh.write(f"# {header}\n")
        fh.write(f"F := FreeGroup({n});; g := GeneratorsOfGroup(F);;\n")
        fh.write("G := F / [%s];;\n" % ",\n ".join(gw(r) for r in rels))
        fh.write("EVTS := [%s];;\n" % ",\n ".join("[%d, %s, [%s]]" % (j, str(a), ", ".join(gw(x) for x in X)) for j, a, X, t in ev))
        fh.write("ETYPE := [%s];;\n" % ", ".join(f'"{t}"' for j, a, X, t in ev))
    return [t for *_, t in ev]


def run_gap(gfile, body, timeout, mem="4g"):
    script = gfile + ".run.g"
    open(script, "w").write(f'SetPrintFormattingStatus("*stdout*", false);; Read("{SCAN_G}"); Read("{FF_G}"); Read("{gfile}");\n{body}\nQUIT;\n')
    T = time.time()
    try:
        out = subprocess.run(["gap", "-q", "-o", mem, script], capture_output=True, text=True, timeout=timeout).stdout
        return out, time.time() - T, False
    except subprocess.TimeoutExpired as e:
        return (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or ""), time.time() - T, True


def parse(out):
    res = {"flags": []}
    for l in out.splitlines():
        if l.startswith("GROUP"):
            m = re.match(r"GROUP ngens (\d+) nrels (\d+) abinv (.*)", l)
            res["ngens"], res["nrels"], res["abinv"] = int(m.group(1)), int(m.group(2)), m.group(3).strip()
        elif l.startswith("LEVEL"):
            k = l.split()
            res["level"] = dict(zip(k[2::2], k[3::2])); res["level"]["maxind"] = int(k[1])
        elif l.startswith("TRIPLES"):
            res["triples"] = l[8:].strip()
        elif l.startswith("FLAG"):
            res["flags"].append(l)
    return res
