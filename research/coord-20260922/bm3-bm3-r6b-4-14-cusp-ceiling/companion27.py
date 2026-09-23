# T(2,7) companion records: genus-0 base, cones a2,a7 in {0,1}: 14(1-a2/2-6a7/7) = -5(q+r)+14r  => 9r=5q+E
from fractions import Fraction as F
Es=sorted({14-7*a2-12*a7 for a2 in (0,1) for a7 in (0,1)})
recs=[(q,(5*q+E)//9,E) for q in range(1,400) for E in Es if (5*q+E)%9==0 and (5*q+E)>=0]
mx=max(F(r,q) for q,r,E in recs)
print('E set',Es,'max r/q',mx,'=> D/L<=',1+mx, 'argmax',[(q,r,E) for q,r,E in recs if F(r,q)==mx])
print('r=0 records',[(q,r,E) for q,r,E in recs if r==0])
print('q=3r records',[(q,r,E) for q,r,E in recs if q==3*r])
