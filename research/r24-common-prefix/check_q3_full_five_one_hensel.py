#!/usr/bin/env python3
"""Exact scoped replay for R27 note 18. Not a JC2 proof."""
import sympy as s

T,W,A,B,D,Y=s.symbols("T W A B D Y")

h=(-4*A**2*T**2*W**3-4*A*D*T**2*W**3+4*A*T**3*W**4
   -B*T*W+3*B*W**2+4*B*W+B
   +4*D*T**3*W**4-4*D*T**2*W**5
   -4*T**4*W**5+4*T**3*W**6+2*T*W**2*Y)

k=(-2*A**3*T**2-A**2*D*T**2
   +6*A**2*T**3*W-6*A**2*T**2*W**2
   +4*A*D*T**3*W-6*A*D*T**2*W**2
   -6*A*T**4*W**2+8*A*T**3*W**3
   -B*T+2*B*W+2*B
   -3*D*T**4*W**2+8*D*T**3*W**3-5*D*T**2*W**4
   +4*T**5*W**3-10*T**4*W**4+6*T**3*W**5
   -T**2*Y+2*T*W*Y)

assert s.factor(h.subs(T,0))==B*(W+1)*(3*W+1)
assert s.factor(k.subs(T,0))==2*B*(W+1)
assert s.diff(h,W).subs({T:0,W:-1})==-2*B

def mul(Aa,Bb,N):
    out=[s.Integer(0)]*(N+1)
    for i,ai in enumerate(Aa):
        if ai==0:
            continue
        for j,bj in enumerate(Bb):
            if i+j>N:
                break
            if bj!=0:
                out[i+j]+=ai*bj
    return [s.cancel(v) for v in out]

def peval(poly,Z,N):
    P=poly if isinstance(poly,s.Poly) else s.Poly(poly,W)
    out=[s.Integer(0)]*(N+1)
    for degree in range(P.degree(),-1,-1):
        out=mul(out,Z,N)
        out[0]=s.cancel(out[0]+P.coeff_monomial(W**degree))
    return out

# Hensel-expand h(T,W_*(T))=0 at W_*(0)=-1 through the order needed
# for contact equations E2,...,E6.
N=6
hp=s.Poly(h,T)
kp=s.Poly(k,T)
hs=[s.Poly(hp.coeff_monomial(T**j),W) for j in range(hp.degree()+1)]
ks=[s.Poly(kp.coeff_monomial(T**j),W) for j in range(kp.degree()+1)]

wc=[s.Integer(-1)]
for n in range(1,N+1):
    Z=wc+[0]*(N+1-len(wc))
    known=s.Integer(0)
    for j in range(0,min(hp.degree(),n)+1):
        known += peval(hs[j],Z,n-j)[n-j]
    # h_W(0,-1)=-2B, so known-2B*w_n=0.
    wc.append(s.cancel(known/(2*B)))

Es=[]
for n in range(2,N+1):
    val=s.Integer(0)
    for j in range(0,min(kp.degree(),n)+1):
        val += peval(ks[j],wc,n-j)[n-j]
    num=s.together(s.cancel(val)).as_numer_denom()[0]
    prim=s.Poly(num,A,B,D,Y,domain=s.QQ).clear_denoms()[1].primitive()[1]
    Es.append(s.expand(prim.as_expr()))

E2=(8*A**3*B+4*A**2*B*D+8*A**2*B+8*A*B*D
    -B**2+4*B*D-4*Y**2)
E3=(8*A**2*B-32*A**2*Y+16*A*B-32*A*D*Y
    -B**2-4*B*Y+8*B-32*D*Y-4*Y**2)

# Primitive normalization may flip a sign.
assert s.expand(Es[0]+E2)==0
assert s.expand(Es[1]+E3)==0
assert [len(s.Poly(e,A,B,D,Y).terms()) for e in Es]==[7,9,24,39,68]

# Exact characteristic-zero certificate. No finite-field inference is used.
GB=s.groebner(Es,Y,D,B,A,order="grevlex",domain=s.QQ)
prod=B*D*(A-1)
assert GB.reduce(prod**3)[1]==0
assert GB.reduce(prod)[1]!=0
assert GB.reduce(prod**2)[1]!=0

print("PASS full translated [5,1] q=3 Hensel saturation")
print("five exact contact equations E2..E6 imply (B*D*(A-1))^3=0")
print("legal branch requires B*D*(A-1)!=0, hence is empty")
