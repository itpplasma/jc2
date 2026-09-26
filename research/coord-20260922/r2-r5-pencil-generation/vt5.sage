# Random degree-5 member of the stratum: A2 at t=+1 (q'(1)=0), smooth vertical tangency at t=-1
# (q'(-1)!=0) with a node through it (q(-1)=q(2)). Exact counts + pi_1 in two projections.
from sage.schemes.curves.zariski_vankampen import fundamental_group
import sys
set_random_seed(int(sys.argv[1]))
R.<x,y> = QQ[]
T.<tt,X,Y> = QQ[]
P.<s> = QQ[]
c = [QQ.random_element(num_bound=5, den_bound=3) for _ in range(6)]
c[5] = 1
A.<a0,a1> = QQ[]
qq = sum(c[i]*s^i for i in range(2,6))
# solve for a0 (linear coeff) and constant irrelevant: impose q'(1)=0 via linear coeff, q(-1)=q(2) via ... constant cancels
# q = a1*s + qq ; q'(1)=0 -> a1 = -qq'(1); q(-1)=q(2) fixes c[2] instead
c2 = var('c2')
q_expr = c2*s^2 + sum(c[i]*s^i for i in range(3,6))
qs = P(0)
# solve linear system in (a1,c2)
a1s, c2s = var('a1s c2s')
qsym = a1s*SR(s) + c2s*SR(s)^2 + sum(c[i]*SR(s)^i for i in range(3,6))
sol = solve([diff(qsym,SR(s)).subs({SR(s):1})==0, qsym.subs({SR(s):-1})==qsym.subs({SR(s):2})], a1s, c2s, solution_dict=True)[0]
q = P(qsym.subs(sol))
print('q =', q, " q'(-1) =", q.derivative()(-1))
qt = q.change_ring(T)(tt) if False else sum(T(q[i])*tt^i for i in range(q.degree()+1))
f = R(((tt^3-3*tt)-X).resultant(qt-Y, tt).subs({X:x,Y:y}))
J = R.ideal([f.derivative(x), f.derivative(y)])
tot = J.vector_space_dimension()
on = sum(Q.vector_space_dimension() for Q in J.primary_decomposition() if f in Q.radical())
print('mu_total', tot, 'mu_on_C', on, 'mu_off_C', tot-on, 'genus f=5:', Curve(f-5).genus())
for chg in [0,1]:
    g = f.subs({x: x+2*y, y: y-3*x}) if chg else f
    G = fundamental_group(g, projective=False).simplified()
    print('chg', chg, 'ngens', G.ngens(), 'nrels', len(G.relations()), 'ab', G.abelian_invariants(),
          'LI<=4', [len(libgap.LowIndexSubgroupsFpGroup(G.gap(), k)) for k in [1..4]])
