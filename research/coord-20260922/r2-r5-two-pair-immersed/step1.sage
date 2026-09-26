R.<t> = QQ[]
a,b,c,e = QQ(1),QQ(-2),QQ(3),QQ(-1)
p = t^4 + a*t^2 + b*t
q = t^6 + t^5 + c*t^3 + e*t
dp = p.derivative(); dq = q.derivative()
g = dp.gcd(dq)
print("deg p,q:", p.degree(), q.degree())
print("gcd(p',q') deg:", g.degree(), "immersed:", g.degree()==0)
# implicit equation
S.<x,y,tt> = QQ[]
F = (S(p(tt)) - x).resultant(S(q(tt)) - y, tt)
F = F/F.lc()
print("implicit poly degree total:", F.total_degree())
X.<xx,yy> = QQ[]
Fxy = X(F.subs(tt=0)) if False else None
Fxy = F.parent().hom([xx,yy,0], X)(F)
print("F(x,y) degree:", Fxy.total_degree(), "irreducible:", Fxy.factor())
