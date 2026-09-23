"""Fresh-reviewer oracle A (sympy, exact over Q): thinness values by Jacobians of explicit charts,
not by toric ray sums or the author's/bl1 scripts.
(A1) corner chart P=u^-2(A0(u)+u^7w^3), Q=u^-3 (A0 generic polynomial, A0(0)!=0): ord of det d(P,Q)/d(u,w)
     along w=0 (Mbar) and u=0 (E1); with JF=k const this gives a(Mbar), a(E1) directly.
(A2) twig adjunction a_prev+a_next = k_self*a (interior), a_nbr = k*a (leaf Mbar): solve for a(E2),a(E3),a(N) from
     the chart values; compare with NQ(i) a(N)=4-19, a(E3)=1-5 (independent input).
(A3) (V) on explicit parametrisations: phi_e(t,c)=(t^-2e, c t^-3e) realises e*v_c; psi(t,c)=(t^4 c, t^-19) realises v_N.
     Check v(h)=ord_t phi^*h on random h, and A(t=0)+ord_t Jac = e*A(target)."""
import random, sympy as sp
u,w,t,c,P,Q,f,U=sp.symbols('u w t c P Q f U')
R=random.Random(20260923); ok=True
# (A1)
A0=1+sum(sp.Rational(R.randint(-9,9),R.randint(1,9))*u**i for i in range(1,5))
Pc=u**-2*(A0+u**7*w**3); Qc=u**-3
J=sp.simplify(sp.diff(Pc,u)*sp.diff(Qc,w)-sp.diff(Pc,w)*sp.diff(Qc,u))
print("(A1) det d(P,Q)/d(u,w) =",sp.factor(J))
num,den=sp.fraction(sp.factor(J))
ow=sp.Poly(num,w).monoms()[-1][0]; ou=min(m[0] for m in sp.Poly(num,u,w).monoms())-sp.Poly(den,u).monoms()[-1][0]
aM,aE1=ow+1,ou+1   # k df^du = J du^dw, ord_D(du^dw)=0 on the chart => ord_D(df^du)=ord_D J = a(D)-1
print("(A1) a(Mbar) =",aM," a(E1) =",aE1); ok&=(aM,aE1)==(3,2)
# (A2) chain Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N ; K.E+E^2=-2 with K=sum (a-1)E  <=> sum_nbr a = kself*a
aE2,aE3,aN=sp.symbols('aE2 aE3 aN')
eqs=[sp.Eq(aM+aE2,1*aE1), sp.Eq(aE1+aE3,2*aE2), sp.Eq(aE2+aN,4*aE3)]
sol=sp.solve(eqs,[aE2,aE3,aN])
leaf=(aE1==1*aM-1)   # leaf with one neighbour: a_nbr = kself*a - 1 (Mbar meets only E1: M=Mbar-pt)
print("(A2) solved:",sol," Mbar leaf check a_E1 = 1*a_M - 1:",leaf)
ok&= bool(leaf) and sol[aN]==4-19 and sol[aE3]==1-5
ok&= sol[aN]==-15 and sol[aE3]==-4 and sol[aE2]==-1
twig=[aM,aE1,sol[aE2],sol[aE3],sol[aN]]; print("(A2) twig a =",twig," any == -5o (o>=1)?",[x for x in twig if x<0 and x%5==0])
# (A3)
def ordt(expr):  # order at t=0 of a Laurent polynomial in t with coefficients in Q(c)
    e=sp.expand(expr); return min(sp.Poly(sp.expand(e*t**400),t).monoms())[0]-400
for e in (1,2,3):
    phi={P:t**(-2*e),Q:c*t**(-3*e)}
    Jp=sp.expand(sp.diff(phi[P],t)*sp.diff(phi[Q],c)-sp.diff(phi[P],c)*sp.diff(phi[Q],t))
    lhs=1+ordt(Jp); print(f"(A3) e={e}: A(t=0)+ord Jac = {lhs}, e*a(v_c) with a(v_c)=-5: {-5*e}"); ok&= lhs==-5*e
    for _ in range(3):
        h=sum(R.randint(-5,5)*P**i*Q**j for i in range(5) for j in range(4))+ (P**3-Q**2)*R.randint(1,5)
        vv=ordt(h.subs(phi).subs(c,sp.Rational(R.randint(2,99),R.randint(2,99))))
        mono=min(-2*i-3*j for (i,j) in sp.Poly(h,P,Q).monoms())*e; ok&= vv==mono
psi={f:t**4*c,U:t**-19}
Jq=sp.expand(sp.diff(psi[f],t)*sp.diff(psi[U],c)-sp.diff(psi[f],c)*sp.diff(psi[U],t))
print("(A3) N: A(t=0)+ord Jac =",1+ordt(Jq)," (monomial (4,-19) a = -15)"); ok&= 1+ordt(Jq)==-15
print("ALL","PASS" if ok else "FAIL")
