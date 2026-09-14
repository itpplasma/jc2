#!/usr/bin/env python3
"""R5-3 exact residual miner; AUTHOR PROOF of construction, NOT of Res_j.

Base: itpplasma/jc2 c9b3a901048750c4a06e1f9a63c4aaafbd90d10f.
Inputs: corrected normalized GGV (9),(11) and the reviewed dictionary in
h2ii-family-resj-astra-20260914.md. Every free coefficient, including c=mu3,
is retained. Root arithmetic is Q[x]/(x^2-d*x/(2d-1)+d*(3d-1)/(12*(2d-1)^2));
this includes BOTH factors when the quadratic splits (no numerical roots).

PREDICTIONS, made before computation:
1. The descending recurrence has lambda-pivots with norm
   -3*((r-4*d)^2-12*d)/(4*d-3), and its target pivot squares to 3*d.
2. Exactly 2*d-3 equations remain; all omitted high and low coefficients
   of the ORIGINAL corrected GGV expression vanish identically.
3. The j=2,3 leading moments reproduce the review's exact oracle, and
   j=2 at x=1/5 reproduces the entire reviewed P1 after coordinate change.
4. Saved circuits expand to these full systems for every j=2,...,6.
   Circuits through j=30 are exact definitions, NOT numerical evidence
   for an all-j tail certificate. No prediction of such a certificate.

Default: polynomial identities at j<=6 against a separate implementation
of (9), direct moment expansions, and controls. Under 60s, enforced at 58s.
--tables --max-j 30 [--emit DIR]: construct the complete exact circuits and
hash them; no expanded high-j system, Groebner basis, msolve, or root sampling.
No repository imports. Only new worker files are written by the optional export.
"""
from __future__ import annotations
import sympy as S
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
from functools import lru_cache

class Quad:
    __slots__=('a','b','ctx')
    def __init__(self,a,b,ctx): self.a,self.b,self.ctx=a,b,ctx
    def __bool__(self): return bool(self.a) or bool(self.b)
    def __add__(self,o):
        if not isinstance(o,Quad): o=self.ctx(o)
        return Quad(self.a+o.a,self.b+o.b,self.ctx)
    __radd__=__add__
    def __neg__(self): return Quad(-self.a,-self.b,self.ctx)
    def __sub__(self,o): return self+(-o if isinstance(o,Quad) else -self.ctx(o))
    def __rsub__(self,o): return self.ctx(o)+(-self)
    def __mul__(self,o):
        if not isinstance(o,Quad):
            a=self.ctx.base(o)
            return Quad(self.a*a,self.b*a,self.ctx)
        if not self or not o: return self.ctx.zero
        bd=self.b*o.b
        return Quad(self.a*o.a+self.ctx.q*bd,self.a*o.b+self.b*o.a+self.ctx.p*bd,self.ctx)
    __rmul__=__mul__
    def __truediv__(self,o):
        if isinstance(o,Quad): return self*o.inv_scalar()
        return self*(QQ.one/QQ(o))
    def __pow__(self,n):
        if n<0: return self.inv_scalar()**(-n)
        ans=self.ctx.one; a=self
        while n:
            if n&1: ans=ans*a
            n//=2
            if n: a=a*a
        return ans
    def inv_scalar(self):
        # Coefficients must be constants in the free parameter ring.
        aa=self.ctx.scalar(self.a); bb=self.ctx.scalar(self.b)
        nm=aa*aa+self.ctx.p*aa*bb-self.ctx.q*bb*bb
        if not nm: raise ZeroDivisionError('nonunit in the full leading-root algebra')
        return self.ctx( (aa+self.ctx.p*bb)/nm, -bb/nm )
    def expr(self,L=None):
        L=L or S.Symbol('x')
        def ex(p): return p.as_expr() if hasattr(p,'as_expr') else S.sympify(p)
        return ex(self.a)+L*ex(self.b)
    def terms(self):
        return len(self.a)+len(self.b)

class Context:
    def __init__(self,d,free=True):
        self.d=d; self.k=QQ(6-8*d)
        self.p=QQ(d,2*d-1); self.q=-QQ(d*(3*d-1),12*(2*d-1)**2)
        self.names=[f'q{i}' for i in range(1,d-1)]+['c']
        self.R,*self.gens=ring(','.join(self.names),QQ)
        self.base=self.R
        self.zero=self(0); self.one=self(1)
        self.L=self(-QQ(3*(2*d+1),4*(4*d-3)),QQ(3*(2*d-1),4*d-3))
        self.vars=[self(v) for v in self.gens]
    def __call__(self,a=0,b=0):
        if isinstance(a,Quad): return a
        return Quad(self.base(a),self.base(b),self)
    def scalar(self,a):
        if a and (len(a)!=1 or any(next(iter(a)))): raise ValueError('nonconstant inverse')
        return a.get((0,)*self.R.ngens,QQ.zero)


def conv(a,b,N=None):
    z=a[0].ctx.zero
    if N is None:N=len(a)+len(b)-2
    out=[z]*(N+1)
    for i,u in enumerate(a):
        if not u or i>N: continue
        for j,v in enumerate(b[:N-i+1]):
            if v:out[i+j]=out[i+j]+u*v
    return out

def coefprod(a,b,r):
    z=a[0].ctx.zero
    if r<0:return z
    return sum((a[i]*b[r-i] for i in range(max(0,r-len(b)+1),min(r,len(a)-1)+1)),z)

def build(d, verify=False, ctx=None):
    C=ctx or Context(d); z,o,L=C.zero,C.one,C.L; c=C.vars[-1]
    B=[o]+C.vars[:-1]+[z,c]
    B2=conv(B,B); B3=conv(B2,B); B4=conv(B2,B2)
    A=[L]
    def get(v,r):return v[r] if 0<=r<len(v) else z
    def rest(r):
        return ((6-8*d+2*r)*coefprod(A,A,r)
                -3*coefprod(A,B2,r)+3*c*coefprod(A,B,r-d)
                +QQ(3,8)*get(B4,r)-QQ(3,4)*c*get(B3,r-d))
    for r in range(1,2*d-1):
        den=(12-16*d+4*r)*L-3
        A.append(-rest(r)/den)
    r=2*d-1
    den=(6-8*d)*L-QQ(3,2)
    b=-rest(r)/den
    A.extend([b,-c*c/4])
    a2=A[2*d-2]
    mu1=-c*a2/3; mu0=b*a2/3
    def err(r):
        return ((6-8*d+2*r)*coefprod(A,A,r)
                -3*coefprod(A,B2,r)+3*c*coefprod(A,B,r-d)
                +QQ(3,8)*get(B4,r)-QQ(3,4)*c*get(B3,r-d)
                +b*(-2*get(A,r-(2*d-1))+QQ(3,2)*get(B2,r-(2*d-1)))
                -3*mu1*get(B,r-(3*d-2))+(6*mu0 if r==4*d-3 else z))
    E={r:err(r) for r in range(2*d,4*d-3)}
    if verify:
        for r in list(range(2*d))+list(range(4*d-3,4*d+1)):
            assert not err(r),(d,r,err(r).expr())
    return dict(d=d,C=C,B=B,A=A,b=b,mu1=mu1,mu0=mu0,E=E)

# Arithmetic circuits: exact expanded-equivalent polynomials, not sampled systems.
import json,hashlib,os,time,argparse,signal,math
from fractions import Fraction

class Circuit:
    def __init__(self): self.nodes=[];self.index={};self.cache={}
    def node(self,key):
        if key not in self.index:
            self.index[key]=len(self.nodes);self.nodes.append(key)
        return Atom(self,self.index[key])
    def __call__(self,value):
        if isinstance(value,Atom):return value
        value=Fraction(int(value.numerator),int(value.denominator)) if hasattr(value,'numerator') else Fraction(value)
        return self.node(('Q',value.numerator,value.denominator))
    def var(self,name):return self.node(('v',name))
    def num(self,a):
        k=self.nodes[a.i]
        return Fraction(k[1],k[2]) if k[0]=='Q' else None
    def add(self,a,b):
        a,b=self(a),self(b);x,y=self.num(a),self.num(b)
        if x==0:return b
        if y==0:return a
        if x is not None and y is not None:return self(x+y)
        return self.node(('+',*sorted((a.i,b.i))))
    def mul(self,a,b):
        a,b=self(a),self(b);x,y=self.num(a),self.num(b)
        if x==0 or y==0:return self(0)
        if x==1:return b
        if y==1:return a
        if x is not None and y is not None:return self(x*y)
        return self.node(('*',*sorted((a.i,b.i))))

class Atom:
    __slots__=('C','i')
    def __init__(self,C,i):self.C,self.i=C,i
    def __bool__(self):return self.C.num(self)!=0
    def __add__(self,o):return self.C.add(self,o)
    __radd__=__add__
    def __neg__(self):return self.C.mul(-1,self)
    def __sub__(self,o):return self+(-self.C(o))
    def __rsub__(self,o):return self.C(o)+(-self)
    def __mul__(self,o):return self.C.mul(self,o)
    __rmul__=__mul__

class CircuitContext(Context):
    def __init__(self,d):
        self.d=d;self.k=QQ(6-8*d)
        self.p=QQ(d,2*d-1); self.q=-QQ(d*(3*d-1),12*(2*d-1)**2)
        self.names=[f'q{i}' for i in range(1,d-1)]+['c']
        self.base=Circuit()
        self.zero=self(0);self.one=self(1)
        self.L=self(-QQ(3*(2*d+1),4*(4*d-3)),QQ(3*(2*d-1),4*d-3))
        self.vars=[self(self.base.var(v)) for v in self.names]
    def scalar(self,a):
        n=self.base.num(a)
        if n is None: raise ValueError('nonconstant circuit denominator')
        return QQ(n.numerator,n.denominator)


def circuit_payload(d):
    C=CircuitContext(d);M=build(d,ctx=C)
    ids=lambda a:[a.a.i,a.b.i]
    return {'d':d,'j':d-1,'root_relation':
            f'x**2 = {C.p}*x + ({C.q})',
            'lambda':[str(C.scalar(C.L.a)),str(C.scalar(C.L.b))],
            'variables':C.names,'weights':list(range(1,d-1))+[d],
            'nodes':C.base.nodes,'A_reversed':[ids(a) for a in M['A']],
            'mu2':ids(M['b']),
            'residuals':{str(4*d-r):ids(e) for r,e in M['E'].items()}}


def dense_from_circuit(payload):
    """Independent expansion of a saved arithmetic circuit in a polynomial ring."""
    R,*gens=ring(','.join(payload['variables']),QQ);vd=dict(zip(payload['variables'],gens))
    out=[]
    for n in payload['nodes']:
        op=n[0]
        if op=='Q':v=R(QQ(n[1],n[2]))
        elif op=='v':v=vd[n[1]]
        elif op=='+':v=out[n[1]]+out[n[2]]
        elif op=='*':v=out[n[1]]*out[n[2]]
        else:raise ValueError(op)
        out.append(v)
    def val(pair):return (out[pair[0]],out[pair[1]])
    return val(payload['mu2']),{int(k):val(v) for k,v in payload['residuals'].items()}


def tied_oracle(j):
    """Direct binomial powers in u=1/s; no closed coefficient or pivot formula used."""
    m,n=2*j+1,3*j+1;u,z,x=S.symbols('u z x');cap=n+m
    # All tied powers are t=u^j z; use this sparse support only, no row identities.
    t=S.Symbol('t');eps=t+x*t*t
    def power(a,N):
        return S.Poly(sum(S.binomial(a,k)*eps**k for k in range(N+1)),t)
    g=power(S.Rational(n,m),3)
    ans={}
    for i in (2,j+2):
        q=(n+m-i)//j
        mult=power(-S.Rational(i,m),q)
        gp=sum(g.nth(r)*t**r for r in range(4))
        ans[i]=S.expand(gp*(m+(j+1)*t+x*t*t)*mult.as_expr()).coeff(t,q)
    return ans


def direct_error(M):
    """Independent ordinary-y coefficient multiplication and differentiation of (9)."""
    C=M['C'];d=M['d'];zero=C.zero
    B=list(reversed(M['B']));A=list(reversed(M['A']));b=M['b'];c=C.vars[-1]
    add=lambda p,q:[(p[i] if i<len(p) else zero)+(q[i] if i<len(q) else zero) for i in range(max(len(p),len(q)))]
    scale=lambda p,a:[v*a for v in p]
    shift=lambda p,k:[zero]*k+p
    H=add(scale(B,c/4),[zero,-b/6])
    D=add(add(A,scale(conv(B,B),-QQ(1,4))),H)
    Ap=[i*A[i] for i in range(1,len(A))]
    E=add(scale(conv(D,D),6),scale(shift(conv(A,Ap),1),-4))
    E=add(E,scale(conv(H,H),-6))
    E=add(E,scale(shift(conv(B,B),1),b))
    E=add(E,scale(shift(B,2),-3*M['mu1']))
    E=add(E,shift([6*M['mu0']],3))
    return E


def check():
    count=0
    def ok(v,text):
        nonlocal count
        if not v:raise AssertionError(text)
        count+=1; print('PASS',text,flush=True)
    x,d,r=S.symbols('x d r');k=6-8*d;L=S.Symbol('L')
    rel=L**2-3*L/k+S.Rational(3,8)/k
    D=k*L-S.Rational(3,2)
    ok(S.rem(D**2-3*d,rel,L)==0,'target pivot D^2=3d (symbolic)')
    den=(12-16*d+4*r)*L-3
    den_conj=den.subs(L,3/k-L)
    norm=-3*((r-4*d)**2-12*d)/(4*d-3)
    ok(S.cancel(S.rem(den*den_conj,rel,L)-norm)==0,'all-r denominator norm (symbolic)')
    O=tied_oracle(2)
    ok(S.expand(O[2]-7*(250*x*x-125*x+16)/3125)==0,'j=2 reviewed [v^-5]I2 from definition')
    ok(S.expand(O[4]+7*(5*x-1)*(5*x-2)/125)==0,'j=2 reviewed [v^-4]I4 from definition')
    O=tied_oracle(3);nu=S.Rational(10,7)
    c4=S.Rational(5,2401)*(147*x*x-84*x+11)
    tau=S.binomial(nu,3)+nu*(nu-1)*x
    ok(S.expand(O[5]+7*c4)==0,'j=3 [v^-4]I5 from definition')
    ok(S.rem(5*O[2]-x*tau,c4,x)==0,'j=3 kappa from definition at both roots')
    for dd in range(3,8):
        M=build(dd,verify=True);Ee=direct_error(M)
        ok(all(not Ee[i] for i in list(range(4))+list(range(2*dd+1,len(Ee)))),'j=%d all omitted GGV coefficients vanish identically'%(dd-1))
        ok(all(not (Ee[4*dd-r]-e) for r,e in M['E'].items()),'j=%d EVERY retained row matches direct definition'%(dd-1))
        pay=circuit_payload(dd);cb,ce=dense_from_circuit(pay)
        ok(cb==(M['b'].a,M['b'].b) and all(ce[4*dd-r]==(e.a,e.b) for r,e in M['E'].items()),'j=%d circuit equals full expanded system'%(dd-1))
        if dd==3:
            q,c,u,v=S.symbols('q1 c u v')
            bb=M['b'].expr().subs({x:S.Rational(1,5),q:S.Rational(10,7)*u,c:-4*(49*v-20*u**3)/343})
            P=(58800*v*u*u-38400*u**5)/S.Integer(4501875)
            ok(S.factor(bb-S.Rational(75,7)*P)==0,'j=2 full reviewed P1 under exact coordinate change')
    # Hostile controls: verify actual mismatches, not a blanket perfect-power claim.
    xx,yy=S.symbols('X Y');C=xx**2*yy*(yy+1)**3;D=xx*yy*(yy+1)
    jac=lambda f,g:S.expand(S.diff(f,xx)*S.diff(g,yy)-S.diff(f,yy)*S.diff(g,xx))
    ok(S.expand(jac(C,D)-C)==0,'Abhyankar bracket is C, not prescribed quartic source')
    P=xx+yy**3;Q=yy+P**2
    ok(jac(P,Q)==1,'automorphism control retains constant bracket; not a B16 pencil')
    ok(jac(P**2,P**3)==0,'composition control retains zero bracket')
    print('PASS',count,'checks; terminal Res_j not decided')


def tables(maxj=30,emit=None):
    lines=['# R5 exact-circuit construction table','',
           'All j>=2 systems use the complete root algebra; no root is chosen numerically.',
           'These counts and hashes concern exact equation construction, NOT a Res_j proof.','',
           '| j | d | free | rows | root algebra | circuit nodes | SHA256 |',
           '|---:|---:|---:|---:|:---|---:|:---|']
    for j in range(2,maxj+1):
        payload=circuit_payload(j+1)
        raw=json.dumps(payload,sort_keys=True,separators=(',',':')).encode()
        sha=hashlib.sha256(raw).hexdigest();d=j+1
        split=math.isqrt(3*d)**2==3*d
        lines.append(f'| {j} | {d} | {j} | {2*j-1} | {"split, both roots" if split else "quadratic, both roots"} | {len(payload["nodes"])} | `{sha}` |')
        if emit:
            os.makedirs(emit,exist_ok=True)
            with open(os.path.join(emit,f'j{j:02d}.json'),'wb') as f:f.write(raw+b'\n')
    print('\n'.join(lines))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--tables',action='store_true')
    parser.add_argument('--max-j',type=int,default=30);parser.add_argument('--emit')
    args=parser.parse_args()
    def expired(*_): raise TimeoutError('58-second algebra budget exceeded')
    signal.signal(signal.SIGALRM,expired);signal.alarm(58)
    started=time.monotonic()
    if args.tables:tables(args.max_j,args.emit)
    else:check()
    print('# elapsed %.3fs'%(time.monotonic()-started))
