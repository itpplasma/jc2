import sympy as sp, sys, subprocess
y,p=sp.symbols('y p')
def sing(n, b1val):
    # B degree n-1 (A degree n), B(0)=1, b1 fixed (scaling), omega degree n-1, omega(0)=1/2
    m=n-1
    b=[1,b1val]+list(sp.symbols('b2:%d'%(m+1)))
    w=[sp.Rational(1,2)]+list(sp.symbols('w1:%d'%(m+1)))
    B=sum(b[i]*y**i for i in range(m+1)); W=sum(w[i]*y**i for i in range(m+1))
    expr=sp.expand(sp.Rational(1,4)+p*B*(B-1+y*sp.diff(B,y))-(2*p-1)*b1val*y-W**2)
    eqs=[expr.coeff(y,k) for k in range(2*m+1)]
    eqs=[e for e in eqs if e!=0]
    vs=[v for v in b[2:]+w[1:]]+[p]
    s="ring r=0,(%s),dp;\nideal I=%s;\nideal J=eliminate(I,%s);\nJ;\nLIB \"primdec.lib\"; list L=minAssGTZ(J); L;\nquit;\n"%(','.join(map(str,vs)),',\n'.join(str(e).replace('**','^') for e in eqs),'*'.join(map(str,vs[:-1])))
    return s
n=int(sys.argv[1]); b1v=int(sys.argv[2])
open(f'exc_{n}_{b1v}.sing','w').write(sing(n,b1v))
