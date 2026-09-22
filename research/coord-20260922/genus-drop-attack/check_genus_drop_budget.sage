# Independent oracle for the local genus-drop formula and the
# degree-ramification identity of proof.md, on punctured-plane controls.
# Oracle: Singular genus() of projective closures, Singular milnor(),
# exact factorization for local degrees.  The predictions use only the
# formulas G = r - d + e(m-1) and sum_P (d-m) = mu - chi(S) - sum m_i chi(Z_i).
S = singular
S.lib('normal.lib'); S.lib('sing.lib')
S.eval('ring R=0,(z,w),dp;')

def genus_of(poly):
    S.eval('ideal I=%s;' % poly)
    return Integer(S.eval('genus(I);'))

def irreducible(poly):
    R.<z,w> = QQ[]
    f = R(poly)
    return len(f.factor()) == 1 and f.factor()[0][1] == 1

ok = True
# Control family: S = {z != 0}, pi(z,w) = (u,v) = (z^m + w^2 + w^3, w).
# Z = {z=0} = C, ramification m, u|Z = w^2+w^3 has simple critical points
# w=0 (c=0) and w=-2/3 (c=4/27); e=2, d=m, r=gcd(m,2) at each.
for m in [2, 3, 4, 5, 6]:
    base = 'z^%d+w^2+w^3' % m
    g = genus_of(base + '-7/5')
    drops = []
    for c in ['0', '4/27']:
        gc = genus_of(base + '-(' + c + ')')
        irr = irreducible(base + '-(' + c + ')')
        drops.append((c, gc, irr))
    r = gcd(m, 2); e = 2; d = m
    G = r - d + e*(m-1)             # predicted 2(g-g_c) per critical value
    pred_ok = all(2*(g-gc) == G and irr for (c, gc, irr) in drops)
    # Milnor number at the origin: nu = 2*gamma + r - 1 = 1 - d + e(m-1)
    # local Milnor number at the origin: local ordering ds
    S.eval('ring Rloc=0,(z,w),ds; poly f=%s;' % base)
    mil = Integer(S.eval('milnor(f);'))
    S.eval('setring R;')
    nu_pred = 1 - d + e*(m-1)
    ok = ok and pred_ok and (mil == nu_pred)
    print("m=%d generic g=%d special %s  G_pred=%d  milnor=%d nu_pred=%d  %s"
          % (m, g, drops, G, mil, nu_pred, "OK" if pred_ok and mil == nu_pred else "FAIL"))

# Degree-ramification identity with a genuine excess point (Whitney cusp):
# S = C^2 minus Z, Z={3z^2+w=0} = C, pi(z,w)=(z^3+wz, w), mu=3, m=2, chi(S)=0.
R.<z,w,a,b,T> = QQ[]
excess = 0
for z0 in [0, 1, -2, 3/7]:
    w0 = -3*z0^2
    a0 = z0^3 + w0*z0
    # local degree at (z0,w0) = multiplicity of z0 as a root of T^3 + w0 T - a0
    P = (T^3 + w0*T - a0).univariate_polynomial()
    d = [mult for (fac, mult) in P.factor() if fac(z0) == 0][0]
    excess += d - 2
    print("Whitney control: point z0=%s local degree d=%d (m=2)" % (z0, d))
# symbolic: at a general point z0 of Z the fibre polynomial factors as
# (T-z0)^2 (T+2 z0), so d=2=m unless z0=0
Rz.<Z0,TT> = QQ[]
assert TT^3 - 3*Z0^2*TT + 2*Z0^3 == (TT-Z0)^2*(TT+2*Z0)
pred = 3 - 0 - 2*1
print("sum (d-m) over sampled Z points =", excess, " identity predicts", pred)
ok = ok and excess == pred
print("ALL OK" if ok else "SOME CHECK FAILED")
