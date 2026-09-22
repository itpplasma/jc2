#!/usr/bin/env python3
# run: python3 local_admission.py (uses the Sage library via `from sage.all import *`)
"""Smooth-point local admission oracle (exact, Sage/Singular).

Question decided: given a=m*f, b=n_1*f (branch (m,n_1), parametrisation
degree f) and an index alpha, does a holomorphic germ pi=(P,Q):(C^2,0)->(C^2,0)
exist with pi(0,c)=(c^a, c^b) and Jacobian det = u^(alpha-1) * unit ?
Expand P=sum_k u^k P_k(c), Q=sum_k u^k Q_k(c). With E_k := sum_{i+j=k}
(i P_i Q_j' - j P_i' Q_j) the condition is E_k == 0 for k<alpha and E_alpha(0)!=0.
Recursion (Section 4 of 02-result.md): P_k = a*lam_k, Q_k = lam_k*ghat2 - T_k/a,
T_k = -S_k/(k c^(a-1)), S_k = sum_{i+j=k, i,j>=1}(...), solvable iff c^(a-1) | S_k.
The low coefficients of S_k generate an ideal I in the jets of lam_1..lam_{alpha-1};
the germ exists iff E_alpha(0) is not in rad(I) (Rabinowitsch test).
Every lam_k is a polynomial of degree L; the report prints the highest jet index
that actually occurs, so the verdict is exact when it is < L.
"""
import sys
from sage.all import *

def local_admission(a, b, alpha, L=None, verbose=False):
    if L is None:
        L = 2 * a + alpha + 2
    names = ['t'] + [f'l{k}_{l}' for k in range(1, alpha) for l in range(L + 1)]
    R = PolynomialRing(QQ, names, order='degrevlex')
    gens = R.gens()
    t = gens[0]
    lam = {}
    idx = 1
    for k in range(1, alpha):
        lam[k] = [gens[idx + l] for l in range(L + 1)]
        idx += L + 1
    S = PolynomialRing(R, 'c')
    cc = S.gen()
    P = {0: cc**a}
    Q = {0: cc**b}
    ghat2 = (cc**b).derivative() // cc**(a - 1)   # = b c^(b-a)
    assert (cc**b).derivative() == ghat2 * cc**(a - 1)
    I_gens = []
    for k in range(1, alpha):
        lk = sum(lam[k][l] * cc**l for l in range(L + 1))
        Sk = S(0)
        for i in range(1, k):
            j = k - i
            Sk += i * P[i] * Q[j].derivative() - j * P[i].derivative() * Q[j]
        coeffs = Sk.list()
        low = coeffs[:a - 1]
        I_gens += [R(co) for co in low if co != 0]
        high = sum(coeffs[l] * cc**(l - (a - 1)) for l in range(a - 1, len(coeffs)))
        Tk = -high / k
        P[k] = a * lk
        Q[k] = lk * ghat2 - Tk / a
    # E_alpha(0): only the pairs with i,j>=1 survive at c=0 (gamma'(0)=0 for a>=2)
    E = S(0)
    for i in range(1, alpha):
        j = alpha - i
        E += i * P[i] * Q[j].derivative() - j * P[i].derivative() * Q[j]
    A0 = R(E[0])
    I = R.ideal(I_gens + [t * A0 - 1])
    impossible = (I.groebner_basis() == [R(1)])
    used = set()
    for pol in I_gens + [A0]:
        for v in pol.variables():
            used.add(str(v))
    maxl = max([int(str(v).split('_')[1]) for v in used if str(v) != 't'] + [-1])
    return (not impossible), maxl, L, A0, I_gens

def germ_check(P, Q, alpha):
    """Verify an explicit germ: Jacobian = u^(alpha-1) * unit (exact polynomials)."""
    R = PolynomialRing(QQ, 'u,c')
    u, c = R.gens()
    P = R(P); Q = R(Q)
    J = P.derivative(u) * Q.derivative(c) - P.derivative(c) * Q.derivative(u)
    ok = (J % u**(alpha - 1) == 0)
    unit = J // u**(alpha - 1)
    return ok and unit.constant_coefficient() != 0, J

if __name__ == '__main__':
    print("== explicit germs (exact) ==")
    germs = [("(2,3) f=1 alpha=2", "c^2+u", "c^3+3/2*u*c", 2),
             ("(3,4) f=1 alpha=2", "c^3+u", "c^4+4/3*u*c", 2),
             ("(2,5) f=1 alpha=3", "c^2+2*u", "c^5+5*u*c^3+15/2*u^2*c", 3),
             ("(3,4) f=1 alpha=3", "c^3+3*u*c", "c^4+4*u*c^2+2*u^2", 3),
             ("(2,3) f=2 alpha=3", "c^4+u*c", "c^6+3/2*u*c^3+3/8*u^2", 3),
             ("(2,3) f=2 alpha=3 (control C chart germ)", "c^4+u^5*c-u^4", "c^6+c^3*u^3", 3)]
    for name, P, Q, al in germs:
        ok, J = germ_check(P, Q, al)
        print(f"  {name}: P={P}, Q={Q}: Jac={J}: Jac = u^{al-1}*unit -> {ok}")
    print("== recursion oracle: (a,b,alpha) -> smooth-point germ exists? ==")
    cases = []
    for alpha in (2, 3, 4):
        for (a, b) in [(2,3),(2,5),(2,7),(2,9),(3,4),(3,5),(3,7),(3,8),(4,5),(4,6),(4,7),(4,9),(4,11),
                       (5,6),(5,8),(5,12),(6,8),(6,9),(6,10),(6,15),(2,4),(2,6),(3,6),(4,8),(8,12),(8,20)]:
            cases.append((a, b, alpha))
    for (a, b, alpha) in cases:
        try:
            alarm(120)
            ex, maxl, L, A0, gens = local_admission(a, b, alpha)
            cancel_alarm()
        except AlarmInterrupt:
            print(f"  (a,b,alpha)=({a},{b},{alpha}): TIMEOUT")
            continue
        exact = "exact" if maxl < L else "TRUNCATED(L too small)"
        f_candidates = [f for f in range(1, a + 1) if a % f == 0 and b % f == 0]
        print(f"  (a,b,alpha)=({a},{b},{alpha}): germ exists = {ex}   [max jet {maxl} < L={L}: {exact};"
              f" (m,n1,f) options {[(a//f, b//f, f) for f in f_candidates]}]")
        sys.stdout.flush()
