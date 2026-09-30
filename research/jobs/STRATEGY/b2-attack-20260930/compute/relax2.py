import sympy as sp, sys, subprocess, time
y=sp.symbols('y')
def run(d, target, degA=None, monic=True):
    # fully general: q1 = y^d + sum_{i<d} q_i y^i (q_0 free), mu3 free, A general of degree degA
    degA = 2*d if degA is None else degA
    qs=list(sp.symbols('q0:%d'%d))
    As=list(sp.symbols('a0:%d'%(degA+1)))
    m0,m1,m2,m3=sp.symbols('mu0 mu1 mu2 mu3')
    lc = 1 if monic else sp.Symbol('lc')
    q1=lc*y**d+sum(qs[i]*y**i for i in range(d))
    A=sum(As[i]*y**i for i in range(degA+1))
    L=3*q1**2-3*m3*q1+2*m2*y
    V=sp.Rational(3,8)*q1**4-sp.Rational(3,4)*m3*q1**3+sp.Rational(3,2)*m2*y*q1**2-3*m1*y**2*q1+6*m0*y**3
    E=sp.expand(A*(4*y*sp.diff(A,y)-6*A+L)-V)
    eqs=[E.coeff(y,k) for k in range(4*d+2)]
    eqs=[e for e in eqs if e!=0]
    t=sp.Symbol('tt'); eqs.append(t*sp.Symbol(target)-1)
    vs=As+qs+[m0,m1,m2,m3,t]+([] if monic else [lc])
    lines=[','.join(map(str,vs)),'0']+[str(sp.expand(8*e)).replace('**','^')+',' for e in eqs]
    lines[-1]=lines[-1].rstrip(',')
    fn=f'rx2_{d}_{degA}_{monic}_{target}.in'
    open(fn,'w').write('\n'.join(lines)+'\n')
    subprocess.run(['msolve','-f',fn,'-o',fn+'.out','-t','4'],timeout=3000,capture_output=True)
    r=open(fn+'.out').read().strip()
    return 'EMPTY' if r.startswith('[-1]') else 'NONEMPTY'
if __name__=='__main__':
    d=int(sys.argv[1]); target=sys.argv[2]
    t0=time.time(); print(d,target,'general q1(0), mu3 free',run(d,target),round(time.time()-t0,1),flush=True)
