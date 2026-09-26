# Exact bad locus E in a3 for the (4,14) two-cusp family (p=t^4+4t, s=7).
# D(a,x) = disc_y F_a(x,y), F_a = Res_T(p(T)-x, q_a(T)-y). E = a where the number of
# distinct roots of D_a(x) drops or deg D_a drops.
import time
t0=time.time()
A.<a> = QQ[]
P.<a_,x_,y_,T_> = QQ[]
p = T_^4+4*T_
q = (T_^14+14*T_^11+70*T_^8+140*T_^5+70*T_^2) + (-3*a_/10)*(T_^10+10*T_^7+30*T_^4+20*T_) \
    + a_*(T_^6+6*T_^3+6) + (70-6*a_)*T_^2
F = (p-x_).resultant(q-y_, T_)
print("F degs: y",F.degree(y_)," x",F.degree(x_)," a",F.degree(a_), " t=%.1f"%(time.time()-t0))
Fy = F.polynomial(y_)
print("lc_y F:", Fy.leading_coefficient())
D = F.resultant(F.derivative(y_), y_)  # = +-lc*disc; lc_y F is a constant
print("D degs x",D.degree(x_)," a",D.degree(a_)," t=%.1f"%(time.time()-t0))
fac = D.factor()
for f,m in fac:
    print("factor mult",m," deg_x",f.degree(x_)," deg_a",f.degree(a_), " terms",len(f.monomials()))
save(fac, "Dfac.sobj")
print("time %.1f"%(time.time()-t0))
