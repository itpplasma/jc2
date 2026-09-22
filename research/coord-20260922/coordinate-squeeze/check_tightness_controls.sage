# Controls for the per-coordinate tightness identity of proof.md (Section 5).
# (1) Punctured-plane controls (no plane): S'=C^* x C in X=C^2, u=z^m+w^2+w^3.
#     Prediction from chi(X)=1 (NOT 1+s):  sum_p mu_p = 2g-1+n  and
#     sum_c rank(T_c-I) = sum_c [2(g-g_c)-(r_c-1)] = 2g-1+n  (slack n-1, no +s).
#     Oracles: Singular genus() of projective closures, Singular milnor() in ds
#     ordering at each critical point, QQbar factor counts for branches r_c and
#     for the places at infinity n (edge polynomial z^m+w^3 of the Newton polygon).
# (2) Briancon (plane, no mate): monodromy ranks from Kodaira types of the
#     genus-one family w^2=D_U(p) (quartic invariants), compared with the
#     slack formula  sum rank = 2g+k-1-sum(k-k_c)-sum b_1  and Keller slack n+s-1>=1.
S = singular
S.lib('normal.lib')
S.eval('ring R=0,(z,w),dp;')
def genus_of(poly):
    S.eval('ring Rg=0,(z,w),dp;'); S.eval('ideal I=%s;' % poly)
    return Integer(S.eval('genus(I);'))
def milnor_at(poly, w0):
    S.eval('ring Rloc=0,(z,w),ds;')
    S.eval('poly f=subst(%s,w,w+(%s));' % (poly, w0))
    S.eval('f=f-jet(f,0);')
    return Integer(S.eval('milnor(f);'))
Rq.<z,w> = QQbar[]
def nfactors(f):
    return sum(1 for (fa, e) in f.factor())
ok = True
for m in [2, 3, 4, 5, 6]:
    base = 'z^%d+w^2+w^3' % m
    g = genus_of(base + '-7/5')
    n = nfactors(z^m + w^3)          # places at infinity of the generic fibre
    tot_mu = 0; tot_rank = 0
    for (c, w0) in [('0', '0'), ('4/27', '-2/3')]:
        gc = genus_of(base + '-(' + c + ')')
        mu = milnor_at(base, w0)
        a = QQ(3*QQ(w0) + 1)          # u - c = z^m + a w'^2 + w'^3, w'=w-w0
        r = nfactors(z^m + a*w^2)     # branches at the critical point
        tot_mu += mu; tot_rank += 2*(g - gc) - (r - 1)
        ok = ok and (mu == 2*(g - gc) - (r - 1))   # Kaliman local form
    pred = 2*g - 1 + n
    good = (tot_mu == pred) and (tot_rank == pred)
    ok = ok and good
    print("m=%d g=%d n=%d sum_mu=%d sum_rank=%d pred 2g-1+n=%d slack=%d %s"
          % (m, g, n, tot_mu, tot_rank, pred, tot_rank - 2*g, "OK" if good else "FAIL"))
# (2) Briancon
Rb.<p,U> = QQ[]
B = 8*p^2 - 4*p - 1
D = B^2 + 36*U*p^3*(p - 1)
a4, b3, c2, d1, e0 = [D.coefficient({p: k}) for k in (4, 3, 2, 1, 0)]
I = 12*a4*e0 - 3*b3*d1 + c2^2
J = 72*a4*c2*e0 + 9*b3*c2*d1 - 27*a4*d1^2 - 27*e0*b3^2 - 2*c2^3
Dl = 4*I^3 - J^2
print("Briancon 4I^3-J^2 =", Dl.factor())
kod_rank = 0
Rt.<tt> = QQ[]
assert all(f.degree(p) <= 0 for f in (I, J, Dl))
for u0 in [0, QQ(-16)/9]:
    uv = lambda f: Rt(f.subs(p=0)(p=0, U=tt))
    oI = uv(I).valuation(tt - u0); oJ = uv(J).valuation(tt - u0)
    oD = uv(Dl).valuation(tt - u0)
    # minimal (oD<12): oD=2 & I(u0)!=0 -> I_2 (unipotent, rank 1, b1=1);
    #                 oD=2 & oI>=1, oJ=1 -> II (order 6, rank 2, b1=0)
    if oD == 2 and oI == 0: t, rk, b1 = 'I_2', 1, 1
    elif oD == 2 and oI >= 1 and oJ == 1: t, rk, b1 = 'II', 2, 0
    else: t, rk, b1 = '?', None, None
    print("  U=%s ordDelta=%d ordI=%d ordJ=%d type %s rank(T-I)=%s" % (u0, oD, oI, oJ, t, rk))
    ok = ok and rk is not None; kod_rank += rk if rk else 0
g, k = 1, 3
# Suzuki: sum lambda_c = 2g-1+k = 4, both values drop genus 1->0 (lambda>=2 each)
# so k_c = k at both; slack formula with b_1 = 1 + 0:
slack_formula = 2*g + k - 1 - 0 - (1 + 0)
print("Briancon sum rank (Kodaira) =", kod_rank, " slack formula =", slack_formula,
      " slack =", kod_rank - 2*g, "(minimal Keller slack n+s-1 = 1)")
ok = ok and kod_rank == slack_formula == 3
print("ALL OK" if ok else "SOME CHECK FAILED")
