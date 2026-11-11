# class of h*j dr^dv in H^2(Y): residue functional on monomials r^a v^c, tested on the local (power series in r) Keller solution
import sympy as sp
r,v,x,e,b1,b2=sp.symbols('r v x e b1 b2')
N=7   # truncation order in r
def psi(A,B):
    k=B-2*A-2
    if k<0: return sp.Integer(0)
    pol=sp.expand((e**2+e-x**2)**A*(4*e**2+3*e-2*x**2))
    return sp.expand(x**(B-4*A-4)*pol.coeff(e,k))
def lam_mon(a,c):
    return psi(a+1,c+5)/(c+5)+psi(a,c+3)/(c+3)-psi(a,c+1)/(c+1)
def lam(h):
    h=sp.expand(h); P=sp.Poly(h,r,v); tot=0
    for (a,c),co in P.terms():
        if c>=2*a-1: tot+=co*lam_mon(a,c)
    return sp.simplify(sp.expand(tot))
def trunc(f): 
    f=sp.expand(f); return sum(f.coeff(r,i)*r**i for i in range(N+1))
print('lam(1)',lam(1),' lam(r v)',lam(r*v),' lam(r v^2)',lam(r*v**2),' lam(r v^3+v)',lam(r*v**3+v))
def local_solution(beta):
    # power series U,V with (I) UV = 1-beta^2-r beta^4, (II) 2rU'-U+3rV+6r beta^2+1=0
    us=sp.symbols('u1:%d'%(N+1)); U=1+sum(us[i-1]*r**i for i in range(1,N+1))
    rhs=sp.expand(1-beta**2-r*beta**4)
    sol={}
    for m in range(1,N+1):
        Um=U.subs(sol)
        V=trunc(sp.series(rhs/Um,r,0,N+1).removeO())
        eq=sp.expand(2*r*sp.diff(Um,r)-Um+3*r*V+6*r*beta**2+1).coeff(r,m)
        s=sp.solve(eq,us[m-1])[0]; sol[us[m-1]]=sp.simplify(s)
    U=sp.expand(U.subs(sol)); V=trunc(sp.series(rhs/U,r,0,N+1).removeO())
    return U,sp.expand(V)
for beta in [b1*r, b1*r+b2*r**2]:
    U,V=local_solution(beta)
    a=1; b=1
    C0=-b*sp.integrate(V,r)
    mp=sp.expand(2*a*beta/(b*r)); m=sp.integrate(mp,r)
    A2=sp.expand(b*r*m)
    alp=sp.integrate(sp.expand(a*beta*(2*r*beta**2+1)/r-mp*C0),r)
    A0=trunc(alp+m*C0)
    w=v+beta
    P=trunc(a*r*w**3+A2*w**2+a*U*w+A0); Q=trunc(b*r*w**2+C0)
    j=r*v**4+v**2-1
    J=sp.expand(sp.diff(P,r)*sp.diff(Q,v)-sp.diff(P,v)*sp.diff(Q,r))
    chk=sp.expand(J+a*b*j); low=sum(chk.coeff(r,i)*r**i for i in range(N-1))
    print('beta=',beta,' Jacobian +ab*j vanishes to order r^%d:'%(N-2), sp.simplify(low)==0, ' u1,u2=',U.coeff(r,1),U.coeff(r,2))
    for name,h in [('P',P),('Q',Q),('P*Q',P*Q),('Q^2',Q**2),('P^2',P**2),('P*Q^2',P*Q**2),('P^2*Q',P**2*Q),('P^3',P**3)]:
        print('   lam(%s) ='%name, sp.factor(lam(trunc(h))))
