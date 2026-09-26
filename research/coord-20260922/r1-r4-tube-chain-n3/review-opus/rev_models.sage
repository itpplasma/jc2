load('rev_exact.sage')
M = {
 (0,0): t, (1,0): 2*t^2-4*t+3, (1,1): -2*t^4+1/3*t^3+4*t^2-t-5,
 (2,0): -1/3*t^4+4/9*t^3-2*t^2+4*t-1,
 (2,1): -2/5*t^5+t^4-t^3-2*t^2+5*t+1,
 (2,2): -1/2*t^7-1/9*t^6+21/10*t^5+2/3*t^4-t^3-t^2-4*t-1,
 (3,0): 5*t^5-35/2*t^4+56/3*t^3-5*t^2-t+1,
 (3,1): -8/21*t^7+70/27*t^6-8/3*t^5-44/9*t^4+4*t^3+2*t^2+4*t+5 }
extra = {'M01':(t+1)^2, 'B4':t^4-2*t^2, 'L5':t^5-5/2*t^4+5*t^2-5*t}
for tau,q in M.items():
    got, ok, R = analyse(str(tau), q)
    print('   expected', tau, 'match', got==tau, '| minimality below s:', minimal(tau[0],tau[1],q.degree(t)))
    qm = q.subs(t=-t)  # mirror
    analyse('mirror'+str(tau), qm)
for nm,q in extra.items(): analyse(nm, q)
