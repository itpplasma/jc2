"""w4r2 checks. (1) symbolic (K+B_c)^2 mixture identity; (2) Euler bookkeeping of the
interpolated source pair, incl. chi(source) cancelling; (3) fold-cusp local defect from
local orbifold group orders (sympy coset enumeration; GAP run in orders.g gives the same),
cross-checked by the cyclic-cover oracle |G(q,k)| = q*|G_target(z^2=t^q; k)|; (4) the
lc refutation of the Step-0 lemma via the double cover branched along Z."""
from fractions import Fraction as Fr
import sympy as sp
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup

ok = True
def chk(name, cond):
    global ok
    ok &= bool(cond); print(("OK  " if cond else "FAIL"), name)

# (1) two Z-components, pi^*Gt = m1 Z1 + m2 Z2 + S, pi_*Zi = ei Gt, pi_*S = d Gt, Zi disjoint.
a, b1, b2, TT, TG, GG, J1, J2, d, m1, m2, e1, e2 = sp.symbols('a b1 b2 TT TG GG J1 J2 d m1 m2 e1 e2')
mu = d + m1*e1 + m2*e2
# K+B_c = pi^*T_a + m1(b1-a)Z1 + m2(b2-a)Z2 ; pi^*T_a.Zi = ei TG ; mi Zi^2 = ei GG - Ji
KB2 = mu*TT + 2*(m1*(b1-a)*e1 + m2*(b2-a)*e2)*TG + m1*(b1-a)**2*(e1*GG - J1) + m2*(b2-a)**2*(e2*GG - J2)
Tb = lambda bb: TT + 2*(bb-a)*TG + (bb-a)**2*GG
rhs = d*TT + m1*e1*Tb(b1) + m2*e2*Tb(b2) - m1*(b1-a)**2*J1 - m2*(b2-a)**2*J2
chk("(K+B_c)^2 = d T_a^2 + sum m_i e_i T_b_i^2 - sum m_i (b_i-a)^2 J_i", sp.expand(KB2 - rhs) == 0)

# (2) Euler bookkeeping, one Z-component (m,e), P unibranch singular points (r_p = 1) plus
# generic chi(source). e(C^2\Sigma)=mu*eA, e(Sigma)=chi-mu*eA, Sigma n_p = P*mu-(mu-d)R-d+chi (Thm Sigma, chi form)
m, e, chi, R, P, eA = sp.symbols('m e chi R P eA')
mu1 = d + m*e
sum_np = P*mu1 - (mu1-d)*R - d + chi
eSig_open = (chi - mu1*eA) - sum_np          # Sigma minus its singular points
eSig_open = eSig_open.subs(eA, R - P)          # e(A^2\Gamma) = sum (r_p-1) = R-P
chk("e(Sigma^o) = d(1-R) independent of chi(source)", sp.simplify(eSig_open - d*(1-R)) == 0)
# curve terms: source (1-a)e(Sigma^o) + (1-c)e(Z^o), c = 1-m(1-b), e(Z^o) = e(1-R);
# target mixture d(1-a)(1-R) + m e (1-b)(1-R): difference must vanish identically
b = sp.symbols('b'); c = 1 - m*(1-b)
diff = (1-a)*eSig_open + (1-c)*e*(1-R) - (d*(1-a)*(1-R) + m*e*(1-b)*(1-R))
chk("curve terms of e_orb cancel exactly (no chi(source) left)", sp.simplify(diff) == 0)

# (3) local orbifold groups
def order(rels_fn, gens='x,y'):
    F, x, y = free_group(gens)
    return FpGroup(F, rels_fn(x, y)).order()
T = {n: order(lambda x, y: [x*y*x*(y*x*y)**-1, x**n]) for n in (2, 3, 4, 5)}
chk("cusp groups |T_n| = 6,24,96,600", [T[n] for n in (2,3,4,5)] == [6, 24, 96, 600])
G = {}
for q, k in [(2,2),(2,3),(2,4),(2,5),(3,2),(3,3),(3,4),(3,5)]:
    G[(q,k)] = order(lambda x, y: [(x*y)**2*((y*x)**2)**-1, x**q, y**k])
print("  fold G(q,k):", G)
# oracle: q-fold cover t^q = w+3z^2 branched along Z turns Sigma into 4t^q = 9z^2:
# q=2 -> two transversal lines with coeff 1-1/k (group Z/k x Z/k); q=3 -> cusp (T_k)
chk("cover oracle q=2: |G| = 2 k^2", all(G[(2,k)] == 2*k*k for k in (2,3,4,5)))
chk("cover oracle q=3: |G| = 3 |T_k|", all(G[(3,k)] == 3*T[k] for k in (2,3,4,5)))
chk("orbifold-cover oracle a=b=3/4: |G(2,4)| = |T_4|/d_x", G[(2,4)]*3 == T[4])
eP = lambda n: Fr(0) if n == 6 else Fr(1, T[n])       # n=6: lc not klt (Euclidean), e=0
chk("e_p(1-1/n) = (5-6beta)^2/24", all(eP(n) == (5-6*(1-Fr(1,n)))**2/24 for n in (2,3,4,5,6)))
for (q, k), g in G.items():
    cc, aa = 1-Fr(1,q), 1-Fr(1,k)
    chk(f"e(x;q={q},k={k}) = (3-2c-2a)^2/8", Fr(1,g) == (3-2*cc-2*aa)**2/8)
# local defect Lhat = 3[e(x) - m e_p(b) - (d_x-m) e_p(a)] + m (b-a)^2 J_x, m=2, d_x=3, J_x=2
for l in (4, 6):
    q = l//2
    for k in range(2, l+1):
        if (q, k) not in G and k != l: continue
        aa, bb = 1-Fr(1,k), 1-Fr(1,l)
        ex = Fr(0) if (q, k) == (3, 6) else (Fr(1, G[(q,k)]) if (q,k) in G else None)
        if ex is None: continue
        Lhat = 3*(ex - 2*eP(l) - eP(k)) + 2*(bb-aa)**2*2
        chk(f"b={bb} a={aa}: Lhat = {Lhat} = (b-a)^2", Lhat == (bb-aa)**2)
# symbolic: with the quadratic interpolants the identity Lhat = (b-a)^2 is exact
A_, B_ = sp.symbols('A B')
Ls = 3*((5-4*B_-2*A_)**2/8 - 2*(5-6*B_)**2/24 - (5-6*A_)**2/24) + 4*(B_-A_)**2
chk("symbolic Lhat(fold) = (b-a)^2", sp.expand(Ls - (B_-A_)**2) == 0)

# (4) Step 0 refutation: (C^2, Z + a Sigma) at the fold point. Direct: blow-ups give log
# discrepancies 2-1-a, 3-2-2a. Double cover t^2 = w+3z^2 (branched along Z, coefficient 1 stays 1):
# (C^2, T + a(L1+L2)) three concurrent lines, lc iff 2-1-2a >= 0. Both give a <= 1/2.
av = sp.symbols('av')
chk("Step0: direct and cover lc thresholds agree (a<=1/2)",
    sp.solve(sp.Eq(3-2-2*av, 0), av) == sp.solve(sp.Eq(2-1-2*av, 0), av) == [sp.Rational(1,2)])
z, w, u = sp.symbols('z w u')
disc = sp.factor(sp.resultant(z**3 + w*z - u, sp.diff(z**3 + w*z - u, z), z))
chk("fold branch curve is the cusp 4w^3+27u^2", sp.expand(disc - (4*w**3 + 27*u**2)) == 0)
print("ALL OK" if ok else "SOME FAILED")
