# A linear functional that vanishes on all Jacobians J_{x,y}(P,Q) of pairs in Wright's ring
#     W(a1,a2) = C[y, xy, x^2 y + a1 x, x^3 y + a1 x^2 + a2 x],
# namely the residue along the complement curve (t = 1/x = 0, y = w t^3 - a1 t - a2 t^2) of a primitive
# of J dx^dy:   Lambda(sum c_ik x^i y^k) = sum c_ik/(k+1) * [t^(i+1)] (w t^3 - a1 t - a2 t^2)^(k+1).
# On j = x^4 y + mu3 x^3 + mu2 x^2 + mu1 x + mu0 with (a1,a2) = (mu3,mu2) it gives -(mu0 mu3 + mu1 mu2).
import sympy as sp, random
x,y,t,w,a1,a2=sp.symbols('x y t w a1 a2')
gens=[y, x*y, x**2*y+a1*x, x**3*y+a1*x**2+a2*x]
def Lam(Jp):
    P=sp.Poly(sp.expand(Jp),x,y); tot=0
    for (i,k),c in P.terms():
        e=sp.expand((w*t**3-a1*t-a2*t**2)**(k+1))
        tot+=c/(k+1)*e.coeff(t,i+1)
    return sp.expand(tot)
random.seed(1)
def rnd():
    T=sp.symbols('T0:4'); mons=[1]+list(T)+[T[i]*T[j] for i in range(4) for j in range(i,4)]+[T[0]*T[3]**2, T[2]**2*T[3], T[3]**3]
    f=sum(random.randint(-3,3)*m for m in mons)
    return sp.expand(f.subs(dict(zip(T,gens))))
ok=True
for trial in range(6):
    P,Q=rnd(),rnd()
    J=sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
    val=Lam(J); ok = ok and (val==0)
print('Lambda vanishes on Jacobians of 6 random pairs in W(a1,a2):',ok)
m0,m1,m2,m3=sp.symbols('mu0 mu1 mu2 mu3')
j=x**4*y+m3*x**3+m2*x**2+m1*x+m0
print('Lambda(j) with (a1,a2)=(mu3,mu2):', sp.factor(Lam(j).subs({a1:m3,a2:m2})))
print('Lambda(j), general (a1,a2):', sp.collect(Lam(j),w))
print('Lambda(1) =',Lam(sp.Integer(1)),'  (so J = const forces a1 = 0: Wright Theorem 3.3 / balanced exclusion)')
