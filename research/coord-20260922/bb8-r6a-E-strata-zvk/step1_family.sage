K.<s,m,k> = QQ[]; Rt.<t> = K[]
pp = 4*(t^2 - s*t + m)*(t + s); qp = (t^2 - s*t + m)*(6*t^3 + 6*s*t^2 + (6*s^2 - 6*m)*t + k)
p = pp.integral(); q = qp.integral()
assert p[3] == 0 and q[5] == 0 and q[4] == 0 and p[4] == 1 and q[6] == 1
B.<s_,m_,k_,x,y,T> = QQ[]
sub = {s:s_, m:m_, k:k_}
P = sum(B(p[i].subs(sub))*T^i for i in range(5)); Q = sum(B(q[i].subs(sub))*T^i for i in range(7))
F = (P - x).resultant(Q - y, T)
save(F, 'F_family.sobj')
print("F saved, deg_y", F.degree(y), "deg_x", F.degree(x))
