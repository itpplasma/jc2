#!/usr/bin/env python3
"""Predictions before computation: d=3h, h>=2, r=2h, m=h-2.
The exact section q_i=0 (i<r), ALL higher modes retained, has a certificate
q_r^N in the prefix ideal. Dyadic N=5+2*bit_length(m); the stronger
binary/ternary recurrence gives N=5 at h=2 and N=5+2*b+[h>=2*3^b]
for b=floor(log_3(h)), h>=3. This is NOT a coordinate-axis claim. Its homogeneous lift has a monic leading q_r^N over the LOWER base.
Original-square oracle; explicit cofactors; no Groebner search; 58 s cap.
Requires sibling check_r8_ci_half_band_sections.py (new delivered checker).
"""
import signal,time,itertools
from functools import lru_cache
import sympy as s
from sympy.polys.rings import ring
from check_r8_ci_half_band_sections import mul,add,scale,at,shift,boundary
COUNT=0

def check(ok,label):
    global COUNT
    if not ok: raise AssertionError('FAIL: '+label)
    COUNT+=1;print('PASS:',label)
def cap(*_):raise TimeoutError('58-second cap')

@lru_cache(None)
def build(d,p,tau,indices):
    R,*var=ring(','.join([f'q{i}' for i in indices]+['c']),s.QQ if p==0 else s.GF(p))
    zero=R.zero;one=R.one;qs=dict(zip(indices,var[:-1]));c=var[-1]
    iv=(lambda x:s.QQ(1)/s.QQ(x)) if p==0 else (lambda x:pow(int(x)%p,-1,p))
    lam=(3+2*tau)*iv(12-16*d)
    if p:lam%=p
    k=6-8*d
    Q=[one]+[qs.get(i,zero) for i in range(1,d)]+[c]
    Q2=mul(Q,Q);Q3=mul(Q2,Q);Q4=mul(Q2,Q2)
    L=[lam*one]+[zero]*(2*d)
    for j in range(1,2*d):
        f=(k+2*j)*sum((L[i]*L[j-i] for i in range(j+1)),zero)
        f-=3*sum((L[i]*at(Q2,j-i) for i in range(j+1)),zero)
        f+=3*c*sum((L[i]*at(Q,j-d-i) for i in range(j+1)),zero)
        f+=3*iv(8)*at(Q4,j)-3*iv(4)*c*at(Q3,j-d)
        pivot=((2*k+4*j)*lam-3) if j<2*d-1 else k*lam-3*iv(2)
        L[j]=-iv(pivot)*f
    b=L[2*d-1];a2=L[2*d-2];L[2*d]=-iv(4)*c*c
    A=L[::-1];q=Q[::-1];q2=mul(q,q)
    inside=add(A,scale(q2,-iv(4)),scale(q,c*iv(4)),[zero,-b*iv(6)])
    small=add(scale(q,c*iv(4)),[zero,-b*iv(6)])
    Ap=[(i+1)*A[i+1] for i in range(len(A)-1)]
    E=add(scale(mul(inside,inside),6),scale(shift(mul(A,Ap),1),-4),
          scale(mul(small,small),-6),shift(scale(q2,b),1),
          shift(scale(q,c*a2),2),[zero,zero,zero,2*b*a2])
    assert all(not at(E,i) for i in range(4))
    assert all(not at(E,i) for i in range(2*d+1,4*d+1))
    rows={e:at(E,4*d-e) for e in range(2*d,4*d-3)}
    weights=indices+(d,)
    assert all(sum(w*a for w,a in zip(weights,ex))==e for e,f in rows.items() for ex in f)
    return R,qs,c,rows

def addcert(a,b,mult):
    out=dict(a)
    for e,f in b.items():out[e]=out.get(e,f*0)+mult*f
    return {e:f for e,f in out.items() if f}

def ev(cert,rows):return sum((f*rows[e] for e,f in cert.items()),next(iter(rows.values()))*0)

def ternary_e(j):
    if j==0:return 0
    b=0;power=1
    while 3*power<=j:power*=3;b+=1
    return 2+2*b+int(j>=2*power)

def exponent(h,sharp=True):
    if not sharp:return 5+2*(h-2).bit_length()
    return 5 if h==2 else ternary_e(h)+3

def certificate(h,p,tau,sharp=True):
    d=3*h;r=2*h;m=h-2;indices=tuple(range(r,d-1))
    R,qs,c,rows=build(d,p,tau,indices);u=qs[r];one=R.one
    exp=ternary_e if sharp else (lambda j:2*j.bit_length())
    vi={j:qs[r+j] for j in range(1,m+1)}
    gamma=rows[2*d].get((3,)+(0,)*(len(indices)),0)
    eta=rows[2*d].get((0,)*len(indices)+(2,),0)
    assert gamma and eta and rows[2*d]==gamma*u**3+eta*c*c
    cert={}
    for j in range(1,m+1):
        g=rows[2*d+j];target=u*u*vi[j]
        beta=g.get(next(iter(target)),0);assert beta
        tail=g-beta*target
        a={2*d+j:u**(exp(j)-2)}
        for ex,co in tail.items():
            eligible=[i for i in range(1,j) if ex[i]]
            assert eligible,(h,j,ex)
            i=eligible[0];ee=list(ex);ee[i]-=1;udeg=ee[0];ee[0]=0
            mon=R.from_dict({tuple(ee):co})
            assert exp(j)-2+udeg>=exp(i)
            a=addcert(a,cert[i],-u**(exp(j)-2+udeg-exp(i))*mon)
        cert[j]={e:f/beta for e,f in a.items()}
        assert ev(cert[j],rows)==u**exp(j)*vi[j]
    E=(exponent(h)-5) if sharp else exp(m);N=E+5;H=rows[7*h]
    mon=u*u*c;delta=H.get(next(iter(mon)),0);assert delta
    tail=H-delta*mon
    cc={7*h:u**E}
    for ex,co in tail.items():
        i=next(i for i in range(1,m+1) if ex[i])
        ee=list(ex);ee[i]-=1;udeg=ee[0];ee[0]=0
        mon=R.from_dict({tuple(ee):co});assert E+udeg>=exp(i)
        cc=addcert(cc,cert[i],-u**(E+udeg-exp(i))*mon)
    cc={e:f/delta for e,f in cc.items()}
    assert ev(cc,rows)==u**(E+2)*c
    final=addcert({2*d:u**(E+2)},cc,-eta*c)
    final={e:f/gamma for e,f in final.items()}
    assert ev(final,rows)==u**N
    assert all(2*d<=e<=3*d-2 for e in final)
    check(True,f'd={d},tau={tau}: ALL high modes; exact cofactor certificate q_{r}^{N}; sharp={sharp}')
    return R,indices,final

def lift(h,p,tau,full=False):
    source,ii,cert=certificate(h,p,tau)
    d=3*h;r=2*h;N=exponent(h)
    indices=tuple(range(1,d-1)) if full else (1,)+ii
    R,qs,c,rows=build(d,p,tau,indices)
    positions=[indices.index(i) for i in ii]+[len(indices)]
    def transport(f):
        out={}
        for ex,co in f.items():
            ee=[0]*(len(indices)+1)
            for j,k in enumerate(positions):ee[k]=ex[j]
            out[tuple(ee)]=co
        return R.from_dict(out)
    F=sum((transport(f)*rows[e] for e,f in cert.items()),R.zero)
    u=qs[r]
    assert all(any(ex[indices.index(i)] for i in indices if i<r)
               for ex in F-u**N)
    M=3*d*d+1;C=(N+4)*(M+d*d)+1
    weights=tuple(0 if i<r else C*i-M-i*i for i in indices)+(C*d-M-d*d,)
    key=lambda ex:(sum(w*a for w,a in zip(weights,ex)),ex)
    assert max(F,key=key)==next(iter(u**N))
    assert F[next(iter(u**N))]==1
    chosen=[(2*d,c*c)]+[(3*j,qs[j]**3) for j in range(r+1,d-1)]
    for e,target in chosen:
        assert max(rows[e],key=key)==next(iter(target))
    # No Groebner routine: pairwise-coprime leading monomials are checked.
    leads=[next(iter(u**N))]+[next(iter(target)) for e,target in chosen]
    assert all(all(not(a and b) for a,b in zip(v,w)) for v,w in itertools.combinations(leads,2))
    check(True,f'd={d},tau={tau}: homogeneous lift; monic coprime initials; full={full}')

def adjacent(h,p,tau):
    """Definition-level test of the stated next obstruction, NOT its
    universal nonvanishing. All high variables and the mark are retained.
    """
    d=3*h+2;r=2*h+1;m=h-1;indices=tuple(range(r,d-1))
    R,qs,c,rows=build(d,p,tau,indices)
    iv=lambda x:pow(int(x)%p,-1,p)
    lam=(3+2*tau)*iv(12-16*d)%p;k=6-8*d
    @lru_cache(None)
    def ell(i):return (6*lam-3*iv(2))*iv((2*k+4*i)*lam-3)%p
    @lru_cache(None)
    def pair(i,j):
        H=(k+2*(i+j))*ell(i)*ell(j)-3*lam-3*(ell(i)+ell(j))+9*iv(4)
        return -H*iv((2*k+4*(i+j))*lam-3)%p
    def cube(i,j,k0):
        e=i+j+k0
        return (2*iv(3)*(k+2*e)*(ell(i)*pair(j,k0)+ell(j)*pair(i,k0)+ell(k0)*pair(i,j))
                -ell(i)-ell(j)-ell(k0)-2*(pair(i,j)+pair(i,k0)+pair(j,k0))+3*iv(2))%p
    coeff=[1,1]
    def known_sum(j):
        return sum(cube(r+a,r+b,r+c0)*coeff[a]*coeff[b]*coeff[c0]
                   for a in range(j) for b in range(j-a+1)
                   for c0 in [j-a-b] if b<j and c0<j)%p
    for j in range(2,h):coeff.append(-known_sum(j)*iv(3*cube(r,r,r+j))%p)
    K=known_sum(h)
    for j in range(2,h+1):
        f=rows[3*r+j]
        assert all(ex[-1]==0 and sum(ex[:-1])==3 and
                   sum(i*a for i,a in enumerate(ex[:-1]))==j for ex in f)
        val=0
        for ex,co in f.items():
            term=int(co)
            for a,b in zip(ex[:-1],coeff):term=term*pow(b,a,p)%p
            val=(val+term)%p
        assert val==(K if j==h else 0)
    check(True,f'd={d},tau={tau}: adjacent recurrence equals every actual cubic-window row')

def controls():
    # The index-halving bound, verified arithmetically over more than the oracle range.
    for j in range(2,1000):
        e=2*j.bit_length()
        for i in range(1,j//2+1):assert e-2>=2*i.bit_length()
    check(True,'index-halving exponents (paper induction supplies all j)')
    for j in range(2,1000):
        candidates=[ternary_e(j//2)+1]
        if j>=3:candidates.append(ternary_e(j//3)+2)
        assert ternary_e(j)==max(candidates)
        brute=0
        for a in range(j.bit_length()):
            n=2**a;b=0
            while n<=j:
                brute=max(brute,a+2*b);n*=3;b+=1
        assert ternary_e(j)==2+brute
    check(True,'binary/ternary closed exponent formula and integer-product maximization')
    for h in range(2,100):
        d=3*h;r=2*h;m=h-2;N=exponent(h)
        M=3*d*d+1;C=(N+4)*(M+d*d)+1
        assert M>2*d*d-3*r*r and M>3*(d-2)**2
        assert C>N*(M+r*r) and C>3*(M+d*d)
        assert 7*h<=3*d-2 and 2*d+m<7*h
        assert N<=2*h+1
    check(True,'row windows and strict global-order inequalities')
    x,y=s.symbols('x y')
    check((x-y*y).subs(x,y*y)==0,'weighted mixed-support control retained; no global closure inferred')

def main():
    signal.signal(signal.SIGALRM,cap);signal.alarm(58);t=time.monotonic()
    controls()
    for h in range(2,11):
        d=3*h;p=30071;roots=s.sqrt_mod(3*d,p,all_roots=True)
        while len(roots)!=2:p=int(s.nextprime(p));roots=s.sqrt_mod(3*d,p,all_roots=True)
        for tau in roots:
            if h<=4:lift(h,p,int(tau),full=(h==2))
            else:certificate(h,p,int(tau))
    for h in (2,3,4):
        roots=s.sqrt_mod(9*h,30071,all_roots=True)
        for tau in roots:certificate(h,30071,int(tau),sharp=False)
    for h in range(2,11):
        d=3*h+2;p=30071;roots=s.sqrt_mod(3*d,p,all_roots=True)
        while len(roots)!=2:p=int(s.nextprime(p));roots=s.sqrt_mod(3*d,p,all_roots=True)
        for tau in roots:adjacent(h,p,int(tau))
    for tau in (6,-6):
        certificate(4,0,tau)
    check(True,'d=12: both cofactor certificates replayed over Q, not modulo a prime')
    signal.alarm(0)
    print(f'{COUNT} PASS, 0 FAIL in {time.monotonic()-t:.3f} seconds')
if __name__=='__main__':main()
