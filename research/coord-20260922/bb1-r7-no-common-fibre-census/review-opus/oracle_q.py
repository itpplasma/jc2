# Exact oracle over Q: f=P+b*Q (or Q), exists a,t0,c with f-a=c(t-t0)^d  <=> f' = d*lc*(t-t0)^(d-1)
import sympy as sp
t,b,t0,a=sp.symbols('t b t0 a')
curves={'A':(t**4-2*t**2+t,t**3-t),'B':(t**5-t,t**3-2*t),'C':(t**5-t,t**4+t),'G':(t**4+t**2,t**3-t)}
for k,(P,Q) in curves.items():
    d=sp.degree(P,t); lc=sp.Poly(P,t).LC()
    # full system with free fibre value a: P+bQ - a - lc*(t-t0)^d == 0
    E=sp.Poly(sp.expand(P+b*Q-a-lc*(t-t0)**d),t).all_coeffs()
    G=sp.groebner([e for e in E if e!=0],a,b,t0,order='lex')
    # the author's a=0 system
    E0=sp.Poly(sp.expand(P+b*Q-lc*(t-t0)**d),t).all_coeffs()
    G0=sp.groebner([e for e in E0 if e!=0],b,t0,order='lex')
    # beta=oo: Q - a - lcQ (t-t0)^dQ
    dq=sp.degree(Q,t); lq=sp.Poly(Q,t).LC()
    EQ=sp.Poly(sp.expand(Q-a-lq*(t-t0)**dq),t).all_coeffs()
    GQ=sp.groebner([e for e in EQ if e!=0],a,t0,order='lex')
    print(k,'free-a finite:',list(G.exprs),'| a=0 finite:',list(G0.exprs),'| Q-branch:',list(GQ.exprs))
