import sympy as sp, sys, subprocess, time
y=sp.symbols('y')
def run(d, m3v, target_idx, factored=False):
    A_=sp.symbols('a0:%d'%(2*d+1)); q=sp.symbols('q1:%d'%d)
    m0,m1,m2=(0,0,0) if factored else sp.symbols('mu0 mu1 mu2'); m3=sp.Integer(m3v)
    q1=y**d+sum(q[i-1]*y**i for i in range(1,d))+m3
    A=sum(A_[i]*y**i for i in range(2*d+1))
    L=3*q1**2-3*m3*q1+2*m2*y
    V=sp.Rational(3,8)*q1**4-sp.Rational(3,4)*m3*q1**3+sp.Rational(3,2)*m2*y*q1**2-3*m1*y**2*q1+6*m0*y**3
    E=sp.expand(A*(4*y*sp.diff(A,y)-6*A+L)-V)
    eqs=[8*E.coeff(y,k) for k in range(4*d+1) if E.coeff(y,k)!=0]
    t=sp.Symbol('tt'); eqs.append(t*q[target_idx-1]-1)
    vs=list(A_)+list(q)+([] if factored else [m0,m1,m2])+[t]
    lines=[','.join(map(str,vs)),'0']+[str(sp.expand(e)).replace('**','^')+',' for e in eqs]
    lines[-1]=lines[-1].rstrip(',')
    fn=f'qr_{d}_{m3v}_{target_idx}_{factored}.in'; open(fn,'w').write('\n'.join(lines)+'\n')
    subprocess.run(['msolve','-f',fn,'-o',fn+'.out','-t','4'],timeout=5000,capture_output=True)
    return 'EMPTY' if open(fn+'.out').read().strip().startswith('[-1]') else 'NONEMPTY'
if __name__=='__main__':
    d,m3,i=map(int,sys.argv[1:4]); fac=len(sys.argv)>4
    t0=time.time(); print('pure q-rigidity d=%d mu3=%d q_%d!=0 factored=%s:'%(d,m3,i,fac),run(d,m3,i,fac),round(time.time()-t0,1),flush=True)
