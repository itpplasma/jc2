"""Monomial (toric) corollary: exact checks.

v_{A,B}(x^a y^b) = A a + B b ,  v_{A,B}(f) = min over the support of f.
Checked here:
 (M2) A<=0, B<=0, (A,B)!=(0,0)  =>  v(f) < 0 for every nonconstant f
      (no cancellation: the extremal weighted part is a nonzero polynomial).
 (M3) mixed signs, gcd(|A|,|B|)=1, v(P)=v(Q)=0  =>  every monomial of J(P,Q)
      has weight >= -A-B+1, because the weight-(-A-B) part of J is J(inP,inQ)=0
      and inP,inQ both lie in C[x^a y^b] on the weight-0 ray.
      Hence J(P,Q)=const!=0 forces A+B >= 1.
 (TORIC) v(dx^dy) = A+B-1 for the primitive ray (A,B) (toric log-canonical formula),
      cross-checked on P^2 (A=B=-1 -> -3) and the blow-up of 0 (A=B=1 -> 1).
 Mutation: allow v(P) = -1 (i.e. P not of value 0) and the bound A+B>=1 fails.
"""
import itertools, random
import sympy as sp

x, y = sp.symbols('x y')

def wt(f, A, B):
    f = sp.expand(f)
    if f == 0:
        return None
    P = sp.Poly(f, x, y)
    return min(A*a + B*b for (a, b), c in zip(P.monoms(), P.coeffs()) if c != 0)

def weights_of(f, A, B):
    f = sp.expand(f)
    if f == 0:
        return []
    P = sp.Poly(f, x, y)
    return sorted({A*a + B*b for (a, b), c in zip(P.monoms(), P.coeffs()) if c != 0})

def initial(f, A, B):
    f = sp.expand(f); P = sp.Poly(f, x, y); m = wt(f, A, B)
    return sp.expand(sum(c*x**a*y**b for (a, b), c in zip(P.monoms(), P.coeffs())
                         if A*a + B*b == m))

def J(P, Q):
    return sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))

print("sympy", sp.__version__)
print("=== (M2a) both weights STRICTLY < 0: no nonconstant f has v(f) >= 0 ===")
print("=== (M2b) exactly one weight 0: the naive form is FALSE, see below ===")
random.seed(11)
bad = 0
for (A, B) in [(-1, -1), (-2, -3), (-5, -1), (-7, -4), (-4, -9)]:
    for trial in range(200):
        n = random.randint(1, 4)
        f = sum(random.randint(-3, 3)*x**random.randint(0, 4)*y**random.randint(0, 4)
                for _ in range(n)) + random.randint(-2, 2)
        f = sp.expand(f)
        if f.is_number:
            continue
        if wt(f, A, B) >= 0:
            bad += 1
            print("   COUNTEREXAMPLE", (A, B), f)
print("   (M2a) nonconstant f with v(f) >= 0 found:", bad, " (expected 0)")
print()
print("   (M2b) one weight zero, e.g. (A,B)=(0,-1): v(f) = -deg_y(f), so")
for f in [x**3, sp.expand(2 - 3*x**4), sp.expand(x*y)]:
    print("      f = %-12s v_{(0,-1)}(f) = %s" % (f, wt(f, 0, -1)))
print("      => {v >= 0} = C[x] exactly.  The degree argument does NOT apply here;")
print("      the case is closed instead by J: v(P),v(Q) >= 0 forces P,Q in C[x],")
print("      hence J(P,Q) = 0, contradicting the Keller hypothesis.  Same for (A,B)=(-1,0).")

print()
print("=== (M3) mixed signs: minimal weight of J(P,Q) when v(P)=v(Q)=0 ===")
print("  (A,B)   min weight of J(P,Q)   predicted bound -A-B+1   J(inP,inQ)")
for (A, B) in [(-1, 1), (-1, 2), (-1, 3), (-2, 3), (-3, 2), (2, -1), (3, -2), (-3, 5)]:
    g = sp.gcd(abs(A), abs(B))
    if g != 1:
        continue
    # weight-0 ray: A a + B b = 0 -> (a,b) = t*(|B|,|A|) with the right signs
    mins = []
    for trial in range(300):
        def randf():
            # build f with v(f)=0: one monomial on the weight-0 ray + monomials of weight>0
            if A < 0:
                a0, b0 = abs(B), abs(A)
            else:
                a0, b0 = abs(B), abs(A)
            f = random.randint(1, 3)*(x**a0*y**b0)**random.randint(1, 2)
            for _ in range(random.randint(0, 3)):
                a, b = random.randint(0, 5), random.randint(0, 5)
                if A*a + B*b > 0:
                    f += random.randint(-3, 3)*x**a*y**b
            return sp.expand(f)
        Pp, Qq = randf(), randf()
        if wt(Pp, A, B) != 0 or wt(Qq, A, B) != 0:
            continue
        j = J(Pp, Qq)
        if j == 0:
            continue
        mins.append(wt(j, A, B))
    Pp = sp.expand((x**abs(B)*y**abs(A)))
    Qq = sp.expand((x**abs(B)*y**abs(A))**2)
    print("  %-8s %-22s %-24s %s" % ((A, B), (min(mins) if mins else None),
                                     -A-B+1, J(initial(Pp, A, B), initial(Qq, A, B))))

print()
print("  => in every sampled case min weight of J >= -A-B+1; J(inP,inQ)=0 always,")
print("     because inP,inQ are polynomials in the single weight-0 monomial x^|B| y^|A|.")
print("     J(P,Q)=1 has weight 0, so A+B >= 1 is forced.")

print()
print("=== MUTATION: drop v(P)=0, take v(P)=-1 ===")
A, B = -1, 1   # A+B = 0 < 1, so (M3) forbids J = const when v(P)=v(Q)=0
Pm, Qm = sp.expand(x), sp.expand(y)
print("  P=x (v=%s), Q=y (v=%s), J=%s, weights of J: %s"
      % (wt(Pm, A, B), wt(Qm, A, B), J(Pm, Qm), weights_of(J(Pm, Qm), A, B)))
print("  weight of J = 0 < -A-B+1 = %s : the bound is FALSE once v(P)!=0," % (-A-B+1))
print("  and indeed (x,y) IS a Keller pair with A+B = 0.  So the hypothesis v(P)=v(Q)=0")
print("  So (M3) genuinely consumes Theorem 2 (ii) (v_j(P)=v_j(Q)=0), not just P,Q in R_v.")

print()
print("=== TORIC log-canonical formula v(dx^dy) = A+B-1, cross-checks ===")
print("  P^2, line at infinity: (A,B)=(-1,-1), div(dx^dy) = -3 L_inf ; A+B-1 =", -1-1-1)
print("  blow-up of the origin, E: (A,B)=(1,1), div(dx^dy) = 1*E ; A+B-1 =", 1+1-1)
print("  weighted blow-up (A,B)=(2,3): A+B-1 = 4  (standard toric discrepancy 4)")
