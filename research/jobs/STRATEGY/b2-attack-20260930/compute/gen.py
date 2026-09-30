import sympy as sp, sys
y=sp.symbols('y')
def system(d, m3val):
    qs=list(sp.symbols('q2:%d'%d)) if d>2 else []
    As=list(sp.symbols('a2:%d'%(2*d+1)))
    m0,m1,m2=sp.symbols('mu0 mu1 mu2'); m3=sp.Integer(m3val)
    q1=y**d+sum(qs[i-2]*y**i for i in range(2,d))+m3
    A=-m3**2/4+m2*y+sum(As[i-2]*y**i for i in range(2,2*d+1))
    L=3*q1**2-3*m3*q1+2*m2*y
    V=sp.Rational(3,8)*q1**4-sp.Rational(3,4)*m3*q1**3+sp.Rational(3,2)*m2*y*q1**2-3*m1*y**2*q1+6*m0*y**3
    E=sp.expand(A*(4*y*sp.diff(A,y)-6*A+L)-V)
    eqs=[E.coeff(y,k) for k in range(4*d+1)]
    eqs=[e for e in eqs if e!=0]
    eqs.append(m3*2*As[0]+6*m1)
    return eqs, As+qs+[m0,m1,m2]
def singular(d,m3val):
    eqs,vs=system(d,m3val)
    vs_s=','.join(str(v) for v in vs)
    eq_s=',\n'.join(str(sp.expand(8*e)).replace('**','^') for e in eqs)
    return f"""ring r=0,({vs_s}),dp;
option(redSB);
ideal I={eq_s};
ideal G=std(I);
"dim:"; dim(G);
ideal E=eliminate(G,{'*'.join(str(v) for v in vs[:-3])});
"mu-ideal:"; E;
"radical mu-ideal:"; LIB "primdec.lib"; radical(E);
quit;
"""
if __name__=='__main__':
    d=int(sys.argv[1]); m3=int(sys.argv[2])
    open(f'sys_d{d}_m{m3}.sing','w').write(singular(d,m3))
