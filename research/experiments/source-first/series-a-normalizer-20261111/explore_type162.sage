# Exploratory: type (d;(p,q)) = (1;(6,2)) on V_3 (HYPOTHESIS of scope-notes section 4), level m.
# Chart (x,y), A = C[y, xy, x^2 y, x^3 y - x]; Keller condition J_{x,y}(P,Q) = kap * j_c,
#   j_c = 1 - c0 x^2 (z-1) - c1 x^3 (z-1)^2,  z = x^2 y,  c1 = 1 (torus).
# Supports from the conjectured Newton polygons: P in hull{(0,0),(0,2),(2,6),(DA,0)}, Q in hull{(0,0),(1,2),(DB,0)},
# exponents (i,j) of y^i x^j; DA = 3m-1, DB = m.  Membership in A is imposed exactly (regularity along E).
import sys, time
m = int(sys.argv[1]); DA=3*m-1; DB=m
def suppP():
    return [(i,j) for j in range(0,7) for i in range(0,DA+1) if j<=2*i+2 and 6*(i-2)<=(DA-2)*(6-j) and (i,j)!=(0,0)]
def suppQ():
    return [(i,j) for j in range(0,3) for i in range(0,DB+1) if j<=2*i and 2*(i-1)<=(DB-1)*(2-j) and (i,j)!=(0,0)]
SP=suppP(); SQ=suppQ()
names=['p_%d_%d'%e for e in SP]+['q_%d_%d'%e for e in SQ]+['c0','kap','kinv']
S=PolynomialRing(QQ,names,order='degrevlex'); g=S.gens_dict()
T.<x,y,t,w>=PolynomialRing(S,4)
P=sum(g['p_%d_%d'%e]*y^e[0]*x^e[1] for e in SP); Q=sum(g['q_%d_%d'%e]*y^e[0]*x^e[1] for e in SQ)
z=x^2*y
jc=1-g['c0']*x^2*(z-1)-x^3*(z-1)^2
J=P.derivative(x)*Q.derivative(y)-P.derivative(y)*Q.derivative(x)-g['kap']*jc
eqs=list(J.coefficients())
# membership: f(1/t, t^2 + w t^3) has no negative powers of t.  Multiply by t^N and require low coefficients vanish.
def memb(f):
    N=max(e[0] for e in f.exponents())   # max x-degree; exponents are (x,y,t,w)
    F=sum(c*(t^2+w*t^3)^e[1]*t^(N-e[0]) for c,e in zip(f.coefficients(),f.exponents()))
    out=[]
    for c,e in zip(F.coefficients(),F.exponents()):
        if e[2]<N: out.append(c)
    return out

# --- main run: the conjectured Keller system
for label,extra in (('with membership',memb(P)+memb(Q)),('without membership',[])):
    E=list(J.coefficients())+extra+[g['kap']*g['kinv']-1, g['p_2_6']-1, g['q_1_2']-1]
    I=S.ideal(E); G=I.groebner_basis('libsingular:slimgb')
    print('m=%d (degrees (%d,%d), mu=%d), %s: %d unknowns, %d equations; unit ideal: %s'%(m,28*DA,28*DB,6*m,label,len(names),len(E),G==[S(1)]))
# --- control: plant a random pair on the same supports and ask for its Jacobian instead of kap*j_c
import random; random.seed(int(7))
P0=sum(int(random.randint(int(1),int(5)))*y^e[0]*x^e[1] for e in SP); Q0=sum(int(random.randint(int(1),int(5)))*y^e[0]*x^e[1] for e in SQ)
J0=P0.derivative(x)*Q0.derivative(y)-P0.derivative(y)*Q0.derivative(x)
Jc=P.derivative(x)*Q.derivative(y)-P.derivative(y)*Q.derivative(x)-J0
Ic=S.ideal(list(Jc.coefficients()))
Gc=Ic.groebner_basis('libsingular:slimgb')
print('control (planted pair, same supports): unit ideal: %s (must be False)'%(Gc==[S(1)]))
