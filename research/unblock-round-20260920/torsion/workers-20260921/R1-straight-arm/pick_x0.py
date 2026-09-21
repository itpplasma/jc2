# pick_x0.py TAG [KINDS] -> prints "x0re x0im kind" lines: base values of several kinds chosen from data/TAG_crit.json
# far: outside the convex hull (3 diameters away, generic direction); in: near the centroid (inside the hull);
# nearc/nearn: at 0.03*spacing from a cusp / node value; colA/colB: on the line through two critical values
# beyond the second, offset by +-0.01*spacing (nearly collinear arms, both sides).
import sys, json, math, cmath
from fractions import Fraction as Fr
d = json.load(open(f"data/{sys.argv[1]}_crit.json"))
kinds = sys.argv[2].split(",") if len(sys.argv) > 2 else ["far", "in", "nearc", "nearn", "colA", "colB"]
cv = [complex(a, b) for a, b, l in d["crit"]]; lab = [l for a, b, l in d["crit"]]
spacing = min(abs(a - b) for a in cv for b in cv if a != b)
cen = sum(cv) / len(cv); diam = max(abs(a - b) for a in cv for b in cv)
def rat(z, den=1000):
    return f"{Fr(round(z.real * den), den)} {Fr(round(z.imag * den), den)}"
def gp(z):   # general position margin of z: min distance from a critical value to a segment [z, other]
    def sd(P, A, B):
        AB = B - A; t0 = ((P - A) * AB.conjugate()).real / abs(AB) ** 2; t0 = min(max(t0, 0), 1)
        return abs(P - (A + t0 * AB))
    return min(sd(c, z, cj) for i, c in enumerate(cv) for j, cj in enumerate(cv) if i != j) / spacing
out = []
for k in kinds:
    if k == "far": z = cen + 3 * diam * cmath.exp(1j * 0.7)
    elif k == "in": z = cen + 0.05 * spacing * cmath.exp(1j * 1.1)
    elif k == "nearc": z = [c for c, l in zip(cv, lab) if l == "cusp"][0] + 0.03 * spacing * cmath.exp(1j * 0.4)
    elif k == "nearn": z = [c for c, l in zip(cv, lab) if l == "node"][0] + 0.03 * spacing * cmath.exp(1j * 0.4)
    elif k in ("colA", "colB"):
        a, b = cv[0], cv[1]; u = (b - a) / abs(b - a)
        z = b + 0.5 * abs(b - a) * u + (0.01 if k == "colA" else -0.01) * spacing * 1j * u
    out.append((rat(z), k, gp(complex(Fr(rat(z).split()[0]), Fr(rat(z).split()[1])))))
for r, k, g in out:
    print(r, k, f"margin/spacing={g:.4f}")
