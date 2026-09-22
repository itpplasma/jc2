# Type (2,0) member with a node through the smooth vertical tangency at t=-1:
# A4 at t=+1 (q'(1)=0 and sigma^3-coefficient 0), q(-1)=q(2). Exact counts + pi_1 two projections.
from sage.schemes.curves.zariski_vankampen import fundamental_group
import sys
set_random_seed(int(sys.argv[1])); s_deg = int(sys.argv[2])
R.<x,y> = QQ[]; T.<tt,X,Y> = QQ[]
B = PolynomialRing(QQ, ['b%d'%i for i in range(1,5)])
bb = B.gens()
c = [0]+list(bb)+[QQ.random_element(num_bound=5, den_bound=3) for _ in range(5, s_deg)]+[1]
L.<sg> = PowerSeriesRing(B, default_prec=6)
# w(sigma) with w^2(1+w/3) = sigma^2, w = sigma - sigma^2/6 + ...
w = sg
for _ in range(6): w = sg*(1+w/3)^(-1/2)
qser = sum(c[i]*(1+w)^i for i in range(len(c)))
cond = [sum(i*c[i] for i in range(1,len(c))), qser[3], sum(c[i]*((-1)^i - 2^i) for i in range(len(c)))]
M = matrix(QQ, [[e.monomial_coefficient(v) for v in bb] for e in cond])
rhs = vector(QQ, [-e.constant_coefficient() for e in cond])
sol = M.solve_right(rhs); print("kernel dim", M.right_kernel().dimension())
cf = [0]+list(sol)+c[5:]
q = sum(QQ(cf[i])*tt^i for i in range(len(cf)))
print('q =', q, " q'(-1)=", q.derivative(tt).subs(tt=-1), 'sigma5 coeff', qser[5].subs(dict(zip(bb,sol))))
f = R(((tt^3-3*tt)-X).resultant(q-Y, tt).subs({X:x,Y:y}))
J = R.ideal([f.derivative(x), f.derivative(y)])
tot = J.vector_space_dimension()
on = sum(Q.vector_space_dimension() for Q in J.primary_decomposition() if f in Q.radical())
print('mu_total', tot, 'mu_on_C', on, 'mu_off_C', tot-on, 'genus f=5:', Curve(f-5).genus())
for chg in [0,1]:
    g = f.subs({x: x+2*y, y: y-3*x}) if chg else f
    G = fundamental_group(g, projective=False).simplified()
    print('chg', chg, 'ngens', G.ngens(), 'nrels', len(G.relations()), 'ab', G.abelian_invariants(),
          'LI<=5', [len(libgap.LowIndexSubgroupsFpGroup(G.gap(), k)) for k in [1..5]])
