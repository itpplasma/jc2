import sympy as sp
t,s,X,Y=sp.symbols('t s X Y')
curves={'A':(t**4-2*t**2+t,t**3-t),'B':(t**5-t,t**3-2*t),'C':(t**5-t,t**4+t),'G':(t**4+t**2,t**3-t)}
imp={}
for k,(P,Q) in curves.items():
    dp=sp.cancel((P.subs(t,s)-P)/(s-t)); dq=sp.cancel((Q.subs(t,s)-Q)/(s-t))
    g=sp.gcd(sp.Poly(dp,s,domain='QQ(t)'),sp.Poly(dq,s,domain='QQ(t)'))
    F=sp.factor_list(sp.resultant(X-P,Y-Q,t))
    imp[k]=sp.expand(F[1][0][0]) if len(F[1])==1 else None
    # singular points: pairs s!=t with same image (double points) count via resultant degree
    print(k,'gcd of difference quotients (birational iff 1):',g.as_expr(),'| implicit factors:',[(sp.Poly(f,X,Y).total_degree(),e) for f,e in F[1]])
for u,v in [('A','G'),('A','B'),('G','B'),('A','C'),('G','C')]:
    P1,Q1=curves[u]; F2=imp[v]
    h=sp.expand(F2.subs({X:P1,Y:Q1}))
    print(u,v,'deg_t F_v(eta_u(t)) =',sp.degree(h,t),' squarefree part deg =',sp.degree(sp.sqf_part(h),t))
