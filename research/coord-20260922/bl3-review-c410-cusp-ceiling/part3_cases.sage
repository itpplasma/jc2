load('oracle_lib.sage')
# Case A0: p=t^2+b t^4 -> involution is exactly -t
R.<b> = QQ[]
t, sig = involution({2:R(1),4:b}, R, 22)
print("A0 sigma == -t mod t^22:", (sig + t).valuation() >= 22)
# Case B: y=p=t^3+p4 t^4 (ord 3), x=q=t^2+c3 t^3+...+c10 t^10 general
names=['p4']+['c%d'%k for k in range(3,11)]
S = PolynomialRing(QQ,names); p4=S.gens()[0]; c=dict(zip(range(3,11),S.gens()[1:]))
qd={2:S(1)}; qd.update(c)
t, sig = involution(qd, S, 16)
d = (t^3+p4*t^4 - (sig^3+p4*sig^4)).add_bigoh(16)
print("B: valuation", d.valuation(), "lead", d[d.valuation()])
# Case C: p=t^4, q=t^2 + even terms + c_k t^k + ..., k odd first odd index
for k in (3,5,7,9):
    qd={2:S(1)}
    for m in range(3,11):
        if m%2==0 or m>=k: qd[m]=c[m]
    t, sig = involution(qd, S, 16)
    d = (t^4 - sig^4).add_bigoh(16)
    print("C: k",k,"valuation",d.valuation(),"lead",d[d.valuation()])
# general monic-q infinity coefficients a1, a3 for p=p2 t^2+p3 t^3+p4 t^4 (+p1 t)
T = PolynomialRing(QQ,['p1','p2','p3','P4']+['c%d'%k for k in range(1,10)])
p1,p2,p3,P4 = T.gens()[:4]; cc=dict(zip(range(1,10),T.gens()[4:]))
a = infinity_coeffs({1:p1,2:p2,3:p3,4:P4}, cc, 10, T, 5)
print("a0 =",a[0]); print("a1 =",a[1])
print("a3 | p3=c9=0 :", a[3].subs({p3:0,cc[9]:0}))
