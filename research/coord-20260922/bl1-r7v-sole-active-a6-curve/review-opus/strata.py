# Opus reviewer: direct double-point solve for W_b at b=2,-2,5/2,0 (no e1 symmetrization).
import sympy as sp
s,t=sp.symbols('s t')
for b in (sp.Integer(2),sp.Integer(-2),sp.Rational(5,2),sp.Integer(0)):
    x=lambda u:u**3-3*u; q=lambda u:u**5+b*u**4-2*b*u**2-5*u
    f1=sp.cancel((x(s)-x(t))/(s-t)); f2=sp.cancel((q(s)-q(t))/(s-t))
    G=sp.groebner([f1,f2],s,t,order='lex')
    pol=sp.factor(G.exprs[-1])
    sols=sp.solve([f1,f2],[s,t],dict=True)
    real=sorted({(sp.nsimplify(d[s]),sp.nsimplify(d[t])) for d in sols},key=str)
    print("b=",b," elim poly in t:",pol)
    print("   parameter pairs (s,t) with eta(s)=eta(t):",real[:8])
