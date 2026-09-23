R.<x,y,t> = QQ[]
X0 = t^3 - 3*t
Y0 = t^4 - 3*t^2 - 2*t
f_ideal = R.ideal([x-X0, y-Y0]).elimination_ideal([t])
f = f_ideal.gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X, y=Y))
# shift to origin: X=Xs+2
Xs, Ys = S.gens()
h = g(Xs+2, Ys)
print("h(local) =", h)
print("lowest degree terms:", [m for m in h.monomials() if h.monomial_coefficient(m)!=0 and sum(m.exponents()[0])<=3])
# use singular library via libsingular interface for delta invariant
singular.lib("hnoether.lib")
Rs = singular.ring(0, '(x,y)', 'ds')
hh = singular(str(h).replace('Xs','x').replace('Ys','y'))
print("delta invariant via Singular:")
try:
    d = singular.delta(hh)
    print(d)
except Exception as e:
    print("delta call failed:", e)
