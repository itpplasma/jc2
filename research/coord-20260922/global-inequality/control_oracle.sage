# ORACLE side of the numerical control (proof.md, Section 6).
# Independent of control_predict.py: it never uses the formula G = r - d + e(m-1),
# critical points of W o nu, or gcd(m,e).  It works with the implicit equation h of S
# (Singular elimination), Singular milnor() in local ordering, the discriminant of h
# along each line family, and Singular genus() of the model curves {w^m = h|_{L_c}}
# over Q (c = 0) and over F_p at roots of the irrational factor (good primes).
# Reads control_predict.json and compares the per-value genus drops.
import json
S = singular
S.lib('normal.lib'); S.lib('sing.lib'); S.lib('primdec.lib'); S.lib('elim.lib')
S.eval('short=0;')
pred = json.load(open('control_predict.json'))
ok = True
def check(flag, msg):
    global ok
    print(('ok   ' if flag else 'FAIL ') + msg, flush=True); ok = ok and bool(flag)

# 1. implicit equation by elimination (not a resultant)
S.eval('ring E=0,(s,u,v),dp;')
S.eval('ideal J = u-(s^6+2*s^5+s^4+s^2), v-(s^6+2*s^5+s^4+s^3+2*s^2);')
S.eval('ideal K = eliminate(J, s);')
check(Integer(S.eval('size(K);')) == 1, 'elimination ideal is principal')
S.eval('ring P=0,(u,v),dp; poly h = imap(E,K)[1];')
hstr = S.eval('print(h);').replace('\n', '')
check(Integer(S.eval('deg(h);')) == 6, 'deg h = 6')
# 2. singular locus = origin only; A_2 cusp there (Milnor 2 => unibranch cusp)
S.eval('ideal SL = radical(ideal(h, diff(h,u), diff(h,v)));')
check(S.eval('size(reduce(ideal(u,v), std(SL)));') == '0' and
      S.eval('size(reduce(SL, std(ideal(u,v))));') == '0', 'Sing(S) = {origin}')
S.eval('ring Pl=0,(u,v),ds; poly hl = imap(P,h);')
check(Integer(S.eval('milnor(hl);')) == 2, 'Milnor(h,0) = 2: A_2 cusp, unibranch')
S.eval('ring P3=0,(w,u,v),ds; poly X2 = w^2 - imap(P,h);')
check(Integer(S.eval('milnor(X2);')) == 2, 'surface w^2=h has Milnor 2 at 0: A_2 (k_p=2)')
for m in (3, 4, 5):
    S.eval('poly Xm = w^%d - imap(P,h);' % m)
    check(Integer(S.eval('milnor(Xm);')) == 2*(m-1), 'w^%d=h: Brieskorn (2,3,%d) Milnor %d' % (m, m, 2*(m-1)))
# 3. injectivity of nu: divided differences have only the diagonal cusp point (0,0)
S.eval('ring T=0,(s,t),dp;')
S.eval('poly Us=s^6+2*s^5+s^4+s^2; poly Vs=Us+s^3+s^2;')
S.eval('poly Ut=subst(Us,s,t); poly Vt=subst(Vs,s,t);')
S.eval('ideal Q = (Us-Ut)/(s-t), (Vs-Vt)/(s-t);')
S.eval('ideal RQ = radical(Q);')
check(S.eval('size(reduce(ideal(s,t), std(RQ)));') == '0' and
      S.eval('size(reduce(RQ, std(ideal(s,t))));') == '0', 'nu injective (only s=t=0 cusp)')

# 4. model curves  C_c: w^m = h(L_c(y)),  L_c: a u + b v = c parametrised by y.
# (a) char 0: factor disc_y h(L_c(y)) (implicit equation, not the parametrisation);
#     Teissier: ord_c disc = sum_y (mu_y + i_y - 1): a simple tangency gives 1, the line
#     through the A_2 cusp transverse to its tangent gives 2 + 2 - 1 = 3.
# (b) char 0: Singular genus() drop at the rational special value c = 0.
# (c) char p: Singular genus() drop at the roots c0 in F_p of the irrational factor,
#     for primes of good reduction (corroboration by reduction, stated as such).
LINES = {'u': ('c', 'y'), 'v': ('y', 'c'), 'w=u+2v': ('c-2*y', 'y')}
def genus_model(m, line, cval, char=0):
    lu, lv = line
    S.eval('ring M=%d,(w,y),dp;' % char)
    S.eval('poly c = %s;' % cval)
    S.eval('map F = P, %s, %s;' % (lu, lv))
    S.eval('poly hh = F(h);')
    S.eval('ideal I = w^%d - hh;' % m)
    return Integer(S.eval('genus(I);'))

Rc.<c> = QQ[]
for rec in pred:
    m = rec['m']
    for name, line in LINES.items():
        d = rec['dirs'][name]
        S.eval('ring D=0,(c,y),dp; short=0;')
        S.eval('map F = P, %s, %s;' % line)
        S.eval('poly hh = F(h);')
        S.eval('poly dsc = resultant(hh, diff(hh,y), y);')
        dsc = Rc(S.eval('print(subst(dsc,y,0));').replace('^', '**').replace('\n', ''))
        fac = dsc.factor()
        lin = [(f, e) for f, e in fac if f.degree() == 1]
        big = [(f, e) for f, e in fac if f.degree() > 1]
        check(lin == [(c, 3)] and len(big) == 1 and big[0][1] == 1 and big[0][0].degree() == 4,
              'm=%d %s: disc = const * c^3 * (irreducible quartic)^1' % (m, name))
        quart = big[0][0]
        # predicted critical-value quartic must agree up to scalar
        pq = [r for r in d['rows'] if r['num_values'] == 4][0]
        # the critical-value polynomial of the parametrisation (prediction side) must be
        # the irrational discriminant factor up to a scalar
        pv = Rc(pq['value_poly'].replace('t', 'c'))
        check(pv.monic() == quart.monic(), 'm=%d %s: critical values of W o nu = roots of disc factor'
              % (m, name))
        g_gen = genus_model(m, line, '7/5')
        g0 = genus_model(m, line, '0')
        pred0 = [r['drop_per_value'] for r in d['rows'] if r['num_values'] == 1][0]
        check(g_gen - g0 == pred0, 'm=%d %s: char 0 genus drop at c=0 is %d (pred %d)'
              % (m, name, g_gen - g0, pred0))
        pred4 = pq['drop_per_value']
        tested = 0
        for p in primes(1009, 3000):
            if (quart.leading_coefficient() * quart.discriminant() * dsc.leading_coefficient()) % p == 0:
                continue
            roots = quart.change_ring(GF(p)).roots()
            if not roots:
                continue
            ggp = genus_model(m, line, '7', char=p)
            for r0, _ in roots:
                gcp = genus_model(m, line, str(r0), char=p)
                check(ggp - gcp == pred4, 'm=%d %s: F_%d genus drop at root %s is %d (pred %d)'
                      % (m, name, p, r0, ggp - gcp, pred4))
            tested += 1
            if tested == 2:
                break
print('ALL OK' if ok else 'FAIL')
