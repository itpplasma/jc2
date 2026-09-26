import sympy as s
f,u,t,l,z,v=s.symbols('f u t l z v')
H=f**3*u
T=f**4*u-l*f
jac=lambda a,b,x=f,y=u:s.expand(s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x))
for r,expected in [(2,3),(3,5)]:
    exps=[(a,b) for b in range(r+1) for a in range(3*b+r+1) if 4*a-19*b>=-3*r]
    cs=s.symbols('c:'+str(len(exps)))
    expr=s.expand(sum(c*f**a*(f**-3*(l+t/f))**b for c,(a,b) in zip(cs,exps)))
    eqs=[]
    for j in range(1,r+1):
        eqs.extend(s.Poly(expr.coeff(f,j),t).all_coeffs())
    matrix,_=s.linear_eq_to_matrix(eqs,cs)
    dim=len(exps)-matrix.rank()
    assert dim==expected,(r,dim)
    generators=[1,T,T**2]+([T**3,H] if r==3 else [])
    for gen in generators:
        gp=s.Poly(gen,f,u)
        assert all(-a+3*b>=-r and 4*a-19*b>=-3*r for (a,b),c in gp.terms())
        assert all(term.as_powers_dict().get(f,0)<=0 for term in s.Add.make_args(s.expand(s.sympify(gen).subs(u,f**-3*(l+t/f)))))
    print('pole space',r,'support',len(exps),'dimension',dim)
assert s.expand(jac(T,H)-f**2*T)==0
assert jac(f,u)==1
assert jac(T**2,T**3)==0
assert s.expand(jac(T**2,T**3-3*T+H)-2*f**2*T**2)==0
assert jac(T**2,T**3-3*T+H).subs(f,0)==0
F=z**4*v; U=z**-19*v**-5
assert s.simplify(jac(F,U,z,v)+z**-16*v**-5)==0
assert s.simplify(jac(z**-6*v**-2,z**-9*v**-3,z,v))==0
print('PASS: original-plane Jacobians, retained-line oracle, independent chart differential')
