# Exact checks for the reflection model Y (proof.md s.3). Two oracles:
# (A) Groebner: I = relations of Phi=(b,p,q,r); each chart is iso onto V(I)[1/h].
# (B) Pointwise: random rational points in the three charts, gluing, tau, Jacobian rank.
import sympy as sp, random, sys
b,t,s,w,B,P,Q,R,H = sp.symbols('b t s w B P Q R H')
half = sp.Rational(1,2)
fails = 0
def ok(name, cond):
    global fails
    print(('PASS ' if cond else 'FAIL ') + name); fails += (not cond)
# chart X: (b,t); chart X1: t = -s + 1/b^2; chart XM: t = 1/(2b^2) + b w
p_t = b**2*t
q_t = t*(p_t-1)*(p_t-half)
r_t = b*t**2*(p_t-1)**2*(p_t-half)
subs1 = {t: -s + 1/b**2}; subsM = {t: half/b**2 + b*w}
for name, sub, var in [('X1', subs1, s), ('XM', subsM, w)]:
    for f, fn in [(p_t,'p'),(q_t,'q'),(r_t,'r')]:
        e = sp.factor(sp.together(f.subs(sub)))
        num, den = sp.fraction(e)
        ok(f'{fn} regular on {name}', sp.Poly(den, b, var).is_monomial and sp.Poly(den,b,var).total_degree()==0)
# (A) elimination ideal
G = sp.groebner([B-b, P-p_t, Q-q_t, R-r_t], b, t, B, P, Q, R, order='lex')
I = [g for g in G.exprs if not g.has(b) and not g.has(t)]
print('I generators:', len(I), [sp.Poly(g,B,P,Q,R).total_degree() for g in I])
h0 = (P-1)*(2*P-1); h1 = P*(2*P-1); hM = P*(P-1)
charts = [('X', h0, Q/((P-1)*(P-half)), {t: None}),
          ('X1', h1, -Q/(P*(P-half)), None), ('XM', hM, R/(P**2*(P-1)**2), None)]
param = {'X': (p_t,q_t,r_t,t), 'X1': tuple(sp.together(f.subs(subs1)) for f in (p_t,q_t,r_t))+(s,),
         'XM': tuple(sp.together(f.subs(subsM)) for f in (p_t,q_t,r_t))+(w,)}
for name, h, coord, _ in charts:
    GH = sp.groebner(I + [H*h-1], H, B, P, Q, R, order='grevlex')
    pf, qf, rf, v = param[name]
    T = sp.expand(coord*h*H)  # coordinate as polynomial: coord = coord*h*H mod H*h-1
    T = sp.expand(sp.cancel(coord*h))*H
    back = [P - pf.subs({b:B, v:T}), Q - qf.subs({b:B, v:T}), R - rf.subs({b:B, v:T})]
    good = True
    for e in back:
        e = sp.together(e); num, den = sp.fraction(e)
        # den is a power of B only if pf etc have b-denominators; clear it
        good &= (GH.reduce(sp.expand(num))[1] == 0)
    ok(f'chart {name} -> V(I)[1/h] -> chart is identity (Groebner)', good)
# tau acts on A4 as (b,p,q,r)->(-b,1-p,-q,r): preserves I
tauI = [sp.expand(g.subs({B:-B, P:1-P, Q:-Q}, simultaneous=True)) for g in I]
ok('tau linear map preserves I', all(G2 == 0 for G2 in [sp.groebner(I, B,P,Q,R, order='grevlex').reduce(g)[1] for g in tauI]))
# covering: h0,h1,hM have no common zero
ok('D(h0),D(h1),D(hM) cover', sp.groebner([h0,h1,hM], P).exprs == [1])
# (B) pointwise oracle
random.seed(1)
def Phi(name, bb, vv):
    pf,qf,rf,v = param[name]
    return [bb] + [sp.cancel(f.subs({b:bb, v:vv})) for f in (pf,qf,rf)]
good = True
for _ in range(20):
    bb = sp.Rational(random.randint(1,40), random.randint(1,40))*random.choice([1,-1]); tt = sp.Rational(random.randint(-50,50), random.randint(1,30))
    ptX = Phi('X', bb, tt)
    ss = -tt + 1/bb**2; ww = (tt - half/bb**2)/bb
    good &= ptX == Phi('X1', bb, ss) == Phi('XM', bb, ww)
    # tau on X: (b,t)->(-b, -t+1/b^2); on A4: (-b,1-p,-q,r)
    tX = Phi('X', -bb, -tt + 1/bb**2)
    good &= tX == [-ptX[0], 1-ptX[1], -ptX[2], ptX[3]]
    good &= all(g.subs(dict(zip((B,P,Q,R), ptX))) == 0 for g in I)
ok('gluing, tau and I at 20 rational points', good)
# fibre b=0 in each chart and Jacobian rank 2 there (immersion), fixed line in XM
for name in ['X','X1','XM']:
    pf,qf,rf,v = param[name]
    vals = [sp.simplify(f.subs(b,0)) for f in (pf,qf,rf)]
    J = sp.Matrix([[sp.diff(f, b), sp.diff(f, v)] for f in (b,pf,qf,rf)]).subs(b,0)
    ok(f'{name}: fibre b=0 image {vals}, Jacobian rank 2', J.rank()==2)
# omega_0 = db^dt : tau^* omega_0 = omega_0, and in XM chart omega_0 = b db^dw (e=2)
tb, tt_ = -b, -t + 1/b**2
jac_tau = sp.simplify(sp.diff(tb,b)*sp.diff(tt_,t) - sp.diff(tb,t)*sp.diff(tt_,b))
ok('tau^* (db^dt) = db^dt', jac_tau == 1)
ok('db^dt = b db^dw on XM (vanishing order 1 on M, e=2)', sp.simplify(sp.diff(subsM[t], w)) == b)
ok('db^dt = -db^ds on X1 (no zero on A_1)', sp.simplify(sp.diff(subs1[t], s)) == -1)
print('ALL PASS' if fails == 0 else f'{fails} FAIL'); sys.exit(1 if fails else 0)
