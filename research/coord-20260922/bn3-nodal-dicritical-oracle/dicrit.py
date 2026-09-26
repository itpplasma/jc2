import sympy as sp
f,u,s,x,y,t = sp.symbols('f u s x y t')
eta = sp.Rational(1,1)  # fix eta=1 for concreteness

maps = {
 'M1_d3': (u**2+f,            u**3+eta*u),
 'M2_d4': (u**2+f*u,          u**3+eta*u+f**2),
 'M3_d5': (u**2+f**2,         u**3+eta*u+f*u**2),
 'M4_d6': (u**2+f*u**2,       u**3+eta*u+f**2*u),
}

for name,(P,Q) in maps.items():
    P=sp.expand(P); Q=sp.expand(Q)
    dP=sp.total_degree(sp.Poly(P,f,u))
    dQ=sp.total_degree(sp.Poly(Q,f,u))
    J=sp.expand(sp.diff(P,f)*sp.diff(Q,u)-sp.diff(P,u)*sp.diff(Q,f))
    # leading (top total-degree) homogeneous parts
    def leadform(poly,deg,f,u):
        pl=sp.Poly(poly,f,u)
        terms=[c*f**i*u**j for (i,j),c in pl.terms() if i+j==deg]
        return sp.expand(sum(terms))
    Ptop=leadform(P,dP,f,u)
    Qtop=leadform(Q,dQ,f,u)
    # restriction check
    restr_ok = (sp.expand(P.subs(f,0))==u**2) and (sp.expand(Q.subs(f,0))==u**3+eta*u)
    # generic map degree: resultant of P-x, Q-y wrt one variable then count roots for generic x,y numerically? 
    # Instead compute degree via resultant elimination symbolically in x,y then evaluate at random pt.
    R = sp.resultant(sp.Poly(P-x,f), sp.Poly(Q-y,f), f)  # eliminate f -> poly in u,x,y
    Ru = sp.Poly(R, u)
    print(f"=== {name} ===  P={P}  Q={Q}")
    print(" restriction ok:", restr_ok, " deg P,Q:",dP,dQ," J=",J)
    print(" leading forms: Ptop=",Ptop," Qtop=",Qtop," gcd(Ptop,Qtop)=",sp.gcd(Ptop,Qtop))
    print(" elim-f resultant degree in u (upper bound generic fibre count):", Ru.degree())
