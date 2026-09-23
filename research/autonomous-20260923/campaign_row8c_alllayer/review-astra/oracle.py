import sympy as s
from math import factorial
B=s.symbols('B'); R=s.Rational
K=R(29,729); L=R(15883,839808); M=-R(69853933,2754990144)
la=R(2087716639,66119763456); mu=R(9826767545,352638738432); nu=R(55873793751037,1301435304104448)
# Each p_j is polynomial numerator times B^b (1-B)^c.
base={1:((B+3)/2,-3,-1),2:(1,-4,-2),3:(K,-4,-2),4:(-L,-5,-2),5:(-M,-4,-3)}
def res(n,p):
    items=list(p.items()); ans=0
    def walk(i,left,counts):
        nonlocal ans
        if i==len(items):
            if left:return
            m=sum(counts); coef=s.prod(R(n,6)-j for j in range(m))/s.prod(factorial(c) for c in counts)/n
            b=n-1;c=R(2*n,3); poly=s.Integer(1)
            for count,(_, (pol,bj,cj)) in zip(counts,items):
                b+=count*bj;c+=count*cj;poly*=pol**count
            target=-1-b
            if target>=0:
                for (degree,),v in s.Poly(s.expand(poly),B).terms():
                    k=target-degree
                    if k>=0:ans+=coef*v*(-1)**k*s.binomial(c,k)
            return
        j=items[i][0]
        for k in range(left//j+1):walk(i+1,left-j*k,counts+[k])
    walk(0,n-1,[])
    return s.simplify(ans)
p6={**base,6:(-la,-5,-3)}
p7={**p6,7:(mu,-6,-4)}
pfull={**p6,7:(mu+nu*B**2,-6,-4),9:(-1,-7,-4)}
checks=[(8,base,R(2087716639,793437161472)),(8,p6,0),(9,p7,0),(8,pfull,0),(9,pfull,0),(10,pfull,0)]
for n,p,expected in checks:
    got=res(n,p);assert got==expected,(n,got,expected); print(n,got)
print('Independent partition/binomial local-B oracle PASS')
