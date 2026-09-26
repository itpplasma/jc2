# Oracle for dictionary.md (Theorem DT, Corollary LOC).  Base aeebf746.
# Independent of the contact/Puiseux derivation in the proof: places at
# infinity of the GENERIC fibre P=T (T transcendental, base F=Q(T)) come
# from Sage MacLane valuation extensions; the genus from Singular genus()
# at two rational T; mu from Singular vdim at a random target point.
F = FractionField(QQ['T']); T = F.gen()
K.<x> = FunctionField(F)
RY.<Y> = K[]
Rst.<s,t> = QQ[]
R2.<X,V> = QQ[]
S = singular; S.lib('normal.lib')
Zr = QQ['Z'].gen()
phi = Rst.hom([X - V, V], R2)          # x=s+t, y=t ; det 1 so J_xy=J_st
ok = True

def resdeg(k):
    return 1 if k is F else k.modulus().degree()

def minpoly_F(r, k):
    if k is F:
        return None
    c = r.charpoly('Z') if hasattr(r, 'charpoly') else r.matrix().charpoly('Z')
    return c.radical() if hasattr(c, 'radical') else c

def to_L(p, y):
    return p(x, y)

def check(name, Pst, Qnum=None, Qden=1, mu_oracle=None):
    global ok
    Pp = phi(Pst); d = Pp.total_degree()
    Pd = sum(c*m for c, m in zip(Pp.coefficients(), Pp.monomials()) if m.degree() == d)
    lc = Pd.monomial_coefficient(V^d); Pp = Pp/lc; Pd = Pd/lc
    L.<y> = K.extension(Pp(x, Y) - T)
    Pyl = Pp.derivative(V)(x, y)
    Ql = Jl = None
    if Qnum is not None:
        Qn = phi(Rst(Qnum)); Qd = phi(Rst(Qden))
        Jn = Pp.derivative(X)*(Qn.derivative(V)*Qd - Qn*Qd.derivative(V)) \
           - Pp.derivative(V)*(Qn.derivative(X)*Qd - Qn*Qd.derivative(X))
        Ql = Qn(x, y)/Qd(x, y); Jl = Jn(x, y)/(Qd(x, y)^2)
    Pd1 = Pd(1, Zr); rootmult = dict((fa.monic(), m) for fa, m in Pd1.factor())
    rows = []; degsum = 0; chi = 0; mu = 0; global W_; W_ = {}
    for w in K.valuation(1/x).extensions(L):
        e = 1/w.value_group().gen(); k = w.residue_field(); fr = resdeg(k)
        A = -e*(1 + w(Pyl))                      # A_D = ord(dx/P_y)+1
        if w(y/x) > 0:
            dirp = Zr
        else:
            r = w.reduce(y/x); mp = minpoly_F(r, k)
            dirp = (Zr - QQ(r)) if mp is None else QQ['Z']([QQ(c) for c in mp.list()])
        row = dict(e=e, f=fr, A=A, dir=dirp, s=rootmult.get(dirp.monic())); W_[id(row)] = w
        if Ql is not None:
            oJ = e*w(Jl); wq = w(Ql)
            if wq < 0:
                j = -e*wq; row['Qpole'] = j; mu += fr*j; good = (A + oJ == -j)
            else:
                rq = w.reduce(Ql); mp = minpoly_F(rq, k)
                gQ = (Ql - rq) if mp is None else mp(Ql)
                m = e*w(gQ); row['Qfinite_m'] = m; good = (A + oJ == m) and m >= 1
            row['ordJ'] = oJ; ok = ok and good
            if not good: print('   IDENTITY FAILED', row)
        degsum += fr*e; chi += fr*(A - 1); rows.append(row)
    S.eval('ring R=0,(X,V),dp;')
    gs = [Integer(S.eval('genus(ideal(%s-(%s)));' % (Pp, c))) for c in ['7/5', '-11/3']]
    gpred = (chi + 2)/2
    ok = ok and degsum == d and gs[0] == gs[1] == gpred
    print('%s: d=%d P_d(1,Z)=%s sum(e f)=%d genus: RH(omega)=%s Singular=%s'
          % (name, d, Pd1.factor(), degsum, gpred, gs))
    for r in rows:
        print('   place', r)
    loc = all(r['A'] >= 0 for r in rows if r['s'] is not None and 2*r['s'] <= d)
    print('   ST per-place bound (A>=0 where 2s<=d):', loc); ok = ok and loc
    if Ql is not None:
        print('   mu from Q-poles =', mu, ' mu oracle =', mu_oracle)
        if mu_oracle is not None:
            ok = ok and mu == mu_oracle
        # Theorem MU: per polar place j <= r(2-d/s); mu <= 2 s_l - d
        pp = [r for r in rows if 'Qpole' in r]
        perplace = all(r['Qpole'] <= r['e']*(2 - d/r['s']) for r in pp)
        sl = max(rootmult.values())
        print('   MU: per-place j<=e(2-d/s):', perplace, ' mu=%d vs 2*s_l-d=%d' % (mu, 2*sl - d),
              '(Keller rows must satisfy both)')
        return rows, L, y, perplace and mu <= 2*sl - d
    return rows, L, y, None

def vdim(Pst, Qnum, Qden=1):
    a, b = 3/7, -5/11
    S.eval('ring Rs=0,(s,t),dp;')
    S.eval('ideal I=%s-(%s),%s-(%s)*(%s); I=std(I);' % (Pst, a, Qnum, b, Qden))
    return Integer(S.eval('vdim(I);'))

print('== C1 Keller automorphism P=s+(t+s^2)^2, Q=t+s^2 (no missing curve)')
P1 = s + (t + s^2)^2; Q1 = t + s^2
ok = ok and check('C1', P1, Q1, mu_oracle=vdim(P1, Q1))[3]

print('== C1 swapped: Q-fibres with mate -P (LOC for the second output)')
ok = ok and check('C1swap', Q1, -P1, mu_oracle=vdim(Q1, -P1))[3]

print('== C2 retained-pole rational exact mate, k=1+s^2 t')
k = 1 + s^2*t
P2 = s*k*(3*k - 2); Q2n = t; Q2d = (3*k - 2)^2
ok = ok and check('C2', P2, Q2n, Q2d, mu_oracle=vdim(P2, Q2n, Q2d))[3]

print('== C3 same-source (8,12) control, NOT Keller: g0=s^3 t+s, P=g0^2+t, Q=-g0^3')
g0 = s^3*t + s
P3 = g0^2 + t; Q3 = -g0^3
rows3, L3, y3, mu3 = check('C3', P3, Q3, mu_oracle=vdim(P3, Q3))
# W16 identity sum_k ord_u z_k = 0 with u=1/x, z=y+T(u), T(u)=u^2 (q=1)
sz = sum(r['f']*r['e']*W_[id(r)](y3 + 1/x^2) for r in rows3)
print('   sum over Puiseux roots of ord_u(z) =', sz, '(W16 (11) identity predicts 0)')
ok = ok and sz == 0 and mu3 == False   # non-Keller (8,12) must VIOLATE MU
# drop site on M: critical value T=0 of A(c,0)=c^2 with m=2 predicts drop 1
S.eval('ring Rd=0,(s,t),dp; poly f=%s;' % P3)
g0v = Integer(S.eval('genus(ideal(f));')); nfac = Integer(S.eval('size(factorize(f)[1]);')) - 1
ok = ok and g0v == 1 and nfac == 1
print('   genus of P=0 fibre =', g0v, '(generic 2); T=0 is the only critical value of the boundary polynomial A(c,0)=c^2 (c=0 is the cusp point of D: U^3=W^2); irreducible factors:', nfac)
fin = [r for r in rows3 if 'Qfinite_m' in r]
nM = sum(r['f'] for r in fin)
w16 = (nM == 2 and all(r['e'] == 1 and r['Qfinite_m'] == 2 and r['dir'] == Zr
                       and r['A'] + r['ordJ'] == 2 for r in fin))
print('   W16 dictionary on M: places with Q finite =', nM, '(= deg_c A(c,0)=2),',
      'q=e_place=1, m=2, direction y/x->0 (zero root):', w16)
ok = ok and w16

print('== C4 Briancon (no mate), original x=X+V... via s=x, t=y convention')
sb, tb = s, t
s0 = sb*tb + 1; p0 = sb*s0 + 1
P4 = p0^2*(s0^2 + tb) - (5/3)*p0*s0 - s0/3
check('C4', P4)

print('== C5 P_a family a=2 (single output, ST equality case)')
check('C5', (s*t)^2 - s)
print('ALL OK' if ok else 'SOME CHECK FAILED')
