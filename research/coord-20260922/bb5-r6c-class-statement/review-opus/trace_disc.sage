# Reviewer oracle 1: D via trace-form (Hankel of power sums of q in Q[a,x][T]/(T^4+4T-x)),
# not via resultants; compare with author's factor list in ../Dfac.sobj.
import time; t0=time.time()
R.<a,x> = QQ[]
S.<T> = R[]
m = T^4+4*T-x
q = (T^14+14*T^11+70*T^8+140*T^5+70*T^2) + (-3*a/10)*(T^10+10*T^7+30*T^4+20*T) \
    + a*(T^6+6*T^3+6) + (70-6*a)*T^2
qr = q % m
def tr(f):   # trace of multiplication by f on basis 1,T,T^2,T^3
    M = matrix(R, 4, 4, lambda i,j: ((f*T^j) % m).padded_list(4)[i])
    return M.trace()
pw = [S(1)]
for k in range(1,7): pw.append((pw[-1]*qr) % m)
ps = [tr(f) for f in pw]
Dp = matrix(R, 4, 4, lambda i,j: ps[i+j]).det()
print("D' degs x", Dp.degree(x), " a", Dp.degree(a), " t=%.1f"%(time.time()-t0))
P4.<a_,x_,y_,T_> = QQ[]
fac = load("../Dfac.sobj")
phi = P4.hom([a,x,0,0], R)
prod_ = prod(phi(f)^e for f,e in fac)
c = Dp.lc()/prod_.lc()
print("factors (mult, deg_x, deg_a):", [(e, phi(f).degree(x), phi(f).degree(a)) for f,e in fac], " unit", fac.unit())
print("D' == c*prod(author factors):", Dp == c*prod_, " c=", c)
f10 = [phi(f) for f,e in fac if e==2][0]
print("f10 irreducible:", len(f10.factor())==1, " content in a:", gcd(f10.coefficients()))
save(f10, "f10.sobj"); print("t=%.1f"%(time.time()-t0))
