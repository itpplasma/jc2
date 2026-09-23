# s=7 two-cusp family for p=t^4+4t, type (4,14).
# Q(w)=w^7+a5 w^5+a3 w^3+a1 w, bad at t0=-zeta,-zeta^2 (roots of t^2-t+1) forces
# a5=-3*a3/10, a1=70-6*a3; a3 free. q'(-1)=36*a3 (fold, nonzero iff a3!=0).
R = PolynomialRing(QQ,'t'); t = R.gen()
p = t**4+4*t
a3 = QQ(var('a3sym')) if False else None
import sys
a3val = QQ(sys.argv[1]) if len(sys.argv)>1 else QQ(1)
a5val = -3*a3val/10
a1val = 70-6*a3val
q = t**14+14*t**11+70*t**8+140*t**5+70*t**2 \
    + a5val*(t**10+10*t**7+30*t**4+20*t) \
    + a3val*(t**6+6*t**3+6) \
    + a1val*t**2
print("a3=",a3val,"a5=",a5val,"a1=",a1val)
print("q=",q)
qp = q.derivative()
pp = p.derivative()
g = gcd(pp,qp)
print("gcd(p',q') =", g.factor())
# check bad points: roots of g should be exactly the two roots of t^2-t+1
print("q'(-1) =", qp(-1))
