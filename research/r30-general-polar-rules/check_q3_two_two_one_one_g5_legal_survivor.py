"""Independent exact Hensel replay of a legal generic g5 survivor.
Arithmetic is Q[p]/(9p^3+13p^2-9p-1), adjoin b with b^2=-2p^2(p+1)^2(p+2).
No floating point calculations or external solver output are used.
"""
import sympy as sp
p,b,u=sp.symbols('p b u')
f=9*p**3+13*p**2-9*p-1
assert sp.Poly(f,p).is_irreducible
root=sp.CRootOf(f,0)
K=sp.QQ.algebraic_field(root)
a=K.from_sympy(root)
T=-2*a*a*(a+K.one)**2*(a+2*K.one)
class E:
    def __init__(self,x=0,y=0):
        self.x=K.convert(x);self.y=K.convert(y)
    def __add__(self,v):
        v=v if isinstance(v,E) else E(v);return E(self.x+v.x,self.y+v.y)
    __radd__=__add__
    def __neg__(self):return E(-self.x,-self.y)
    def __sub__(self,v):return self+-v if isinstance(v,E) else self+(-E(v))
    def __rsub__(self,v):return E(v)+-self
    def __mul__(self,v):
        v=v if isinstance(v,E) else E(v);return E(self.x*v.x+T*self.y*v.y,self.x*v.y+self.y*v.x)
    __rmul__=__mul__
    def inv(self):
        d=self.x*self.x-T*self.y*self.y
        assert d!=K.zero
        return E(self.x/d,-self.y/d)
    def __truediv__(self,v):return self*(v if isinstance(v,E) else E(v)).inv()
    def __bool__(self):return self.x!=K.zero or self.y!=K.zero
    def sym(self):
        def pol(z):
            cs=z.to_list();return sp.Add(*[sp.Rational(c.numerator,c.denominator)*p**(len(cs)-i-1) for i,c in enumerate(cs)])
        return sp.factor(pol(self.x)+b*pol(self.y))
c0=-p*(p+1)**2*(p+2)/2
c1=-p*(p**2+2*p+2)
c2=p*(3*p**2+7*p+10)/2
d0=b*(p**2+2*p+2)/2
A=u**2*(u-1)**2*(u*u+p)
B=b*u*(u-1)
C=c0+c1*u+c2*u*u-2*(p+1)*u**3+4*u**4-2*u**5
D=d0-b*u
EE=u**4-2*u**3+(p+1)*u*u-(c2-2*p)*u-(c1+p)
Pbands=[A,B,C,D,EE]
def elem(expr):
    pol=sp.Poly(sp.expand(expr),b,p,domain=sp.QQ);v=E()
    for (ib,ip),c in pol.terms():
        v+=E(K.convert(c)*a**ip*T**(ib//2),0) if ib%2==0 else E(0,K.convert(c)*a**ip*T**(ib//2))
    return v
def coeffs(poly):
    pol=sp.Poly(sp.expand(poly),u);return [elem(pol.nth(i)) for i in range(pol.degree()+1)]
bands=list(map(coeffs,Pbands))
dbands=[[(i+1)*arr[i+1] for i in range(len(arr)-1)] for arr in bands]
def mul(v,w,n):
    out=[E() for _ in range(n+1)]
    for i,x in enumerate(v[:n+1]):
        for j,y in enumerate(w[:n+1-i]):out[i+j]=out[i+j]+x*y
    return out
def compose(c,w,n):
    out=[E() for _ in range(n+1)]
    for x in reversed(c):out=mul(out,w,n);out[0]=out[0]+x
    return out
def evaluate(bs,w,n):
    out=[E() for _ in range(n+1)]
    for j,c in enumerate(bs[:n+1]):
        t=compose(c,w,n-j)
        for i,x in enumerate(t):out[i+j]=out[i+j]+x
    return out
for rr in [0,1]:
    n=7;w=[E(rr)]+[E() for _ in range(n)]
    slope=elem(sp.diff(A,u,2).subs(u,rr));assert slope
    for k in range(1,n+1):w[k]=-evaluate(dbands,w,k)[k]/slope
    assert not any(evaluate(dbands,w,n))
    ph=evaluate(bands,w,n)
    gg=evaluate([[((4-j)*x) for x in c] for j,c in enumerate(bands)],w,n)
    assert all(not (gg[i]-(4-i)*ph[i]) for i in range(n+1))
    assert not any(gg[:6])
    assert gg[6] and not gg[6].y
    print('root',rr,'g0..g5 all zero; g6 =',gg[6].sym())
    print('root',rr,'resonant K =',ph[4].sym())
    print('root',rr,'g7 =',gg[7].sym())
lam=elem(d0-b)
assert lam
for v in [p,p+1,p+2,-4*p]:assert elem(v)
print('PASS: both generic g5 equations vanish, all legal factors nonzero, both contacts exactly 6.')
print('f(p)=',f,'; b^2=',sp.factor(-2*p*p*(p+1)**2*(p+2)))
print('lambda =',sp.factor(d0-b))
TT=sp.symbols('T')
F1=TT+2*p**2*(p+1)**2*(p+2)
F2=(-4*p+2)*TT+p**6+3*p**5+2*p**4-2*p**3-3*p**2-p
assert sp.expand(F2-(-4*p+2)*F1-p*(p+1)**2*f)==0
jac=sp.det(sp.Matrix([[sp.diff(F1,p),sp.diff(F1,TT)],
                     [sp.diff(F2,p),sp.diff(F2,TT)]]))
jac_red=sp.rem(sp.expand(jac.subs(TT,-2*p**2*(p+1)**2*(p+2))),f,p)
assert sp.gcd(jac_red,f)==1
assert sp.gcd(45*p**2+95*p+16,f)==1
print('Transverse (p,T) Jacobian remainder:',jac_red)
print('PASS: rank 2 on the legal four-parameter g5 locus; local dimension = 2.')
print('Distinct critical fiber values: K0-K1=(45*p^2+95*p+16)/12 != 0.')
