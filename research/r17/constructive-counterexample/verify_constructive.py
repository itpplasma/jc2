#!/usr/bin/env python3
"""Exact R17 checks; finite tests supplement, not replace, the symbolic proofs."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
import sympy as s

w,q,x,y=s.symbols('w q x y')
T=w*(w-1); z=2*w-1; h=T*z**4
Q=s.Rational
checks=[]

def zero(expr,label):
    val=s.cancel(s.expand(expr))
    if val != 0: raise AssertionError(f'{label}: {val}')
    checks.append(label)

def bracket(F,G):
    out={}
    for i,a in F.items():
        for j,b in G.items():
            k=i+j+1
            out[k]=out.get(k,0)+i*a*s.diff(b,w)-j*s.diff(a,w)*b
    return {k:s.cancel(v) for k,v in sorted(out.items())}

def mul(X,Y,cap):
    out={}
    for i,a in X.items():
        for j,b in Y.items():
            if i+j<=cap:out[i+j]=out.get(i+j,0)+a*b
    return out

def binomial_series(U,alpha,cap):
    out={0:s.Integer(1)}; power={0:s.Integer(1)}
    for k in range(1,cap+1):
        power=mul(power,U,cap)
        for i,a in power.items():out[i]=out.get(i,0)+s.binomial(alpha,k)*a
    return {i:s.cancel(a) for i,a in out.items()}

def first_root(R,A,C,p,b,c,t=s.Integer(1),u=s.Integer(1),L=s.Integer(0),M=s.Integer(0)):
    a=T*c; D=T*(b-T*c**2/(4*t)); p0=T*p; f0=A*A+C
    F={2:R*R,1:2*R*A,0:f0,-1:p0,-2:T*b,-3:h*T*c,-4:t*h*h}
    E2=(3*u*D**2/(8*h*t*t)+L*(D+a*a/(4*t))/t
        +3*u*a*p0/(4*t*t)+h*(M+3*u*f0/(2*t)))
    E1=(-3*u*D**2*a/(16*h*h*t**3)+3*u*D*p0/(4*h*t*t)
        +L*p0/t+M*a/(2*t)+3*u*a*f0/(4*t*t)+3*u*F[1]*h/(2*t))
    G={3:R**3,2:3*R*R*A,1:R*(3*A*A+Q(3,2)*C),
       0:A**3+Q(3,2)*C*A+Q(3,2)*R*p0,-1:E1,-2:E2,
       -3:3*u*h*p0/(2*t)+3*u*T*T*c*b/(4*t*t)-u*T**3*c**3/(16*t**3)+L*h*T*c/t,
       -4:3*u*h*T*b/(2*t)+3*u*h*T*T*c*c/(8*t*t)+L*h*h,
       -5:3*u*h*h*T*c/(2*t),-6:u*h**3}
    return F,{j:s.cancel(a) for j,a in G.items()}

def generic_two_rows():
    hh,a,D,p0,f0,f1,f2=[s.Function(n)(w) for n in ('h','a','D','p0','f0','f1','f2')]
    t,u,L,M=s.symbols('t u L M',nonzero=True)
    b=a*a/(4*t)+D
    F={-4:t*hh**2,-3:hh*a,-2:b,-1:p0,0:f0,1:f1,2:f2}
    G={-6:u*hh**3,-5:3*u*hh*hh*a/(2*t),
       -4:3*u*hh*b/(2*t)+3*u*hh*a*a/(8*t*t)+L*hh*hh,
       -3:3*u*hh*p0/(2*t)+3*u*a*b/(4*t*t)-u*a**3/(16*t**3)+L*hh*a/t,
       -2:3*u*D**2/(8*hh*t*t)+L*b/t+3*u*a*p0/(4*t*t)+hh*(M+3*u*f0/(2*t)),
       -1:-3*u*D**2*a/(16*hh*hh*t**3)+3*u*D*p0/(4*hh*t*t)+L*p0/t+M*a/(2*t)+3*u*a*f0/(4*t*t)+3*u*f1*hh/(2*t)}
    rows=bracket(F,G)
    for k in range(-9,-3):zero(rows[k],f'generic lower row {k}')
    c,d,p=s.symbols('c d p')
    # Numerator identities use scalar symbols because there is no derivative here.
    A=T*c; DD=T*z*z*d; PP=T*p
    pole=-3*u*DD**2*A/(16*h*h*t**3)+3*u*DD*PP/(4*h*t*t)
    zero(pole-3*u*T*d*(4*t*z*z*p-c*d)/(16*t**3*z**4),'second-row pole numerator')
    zero(3*u*DD**2/(8*h*t*t)-3*u*T*d*d/(8*t*t),'first-row square after z^2 factor')
    v=2*T*z
    zero(2*h*s.diff(v,w)-s.diff(h,w)*v-2*h,'minimal-root primitive')
    k=s.symbols('kappa')
    part=-k*v/(4*t*h*h)
    zero(-4*t*h*h*s.diff(part,w)-6*t*h*s.diff(h,w)*part-k,'exact inhomogeneous source coefficient')

def controls():
    info=[]
    for name,c,d,p in [('unit-d',z*z,s.Integer(1),Q(1,4)),
                         ('order-one-d',z,z,Q(1,4)),
                         ('order-two-d',s.Integer(1),z*z,w**3+1)]:
        b=T*c*c/4+z*z*d
        F,G=first_root(s.Integer(1),s.Integer(0),z,p,b,c)
        for arr,tag in ((F,'F'),(G,'G')):
            for j,a in arr.items():
                if not a.is_polynomial(w):raise AssertionError((name,tag,j,a))
                if j<0:zero(s.rem(a,T**((-j+1)//2),w),f'{name} membership {tag}[{j}]')
        rows=bracket(F,G)
        for k in range(-9,-3):zero(rows[k],f'{name} bottom row {k}')
        for k in range(3,7):zero(rows[k],f'{name} top row {k}')
        if all(s.cancel(a-(1 if k==0 else 0))==0 for k,a in rows.items()):
            raise AssertionError('Unexpected bracket-one candidate: run native verification before any claim')
        val=s.factor(rows[0].subs(w,0)); other=s.factor(rows[-3])
        info.append({'control':name,'ord_z_d':{'unit-d':0,'order-one-d':1,'order-two-d':2}[name],
                     'bracket_at_weight_zero_w_zero':str(val),
                     'first_unbuilt_row_minus3_nonzero':other!=0,
                     'all_rows_for_claim_checked':True,'counterexample':False})
    return info

def lower_completion_check():
    # Exact jets keep the independent full-row replay small. No degree claim.
    t=s.Integer(2);u=s.Integer(3);L=s.Integer(5);M=s.Integer(7);N=s.Integer(11);O=s.Integer(13)
    F={-4:t*h*h,-3:h*T*(w+2),-2:T*(w*w+3),-1:T*(w**3-2),
       0:(w*w+1)**2+z,1:2*(w+3)*(w*w+1),2:(w+3)**2}
    part=-2*T*z/(4*t*h*h)
    for w0 in (s.Integer(2),s.Integer(3),Q(2,3)):
        H=h.subs(w,w0);Hp=s.diff(h,w).subs(w,w0)
        fv={i:a.subs(w,w0) for i,a in F.items()};fd={i:s.diff(a,w).subs(w,w0) for i,a in F.items()}
        U={i+4:a/(t*H*H) for i,a in fv.items() if i>-4}
        Up={i+4:fd[i]/(t*H*H)-2*fv[i]*Hp/(t*H**3) for i in F if i>-4}
        data=[]
        for alpha,cap in ((Q(3,2),9),(Q(1,2),5),(-Q(1,2),1)):
            X=binomial_series(U,alpha,cap)
            Xp={i:alpha*a for i,a in mul(binomial_series(U,alpha-1,cap),Up,cap).items()}
            data.append((X,Xp))
        (P3,P3p),(P1,P1p),(Pm,Pmp)=data
        val={};der={}
        for j in range(-6,4):
            val[j]=(u*H**3*P3.get(j+6,0)+L*fv.get(j,0)/t+M*H*P1.get(j+2,0)
                    +(N if j==0 else 0)+O*Pm.get(j-2,0)/H+(part.subs(w,w0) if j==3 else 0))
            der[j]=(u*(3*H*H*Hp*P3.get(j+6,0)+H**3*P3p.get(j+6,0))+L*fd.get(j,0)/t
                    +M*(Hp*P1.get(j+2,0)+H*P1p.get(j+2,0))
                    +O*(Pmp.get(j-2,0)/H-Hp*Pm.get(j-2,0)/(H*H))
                    +(s.diff(part,w).subs(w,w0) if j==3 else 0))
        for k in range(-9,1):
            expr=sum(i*fv[i]*der[j]-j*fd[i]*val[j] for i in F for j in val if i+j+1==k)
            zero(expr-(1 if k==0 else 0),f'full lower completion row {k} at {w0}')


def decoder():
    D=1+x*x*y; qq=x*D;ww=D*D;rr=2*y+x*x*y*y
    def jac(f,g):return s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)
    zero(qq*qq*rr-ww*(ww-1),'decoder relation')
    zero(jac(qq,ww)-2*qq*qq,'decoder J(q,w)')
    zero(jac(qq,rr)-2*(2*ww-1),'decoder J(q,r)')
    zero(jac(ww,rr)-4*qq*rr,'decoder J(w,r)')
    for pt in ({x:1,y:0},{x:-1,y:-2}):
        for a,b in zip((qq,ww,rr),(1,1,0)):zero(a.subs(pt)-b,'decoder collision')


def multiplicity_four_certificates():
    """Independent formal coefficient extraction and the exact pole syzygy."""
    H,a,D,P,B,E,C,f0,f1,f2,f3,f4,f5,M,N,O,K=s.symbols(
        'H a D P B E C f0 f1 f2 f3 f4 f5 M N O K')
    U={1:a/H,2:(a*a/4+D)/H**2,3:P/H**2,4:f0/H**2,
       5:f1/H**2,6:f2/H**2,7:f3/H**2,8:f4/H**2,9:f5/H**2}
    pc=binomial_series(U,Q(3,2),9)
    ph=binomial_series(U,Q(1,2),5)
    pm=binomial_series(U,-Q(1,2),1)
    gs={j:H**3*pc.get(j+6,0)+M*H*ph.get(j+2,0)
        +(N if j==0 else 0)+O*pm.get(j-2,0)/H for j in range(-2,4)}
    zero(gs[-2]-(3*D**2/(8*H)+3*a*P/4+H*(M+3*f0/2)),
         'formal coefficient -2 with all constants')
    zero(gs[-1]-(-3*D**2*a/(16*H**2)+3*D*P/(4*H)+M*a/2+3*a*f0/4+3*H*f1/2),
         'formal coefficient -1 with all constants')
    g0=N+3*a*f1/4+3*H*f2/2+D*M/(2*H)+3*D*f0/(4*H)\
        +3*(P-a*D/(2*H))**2/(8*H)-D**3/(16*H**3)
    zero(gs[0]-g0,'third-row complete square without dividing D or P')
    reduced={j:s.expand(v.subs({D:H*B,P:a*B/2+E},simultaneous=True)
              .subs({f0:C+B**2/4-2*M/3,O:K+M**2/6})) for j,v in gs.items()}
    H1=3*B*f1/4+3*a*f2/4+3*C*E/(4*H)-3*E**2*a/(16*H**2)
    H2=3*B*f2/4+3*E**2*a**2/(32*H**3)+(3*C**2/8+3*E*f1/4+K)/H\
        +(-3*B*E**2/16-3*C*E*a/8)/H**2
    H3=reduced[3]-(3*B*f3/4+3*a*f4/4+3*H*f5/2)
    zero(reduced[1]-H1-3*H*f3/2,'all-support coefficient 1')
    zero(reduced[2]-H2-3*a*f3/4-3*H*f4/2,'all-support coefficient 2')
    rhs=(3*C*f1+3*E*f2)/(4*H)+3*a*B*f2/(8*H)\
        -3*B*C*E/(8*H**2)+(3*B*E**2*a-2*E**3)/(32*H**3)
    zero(H3+a*H2/(2*H)-rhs,'exact pole-order syzygy with all higher positive coefficients')
    # Leading-pole controls: higher regular Taylor coefficients cannot change these orders.
    Z,H0,d0,a0,p0,e0=s.symbols('Z H0 d0 a0 p0 e0',nonzero=True)
    base={H:H0*Z**4,M:s.Integer(2),N:s.Integer(3),f0:s.Integer(5),f1:s.Integer(7),f2:s.Integer(11)}
    case=s.expand(g0.subs(base).subs({D:d0*Z**2,a:a0*Z**2,P:p0}))
    zero(case.coeff(Z,-6)+d0**3/(16*H0**3),'ord D=2 unique pole six')
    # Parameterize E directly so its leading order is independent of a and D.
    g0E=g0.subs(P,a*D/(2*H)+E)
    case=s.expand(g0E.subs(base).subs({D:d0*Z**3,a:a0*Z,E:e0}))
    zero(case.coeff(Z,-4)-3*e0**2/(8*H0),'ord D=3 unit E unique pole four')
    case=s.expand(g0E.subs(base).subs({D:d0*Z**3,a:a0*Z,E:e0*Z}))
    zero(case.coeff(Z,-3)+d0**3/(16*H0**3),'ord D=3 nonunit E unique pole three')
    kappa=s.symbols('kappa',nonzero=True)
    source=-kappa*(2*T*z)/(4*h*h)
    zero(s.cancel(z**7*source).subs(w,Q(1,2))-2*kappa,'minimal root nonzero pole-seven coefficient')
    # An exact degree-eight endpoint escape to any claim that a root of multiplicity four is necessary.
    tau=s.symbols('tau')
    alpha=Q(1,2)+tau/4
    hh=T*(w-alpha)**6
    vv=T*(w-alpha)*((8*tau/3)*w+Q(8,3)-4*tau/3)
    numerator=s.together(2*hh*s.diff(vv,w)-s.diff(hh,w)*vv-2*hh).as_numer_denom()[0]
    zero(s.rem(numerator,tau*tau+2,tau),'degree-eight endpoint control over Q[sqrt(-2)]')
    H0,a0,d0=s.symbols('H0 a0 d0',nonzero=True)
    leading=3*(a0*d0/(4*H0))**2/(8*H0)-d0**3/(16*H0**3)
    zero(leading.subs(d0,3*a0*a0/8),'multiplicity-six square/cubic resonance evades unique-pole argument')
    for pt in (0,1):
        num=s.together(s.diff(vv,w).subs(w,pt)-2).as_numer_denom()[0]
        zero(s.rem(num,tau*tau+2,tau),f'degree-eight endpoint slope {pt}')


def rns_resonance_certificates():
    """Identity checks for the four coupled resonance-chain obstruction."""
    a,b,K=s.symbols('a b K',positive=True,integer=True)
    A,Ap,B,Bp,C,Cp,D,Dp=s.symbols('A Ap B Bp C Cp D Dp')
    # Formal monomial-chain derivatives, x and y invertible solely for simplification.
    def deriv(i,j,V,Vp):
        return (x**(i-1)*y**j*(i*V+a*K*Vp),
                x**i*y**(j-1)*(j*V+b*K*Vp))
    def chain_br(i,j,V,Vp,k,l,W,Wp):
        vx,vy=deriv(i,j,V,Vp);wx,wy=deriv(k,l,W,Wp)
        return s.expand(vx*wy-vy*wx)
    zero(chain_br(1,0,A,Ap,1,0,D,Dp)-b*K*x/y*(A*Dp-Ap*D),'RNS extreme x-chain Wronskian')
    zero(chain_br(0,1,B,Bp,0,1,D,Dp)-a*K*y/x*(Bp*D-B*Dp),'RNS extreme y-chain Wronskian')
    zero(chain_br(1,0,A,Ap,1,1,D,Dp)-x*(A*D+b*K*A*Dp+(a-b)*K*Ap*D),
         'RNS next x/xy grade')
    zero(chain_br(1,1,C,Cp,0,1,B,Bp)-y*(C*B+(b-a)*K*C*Bp+a*K*Cp*B),
         'RNS next xy/y grade')
    zero(chain_br(1,0,A,Ap,0,1,B,Bp)-(A*B+K*(a*Ap*B+b*A*Bp)),
         'RNS remaining source-grade coefficient')
    # The theorem must not be extended to the next support row: an actual automorphism violates it.
    zero(s.diff(x,x)*s.diff(y+x*x,y)-s.diff(x,y)*s.diff(y+x*x,x)-1,
         'next support row x^2 evades the four-chain affine conclusion')

def main():
    generic_two_rows(); ct=controls(); lower_completion_check();decoder(); multiplicity_four_certificates(); rns_resonance_certificates()
    out={'status':'PASS','assertions':len(checks),'checks':checks,'controls':ct,
         'sympy_version':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'scope':'Symbolic multiplicity-four pole certificate, including all positive-support contributions; two-row escape controls; degree-eight Kummer control; four-chain RNS identities; exact lower-completion evaluations and decoder. No terminal JC2 proof or counterexample.',
         'terminal_verdict':'OPEN','counterexample_found':False}
    Path(__file__).with_name('verification.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='checks'},indent=2))
if __name__=='__main__':main()
