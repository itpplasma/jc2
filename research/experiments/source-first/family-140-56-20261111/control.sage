# Control for decide.sage: plant a pair (P0, Q0) from the same parametrisation (random values of the free coefficients,
# c0, c1) and ask for J(P,Q) = kap * J(P0,Q0) instead of kap * j_c.  The ideal must NOT be the unit ideal.
# Usage: sage control.sage m case
import sys, time, random
load('normal_form.sage')
m=int(sys.argv[1]); case=sys.argv[2]
S,E,info,(P,Q)=nf_system(m,case)
random.seed(int(11))
free=[v for v in S.gens() if str(v)[0] in 'st']
val={v:S(random.randint(int(-5),int(5))) for v in free}
P0=P.map_coefficients(lambda c: c.subs(val)); Q0=Q.map_coefficients(lambda c: c.subs(val))
T=P.parent(); x,y=T.gens()
J0=P0.derivative(x)*Q0.derivative(y)-P0.derivative(y)*Q0.derivative(x)
G_=S.gens_dict()
J=P.derivative(x)*Q.derivative(y)-P.derivative(y)*Q.derivative(x)-G_['kap']*J0
Ec=list(J.coefficients())+[G_['kap']*G_['kinv']-1, G_['c0'], G_['c1']-1, G_['c1inv']-1]
t0=time.time()
G=S.ideal(Ec).groebner_basis('libsingular:slimgb')
print('control', info.split(':')[0], ': planted pair gives Groebner basis = [1]:', G==[S(1)], '(must be False); planted values satisfy all equations:',
      all(e.subs(val).subs({G_['kap']:1,G_['kinv']:1,G_['c0']:0,G_['c1']:1,G_['c1inv']:1})==0 for e in Ec), '(%.1f s)'%(time.time()-t0))
