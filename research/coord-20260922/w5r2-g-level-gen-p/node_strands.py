# Which t-strands form the real node of curve A at x_N ~ -2.2528, and is the carried strand j0
# (labels by Re y at x0, as in w4r2 oracle4) one of them?  Independent of oracle4's tracking code:
# node pair exact via resultant (sympy), strand identification by root continuation along the
# straight segment x0 -> x_N (mpmath polyroots, fine steps, nearest-neighbour matching).
import sympy as sp, mpmath as mp
s,t=sp.symbols('s t')
p=lambda z:3*z**4-4*z**3-12*z**2
q=lambda z:z**5-sp.Rational(5,2)*z**4-sp.Rational(10,3)*z**3+sp.Rational(5,2)*z**2
F=sp.cancel((p(s)-p(t))/(s-t)); G=sp.cancel((q(s)-q(t))/(s-t))
R=sp.Poly(sp.resultant(F,G,s),t)
pairs=[]
for tr in sp.Poly(R,t).nroots(n=30,maxsteps=200):
    xv=complex(p(tr))
    if abs(xv.imag)<1e-9 and abs(xv.real+2.2528)<1e-3: pairs.append(complex(tr))
print('node t-values at x_N:',[complex(round(z.real,6),round(z.imag,6)) for z in pairs])
xN=complex(p(sp.nsimplify(0))+0)  # placeholder
xN=complex(p(pairs[0]))
x0=mp.mpc(-3.5,0.5)
def roots(x): return mp.polyroots([3,-4,-12,0,-x],maxsteps=200,extraprec=60)
qq=lambda z:z**5-2.5*z**4-(10/3)*z**3+2.5*z**2
T=list(roots(x0)); T.sort(key=lambda z: mp.re(qq(z)))
print('labels 1..4 (by Re y at x0):',[complex(round(float(mp.re(z)),4),round(float(mp.im(z)),4)) for z in T])
N=4000; cur=T[:]
for k in range(1,N+1):
    x=x0+(mp.mpc(xN)-x0)*k/N; new=list(roots(x)); out=[]
    for z in cur:
        j=min(range(len(new)),key=lambda i:abs(new[i]-z)); out.append(new.pop(j))
    cur=out
print('continued to x_N:',[complex(round(float(mp.re(z)),4),round(float(mp.im(z)),4)) for z in cur])
lab=[i+1 for i,z in enumerate(cur) if min(abs(z-complex(w)) for w in pairs)<1e-6]
print('node strands (labels):',lab)
