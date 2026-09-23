# Exact F_p point-count checks for the Frobenius identity and its controls.
# Oracle A (source side): enumerate source points, bin by image.
# Oracle B (target side): fibre sizes from roots of a target-side polynomial,
# independent of source enumeration (fold only), and cohomological predictions.
import sys
from collections import Counter

def fold(p):
    # W(z,w)=(z^3+wz, w) proper, branched on B: 4w^3+27v^2=0. Prediction from
    # H^3_c(U,V0)=Q(-1), H^2_c(U,V0)=Q(0): sum_{y in U}(n_y-1) = 1-p.
    img = Counter(((z**3 + w*z) % p, w) for z in range(p) for w in range(p))
    B = lambda v, w: (4*w**3 + 27*v*v) % p == 0
    lhs = sum(img.get((v, w), 0) - 1 for v in range(p) for w in range(p) if not B(v, w))
    # target-side oracle: roots of z^3+wz-v
    lhsB = sum(sum(1 for z in range(p) if (z**3 + w*z - v) % p == 0) - 1
               for v in range(p) for w in range(p) if not B(v, w))
    nB = sum(1 for v in range(p) for w in range(p) if B(v, w))
    nC = sum(1 for z in range(p) for w in range(p) if B((z**3 + w*z) % p, w))
    return lhs, lhsB, nB - nC, 1 - p

def punctured(p):
    # G(x,y)=(x^2, y/x) on C* x C, Jacobian 2; D={a=0}, C=empty.
    inv = {x: pow(x, p - 2, p) for x in range(1, p)}
    img = Counter(((x*x) % p, (y*inv[x]) % p) for x in range(1, p) for y in range(p))
    lhs = sum(img.get((a, b), 0) - 1 for a in range(1, p) for b in range(p))
    return lhs, p  # plane-source identity would demand #D-#C = p

def control3d(p):
    # docs/control-normalization.md Theorem C; D = {Delta=0} (C2), trace discriminant.
    img = Counter(); src_in_D = 0
    Delta = lambda a, b, c: (4*b*b - 4*c*b**3 - 64*a + 72*a*b*c - 108*a*a*c*c) % p
    for x in range(p):
        for y in range(p):
            h = 1 + x*y
            for z in range(p):
                a = (h**3*z + y*y*h*(4 + 3*x*y)) % p
                b = (y + 3*x*h*h*z + 3*x*y*y*(4 + 3*x*y)) % p
                c = (2*x - 3*x*x*y - x**3*z) % p
                img[(a, b, c)] += 1
                if Delta(a, b, c) == 0: src_in_D += 1
    nD = 0; lhs = 0
    for a in range(p):
        for b in range(p):
            for c in range(p):
                if Delta(a, b, c) == 0: nD += 1
                else: lhs += img.get((a, b, c), 0) - 1
    multi = sum(1 for v in img.values() if v >= 2)
    return lhs, nD - src_in_D, multi, p**3 - len(img)

for p in (5, 7, 11, 13):
    l, lB, rhs, pred = fold(p)
    print(f"fold p={p}: srcsum={l} rootsum={lB} #B-#C={rhs} weight-pred={pred}",
          "OK" if l == lB == rhs == pred else "FAIL")
for p in (5, 7, 11):
    l, need = punctured(p)
    print(f"C*xC p={p}: sum_U(n-1)={l}; plane identity demands {need}; defect={need-l} (=q)")
for p in (3, 5, 7):
    l, rhs, multi, missed = control3d(p)
    print(f"3D control p={p}: sum_U(n-1)={l} #D-#C={rhs} {'OK' if l==rhs else 'FAIL'}; "
          f"#y with n_y>=2: {multi}; #y missed: {missed}")
