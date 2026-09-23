# Special (4,6) curves with two cusps at the roots of t^2-s t+m, p' = 4(t^2-st+m)(t+s),
# q' = (t^2-st+m)(6t^3+6s t^2+(6s^2-6m)t+k); p(0)=q(0)=0. Weights (s,m,k)=(1,2,3).
import time
K.<s,m,k> = QQ[]; Rt.<t> = K[]
pp = 4*(t^2 - s*t + m)*(t + s); qp = (t^2 - s*t + m)*(6*t^3 + 6*s*t^2 + (6*s^2 - 6*m)*t + k)
p = pp.integral(); q = qp.integral()
print("p =", p); print("q =", q)
assert p[3] == 0 and q[5] == 0 and q[4] == 0 and p[4] == 1 and q[6] == 1
B.<s_,m_,k_,x,y,T> = QQ[]
sub = {s:s_, m:m_, k:k_}
P = sum(B(p[i].subs(sub))*T^i for i in range(5)); Q = sum(B(q[i].subs(sub))*T^i for i in range(7))
t0=time.time(); F = (P - x).resultant(Q - y, T); print("F computed", time.time()-t0, "deg_y", F.degree(y), "deg_x", F.degree(x))
save(F, 'F_family.sobj')
C.<S,M,Kk,X,Y> = QQ[]
Fc = C(F.subs({T:0})(s_=S,m_=M,k_=Kk,x=X,y=Y)) if False else None
