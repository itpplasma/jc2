# Independent exact census (sympy, parametric resultants; no implicit ideals, no Singular).
# For each pair (i,j): R(t) = Res_u(p_i(t)-p_j(u), q_i(t)-q_j(u)); count distinct roots, check
# deg sqfree = rs = 6, tangents independent at every solution, no self-singular point of i or j on the other curve,
# and no pairwise point on the third curve (exact: gcd of resultants / exact rational self-singular points).
import sympy as sp, sys
t,u,x,y = sp.symbols('t u x y')
CONF = {
 'u3':  [(t**2, t**3+t**2), (2*t**2-1, t**3+t**2-t+2), (3*t**2+1, t**3+2*t**2-1)],
 'u3b': [(t**2, t**3+t**2), (2*t**2-1, t**3-2*t**2-t-1), (-3*t**2+2, t**3+t**2+3)],
}
def implicit(p,q):  # own implicitization via resultant in t (sympy)
    f = sp.Poly(sp.resultant(p-x, q-y, t), x, y); return sp.expand(f.as_expr()/f.LC())
def selfsing(p,q):
    pts=set()
    # cusps: p'=q'=0
    for r in sp.solve([sp.diff(p,t), sp.diff(q,t)], t, dict=True): pts.add((p.subs(t,r[t]), q.subs(t,r[t])))
    # nodes: p(t)=p(u), q(t)=q(u), t!=u
    a = sp.cancel((p-p.subs(t,u))/(t-u)); b = sp.cancel((q-q.subs(t,u))/(t-u))
    for r in sp.solve([a,b],[t,u],dict=True):
        if sp.simplify(r[t]-r[u])!=0: pts.add((sp.simplify(p.subs(t,r[t])), sp.simplify(q.subs(t,r[t]))))
    return pts
for kind in sys.argv[1:]:
    cs = CONF[kind]; fs=[implicit(p,q) for p,q in cs]
    print('==', kind)
    for (p,q) in cs:
        r,s = sp.degree(p,t), sp.degree(q,t); print('type',(r,s),'kappa', sp.Poly(q,t).LC()**r/sp.Poly(p,t).LC()**s, 'selfsing', selfsing(p,q))
    for i in range(3):
        for j in range(i+1,3):
            (pi,qi),(pj,qj) = cs[i],cs[j]
            R = sp.Poly(sp.resultant(pi-pj.subs(t,u), qi-qj.subs(t,u), u), t)
            sq = sp.Poly(sp.quo(R.as_expr(), sp.gcd(R.as_expr(), sp.diff(R.as_expr(),t))), t)
            k = [l for l in range(3) if l not in (i,j)][0]
            # third curve through a pairwise point  <=>  gcd(R(t), f_k(p_i(t),q_i(t))) nontrivial
            g3 = sp.gcd(R.as_expr(), sp.expand(fs[k].subs({x:pi,y:qi})))
            # self-sing of i on curve j, self-sing of j on curve i
            ssi = [fs[j].subs({x:P[0],y:P[1]}) for P in selfsing(pi,qi)]
            ssj = [fs[i].subs({x:P[0],y:P[1]}) for P in selfsing(pj,qj)]
            # transversality: for each root t0, the u-solutions; use numerics at 40 digits for the tangent det
            roots = sp.Poly(sq, t).nroots(n=40)
            dets=[]
            for t0 in roots:
                X0 = complex(pi.subs(t,t0))
                us = sp.Poly(pj.subs(t,u)-pi.subs(t,t0), u).nroots(n=40)
                u0 = min(us, key=lambda uu: abs(complex(qj.subs(t,uu)-qi.subs(t,t0))))
                d = complex(sp.diff(pi,t).subs(t,t0)*sp.diff(qj,t).subs(t,u0) - sp.diff(qi,t).subs(t,t0)*sp.diff(pj,t).subs(t,u0))
                dets.append(abs(d))
            print('pair',i+1,j+1,'deg R',R.degree(),'deg sqfree',sq.degree(),'min|tangent det| %.3g'%min(dets),
                  'third-curve gcd deg', sp.Poly(g3,t).degree(), 'selfsing on other:', [sp.simplify(v)!=0 for v in ssi+ssj])
