import sympy as sp, sys
y,p=sp.symbols('y p')
n=int(sys.argv[1]); lead=int(sys.argv[2])   # b_1..b_{lead-1}=0, b_lead=1
m=n-1
b=[1]+[0]*(lead-1)+[1]+list(sp.symbols('b%d:%d'%(lead+1,m+1)))
w=[sp.Rational(1,2)]+list(sp.symbols('w1:%d'%(m+1)))
B=sum(b[i]*y**i for i in range(m+1)); W=sum(w[i]*y**i for i in range(m+1))
expr=sp.expand(sp.Rational(1,4)+p*B*(B-1+y*sp.diff(B,y))-W**2)   # b1=0 so no linear term
eqs=[e for e in [expr.coeff(y,k) for k in range(2*m+1)] if e!=0]
vs=[v for v in b if isinstance(v,sp.Symbol)]+list(w[1:])+[p]
s="ring r=0,(%s),dp;\nideal I=%s;\nideal J=eliminate(I,%s);\nLIB \"primdec.lib\"; list L=minAssGTZ(J); L;\nquit;\n"%(','.join(map(str,vs)),',\n'.join(str(e).replace('**','^') for e in eqs),'*'.join(map(str,vs[:-1])))
open(f'exc0_{n}_{lead}.sing','w').write(s)
