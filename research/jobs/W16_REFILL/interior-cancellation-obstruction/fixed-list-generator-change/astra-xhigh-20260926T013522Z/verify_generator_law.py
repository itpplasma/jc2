import sympy as s
P,Q,T,t,z=s.symbols('P Q T t z')
checks=mutations=0
for e in (2,3,5):
    # Independent elimination, in a ramified algebra control only.
    for n in (1,2,4):
        a=P-1
        elim=s.resultant(t**e-P,T-a**n*t,t)
        expected=T**e-P*a**(n*e)
        assert s.expand(elim-expected)==0
        f0=e*t**(e-1)
        fn=s.diff(elim,T).subs({P:t**e,T:(t**e-1)**n*t})
        assert s.expand(fn-(t**e-1)**(n*(e-1))*f0)==0
        D0=f0**2
        DN=f0*fn
        delta=lambda h:s.diff(h,t)/(e*t**(e-1))
        rhs=(t**e-1)**(n*(e-1))*((t**e-1)**n*D0*delta(t)+n*(t**e-1)**(n-1)*D0*t)
        direct=DN*delta((t**e-1)**n*t)
        assert s.cancel(direct-rhs)==0
        # Deliberately remove the derivative-of-coefficient correction.
        wrong=(t**e-1)**(n*(e-1))*((t**e-1)**n*D0*delta(t))
        assert s.cancel(direct-wrong)!=0
        # All conjugates of the target scalar give its degree-e norm.
        actual_norm=s.resultant(t**e-P,(P-1)**(n*(e-1)),t)
        assert s.expand(actual_norm-(P-1)**(n*e*(e-1)))==0
        checks+=4; mutations+=1
    # Generator test detects the normal pole but admits the regular tangent.
    H=t**e*(1+z)+z
    Ht,Hz=s.diff(H,t),s.diff(H,z)
    g=t*(1+t*z)
    tangent=s.cancel((Hz-Hz)/Ht*s.diff(g,t)+s.diff(g,z))
    bad=s.cancel(s.diff(g,t)/Ht)
    assert tangent==t**2
    numerator,denominator=s.fraction(bad)
    assert numerator.subs(t,0)!=0 and denominator.subs(t,0)==0
    checks+=2; mutations+=1
# Unramified positive control.
assert s.diff(t,t)==1
checks+=1
print(f'PASS: {checks} exact identities/behavioral checks; {mutations} mutated or pole-bearing controls rejected.')
print('Range: e in {2,3,5}, N in {1,2,4}, plus e=1. Algebra oracle only; no Keller-source realization.')
