import sympy as sp, sys, subprocess, time
y=sp.symbols('y')
def run(d, m3v, drop, target):
    # drop: set of hypotheses to drop: 'q1p0' (q1'(0)=0), 'ic2' (mu3 A''(0)=-6mu1), 'a0' (A(0)=-mu3^2/4), 'a1' (A'(0)=mu2)
    qs=list(sp.symbols('q1:%d'%d)) if 'q1p0' in drop else list(sp.symbols('q2:%d'%d))
    As=list(sp.symbols('a0:%d'%(2*d+1)))
    m0,m1,m2=sp.symbols('mu0 mu1 mu2'); m3=sp.Integer(m3v)
    lo=1 if 'q1p0' in drop else 2
    q1=y**d+sum(qs[i-lo]*y**i for i in range(lo,d))+m3
    A=sum(As[i]*y**i for i in range(2*d+1))
    L=3*q1**2-3*m3*q1+2*m2*y
    V=sp.Rational(3,8)*q1**4-sp.Rational(3,4)*m3*q1**3+sp.Rational(3,2)*m2*y*q1**2-3*m1*y**2*q1+6*m0*y**3
    E=sp.expand(A*(4*y*sp.diff(A,y)-6*A+L)-V)
    eqs=[E.coeff(y,k) for k in range(4*d+1)]
    if 'a0' not in drop: eqs.append(As[0]+m3**2/4)
    if 'a1' not in drop: eqs.append(As[1]-m2)
    if 'ic2' not in drop: eqs.append(m3*2*As[2]+6*m1)
    eqs=[e for e in eqs if e!=0]
    t=sp.Symbol('tt'); eqs.append(t*sp.Symbol(target)-1)
    vs=As+qs+[m0,m1,m2,t]
    lines=[','.join(map(str,vs)),'0']+[str(sp.expand(8*e)).replace('**','^')+',' for e in eqs]
    lines[-1]=lines[-1].rstrip(',')
    fn=f'rx_{d}_{m3v}_{"-".join(sorted(drop)) or "none"}_{target}.in'
    open(fn,'w').write('\n'.join(lines)+'\n')
    subprocess.run(['msolve','-f',fn,'-o',fn+'.out','-t','4'],timeout=3000,capture_output=True)
    r=open(fn+'.out').read().strip()
    return 'EMPTY' if r.startswith('[-1]') else 'NONEMPTY'
if __name__=='__main__':
    d=int(sys.argv[1]); m3=int(sys.argv[2]); target=sys.argv[3]; drop=set(sys.argv[4:])
    t0=time.time(); print(d,m3,target,'drop',sorted(drop),run(d,m3,drop,target),round(time.time()-t0,1),flush=True)
