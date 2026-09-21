# fga_replay.py TAG [TAG...] -- independent replay of the chain verdicts with GAP's FGA package: writes the chain-based
# generators (W2 chain.py, base sheet 1) of each straight-arm basis as a GAP subgroup of the free group and asks FGA for
# its rank and index (a second Stallings-folding implementation).  Output: logs/fga_replay.log
import sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "R1-clean-chain"))
import chain
from sa_chain import load
def gapword(w):
    return "*".join(f"f.{abs(a)}" + ("" if a > 0 else "^-1") for a in w) if w else "One(f)"
lines = ['ok := LoadPackage("fga");; Print("fga loaded: ", ok, "\\n");']
for tag in sys.argv[1:]:
    d = load(tag); n = d["n"]; bad = chain.bad_pieces(d)
    for j0 in (1, n):
        cfg = chain.chain_config(n, bad, j0)
        gens = ",".join(gapword(w) for w in cfg["gens"])
        lines.append(f'f := FreeGroup({n});; H := Subgroup(f, [{gens}]);; '
                     f'Print("{tag} j0={j0}: chain.py index = {cfg["index"]}, FGA rank = ", RankOfFreeGroup(H), ", FGA index in F_{n} = ", Index(f, H), "\\n");')
open("fga_replay.g", "w").write("\n".join(lines) + "\nQUIT;\n")
out = subprocess.run(["gap", "-q", "fga_replay.g"], capture_output=True, text=True, timeout=600)
print(out.stdout); print(out.stderr[-500:] if out.stderr else "", end="")
