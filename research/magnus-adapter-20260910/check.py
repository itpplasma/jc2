from sage.all import *
R=PolynomialRing(QQ,'a,b'); a,b=R.gens()
S=PowerSeriesRing(R,'t',default_prec=60); t=S.gen(); B=1+3*a*t**2+3*b*t**3
checks=0
def rec(alpha,N):
 h=[R(1)]
 for k in range(1,N+1):
  h.append(((3*a*(2*(alpha+1)-k)*h[k-2] if k>=2 else 0)+(3*b*(3*(alpha+1)-k)*h[k-3] if k>=3 else 0))/QQ(k))
 return h
# Independent oracle: finite generalized binomial expansion (no recurrence)
def oracle(alpha,N):
 out=S(0)
 for j in range(N//2+1): out+=binomial(alpha,j)*(B-1)**j
 return out
for alpha in [QQ(1)/3,QQ(2)/3,QQ(-1)/3]+[QQ(m)/3 for m in range(4,21)]:
 h=rec(alpha,24); o=oracle(alpha,24)
 for k in range(25):
  assert h[k]==o[k]; checks+=1
for m in [4,5,7,8]:
 h=rec(QQ(m)/3,m+2)
 print('m',m,'tail1',h[m+1],'tail2',h[m+2])
h=rec(QQ(1)/3,10)
print('C_-1 through C_-7:',h[2:9])
print('checks',checks)
# General-n controls use four genuinely independent coefficient parameters.
general_checks=0
for n in [4,5]:
 T=PolynomialRing(QQ,n-1,'p'); ps=T.gens()
 U=PowerSeriesRing(T,'u',default_prec=26); u=U.gen()
 V=1+sum(ps[j-2]*u**j for j in range(2,n+1))
 for alpha in [QQ(1)/n,QQ(-1)/n,QQ(n+1)/n]:
  hs=[T(1)]
  for k in range(1,19):
   hs.append(sum(( ((alpha+1)*j-k)*ps[j-2]*hs[k-j] for j in range(2,min(n,k)+1)),T(0))/QQ(k))
  direct=sum((binomial(alpha,j)*(V-1)**j for j in range(10)),U(0))
  for k in range(19):
   assert hs[k]==direct[k]; general_checks+=1
import json, hashlib
result={'status':'PASS','oracle':'independent finite generalized-binomial expansion','cubic_checks':checks,'general_checks':general_checks,'total_checks':checks+general_checks,'general_n':[4,5],'general_max_coefficient':18,'general_exponents':'1/n, -1/n, (n+1)/n','scope':'exact bounded identity checks; not all-degree JC2 proof','checker_sha256':hashlib.sha256(open(__file__,'rb').read()).hexdigest()}
open(__import__('pathlib').Path(__file__).with_name('evidence.json'),'w').write(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,sort_keys=True))
