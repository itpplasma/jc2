# Symbolic affine intersection count (= 9 - contact at q) for C1=(t^2,t^3+al t), C2=(s^2+b, c s^3+e2 s^2+c1 s+e0).
# Independent of ZvK: resultant in y of the implicit equations, leading coefficients in x by stratum.
P.<al,b,c,e2,c1,e0,w1,w2> = QQ[]
R.<x,y> = P.fraction_field()[]
f1 = y^2 - x*(x+al)^2
f2 = (y - e2*(x-b) - e0)^2 - (x-b)*(c*(x-b)+c1)^2
res = f1.resultant(f2, y)
r = res.polynomial(x) if hasattr(res,'polynomial') else res
U.<X> = P.fraction_field()[]
rx = U(res.subs(y=0)(X, 0)) if False else U(str(res).replace('x','X'))
print('deg in x (generic):', rx.degree())
for k in range(rx.degree(), 1, -1):
    print(' coeff X^%d:' % k, factor(P(rx[k].numerator())) if rx[k] != 0 else 0)


def show(tag, sub):
    g = U([P(rx[k].numerator()).subs(sub) if rx[k] != 0 else 0 for k in range(rx.degree()+1)])
    d = max([k for k in range(7) if g[k] != 0] or [-1])
    print(tag, 'deg', d, 'lead', factor(g[d]) if d >= 0 else 0)
show('c=-1', {c: -1})
show('c=1', {c: 1})
show('c=1,e2=0', {c: 1, e2: 0})
show('III*: c=1,e2=0,al=(2c1-3b)/2', {c: 1, e2: 0, al: (2*c1 - 3*b)/2})
show('III*, e0=0', {c: 1, e2: 0, al: (2*c1 - 3*b)/2, e0: 0})
