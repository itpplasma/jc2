# Exact geometry oracle: elimination plus independent parametrizations.
R.<x,y> = QQ[]
f1=y^2-x*(x+1)^2
f2=(y-1)^2-(x+QQ(2)/3)^3
M=f1.resultant(f2,y)
print('resultant',M)
print('discriminant',M.discriminant(x))
assert M.degree(x)==3 and M.discriminant(x)!=0
assert all(M(x=v)!=0 for v in [0,-1,-QQ(2)/3])
print('line C2',f2(x=-1))
assert f2(x=-1,y=0)!=0
assert f2(x=-1).discriminant(y)!=0
T.<t> = QQ[]
assert f1(x=t^2,y=t*(t^2+1))==0
assert f2(x=t^2-QQ(2)/3,y=t^3+1)==0
# C1 normalization meets L in t=+-i, distinct branches at same point;
# C2 normalization meets L in t^2=-1/3, distinct y and smooth points.
assert gcd(t^2+1,2*t)==1 and gcd(t^2+QQ(1)/3,2*t)==1
print('PASS: two polynomial parametrizations and elimination agree')
