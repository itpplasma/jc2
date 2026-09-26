# Rebuild the bb6 special (4,6) source and its discriminant from p',q'.
# Then restrict every bad-discriminant component to genuine E-stratum id7.
# All arithmetic is over QQ; no saved bb8 factor object is read.

K.<s,m,k> = PolynomialRing(QQ)
Rt.<t> = PolynomialRing(K)
pp = 4*(t^2-s*t+m)*(t+s)
qp = (t^2-s*t+m)*(6*t^3+6*s*t^2+(6*s^2-6*m)*t+k)
p = pp.integral(); q = qp.integral()
assert p[3] == 0 and q[5] == 0 and q[4] == 0 and p[4] == 1 and q[6] == 1

B.<ss,mm,kk,x,y,T> = PolynomialRing(QQ)
sub = {s:ss,m:mm,k:kk}
P = sum(B(p[i].subs(sub))*T^i for i in range(5))
Q = sum(B(q[i].subs(sub))*T^i for i in range(7))
F = (P-x).resultant(Q-y,T)
assert F.degree(x) == 6 and F.degree(y) == 4

C.<s0,m0,k0,X> = PolynomialRing(QQ)
D = C(F.discriminant(y).subs({ss:s0,mm:m0,kk:k0,x:X,y:0,T:0}))
df = list(D.factor())
assert sorted((f.degree(X),e) for f,e in df) == [(1,1),(2,3),(4,2)]
lin,quad,f4 = sorted([f for f,e in df],key=lambda z:z.degree(X))
raw = [6*s0^3+6*s0*m0-k0,
       quad.discriminant(X), f4.discriminant(X),
       lin.resultant(quad,X), lin.resultant(f4,X), quad.resultant(f4,X)]

def norm(f):
    return C(f/f.lc()) if f != 0 else C(0)

E = []
for g in raw:
    for f,e in g.factor():
        h=norm(f)
        if h not in E:
            E.append(h)
assert len(E)==13

R.<c> = PolynomialRing(QQ)
print('family p =',p)
print('family q =',q)
print('disc_y factor degrees =',[(f.degree(X),e) for f,e in df])
print('E factors =',len(E))
for i,f in enumerate(E):
    r=R(f.subs({s0:1,m0:c,k0:54-30*c}))
    print('factor',i,'poly',f,'totaldeg',f.total_degree())
    if r == 0:
        print('  restriction is identically zero: this is id7 itself')
    else:
        print('  exact restriction factors =',[(ff,e) for ff,e in r.factor()])
