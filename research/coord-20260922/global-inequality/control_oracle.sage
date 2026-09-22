# ORACLE side of the numerical control (proof.md, Section 6).
# Independent of control_predict.py: it never uses the formula G = r - d + e(m-1),
# critical points of W o nu, or gcd(m,e).  It works with the implicit equation h of S
# (Singular elimination), Singular milnor() in local ordering, Singular genus() of the
# model curves {w^m = h|_{L_c}} over Q or over a number field, and Singular primdec.
# Reads control_predict.json and compares the per-value genus drops.
import json
S = singular
S.lib('normal.lib'); S.lib('sing.lib'); S.lib('primdec.lib'); S.lib('elim.lib')
pred = json.load(open('control_predict.json'))
ok = True
def check(flag, msg):
    global ok
    print(('ok   ' if flag else 'FAIL ') + msg); ok = ok and bool(flag)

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

# 4. model curves  C_c: w^m = h(L_c(y)),  L_c: a u + b v = c parametrised by y
LINES = {'u': ('c', 'y'), 'v': ('y', 'c'), 'w=u+2v': ('c-2*y', 'y')}
def genus_model(m, line, cval):
    lu, lv = line
    S.eval('ring M=0,(w,y),dp;')
    S.eval('poly c = %s;' % cval)
    S.eval('map F = P, %s, %s;' % (lu, lv))
    S.eval('poly hh = F(h);')
    S.eval('ideal I = w^%d - hh;' % m)
    return Integer(S.eval('genus(I);'))

def delta_model(m, line, fac):
    # total delta invariant (over all geometric points) of the affine model curves
    # w^m = h(L_c(y)) for c running over the roots of the irreducible factor fac(c)
    lu, lv = line
    S.eval('ring M3=0,(c,w,y),dp;')
    S.eval('map F = P, %s, %s;' % (lu, lv))
    S.eval('ideal I = w^%d - F(h), %s;' % (m, fac))
    S.eval('list nor = normal(I, "withDelta");')
    return Integer(S.eval('nor[3][2];'))

for rec in pred:
    m = rec['m']
    for name, line in LINES.items():
        d = rec['dirs'][name]
        # special values: factor the discriminant of h|_{L_c} in y, as a polynomial in c
        S.eval('ring D=0,(c,y),dp;')
        S.eval('map F = P, %s, %s;' % line)
        S.eval('poly hh = F(h);')
        S.eval('poly dsc = resultant(hh, diff(hh,y), y);')
        S.eval('list fl = factorize(dsc);')
        nf = Integer(S.eval('size(fl[1]);'))
        facs = []
        for i in range(2, nf + 1):
            facs.append((S.eval('print(fl[1][%d]);' % i).replace('\n', ''),
                         Integer(S.eval('deg(fl[1][%d]);' % i)),
                         Integer(S.eval('fl[2][%d];' % i))))
        g_gen = genus_model(m, line, '7/5')
        check(delta_model(m, line, 'c-7/5') == 0, 'm=%d %s: generic model curve affine-smooth' % (m, name))
        drops = []
        for f, dg, mult in facs:
            dl = delta_model(m, line, f)          # sum over the dg conjugate values
            if dg == 1:                           # rational value: cross-check with genus()
                root = QQ['c'](f.replace('^', '**')).roots()[0][0]
                check(g_gen - genus_model(m, line, str(root)) == dl,
                      'm=%d %s: genus drop = delta at c=%s' % (m, name, root))
            check(dl % dg == 0, 'Galois-equal split of delta over the factor %s' % f)
            drops.append((dg, mult, dl // dg))
        # prediction: one row per irreducible factor, G/2 per value
        pred_drops = sorted((r['num_values'], r['drop_per_value']) for r in d['rows'])
        orac_drops = sorted((dg, dr) for (dg, mult, dr) in drops if dr != 0)
        check(pred_drops == orac_drops,
              'm=%d %s: model-curve drops %s vs predicted %s' % (m, name, orac_drops, pred_drops))
print('ALL OK' if ok else 'FAIL')
