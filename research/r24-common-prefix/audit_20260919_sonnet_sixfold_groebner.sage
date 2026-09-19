# Companion to audit_20260919_sonnet_sixfold.py.
# Independent Sage/Singular Groebner check of note 16's unit-ideal claim
# <P2,P3,P4,P5> = (1) in Q[a,x,y] (eq 10), using a DIFFERENT CAS engine
# (Singular via Sage) from the sympy Groebner call in
# check_q3_sixfold_all_positions.py. THIS IS AN AUDIT, NOT A NEW PROOF.
# Run: sage audit_20260919_sonnet_sixfold_groebner.sage

R.<a,x,y> = QQ[]

P2 = -4*a^3*x - a^2*x^3 + x^2*y^2 + 1
P3 = (64*a^3*x*y + 64*a^3 + 48*a^2*x^3*y - 8*a*x^4 - x^6
      - 16*x^2*y^3 + 16*y)
P4 = (32*a^6 + 48*a^5*x^2 + 18*a^4*x^4 - 32*a^3*x*y^2
      - 48*a^2*x^3*y^2 + 24*a^2*x + 16*a*x^4*y + 8*a*x^3
      + 3*x^6*y + x^5 + 8*x^2*y^4)
P5 = (-64*a^6*y - 288*a^5*x^2*y - 180*a^4*x^4*y + 64*a^4*x^3
      + 60*a^3*x^5 + 64*a^3*x*y^3 + 9*a^2*x^7 + 160*a^2*x^3*y^3
      - 48*a^2*x*y - 32*a^2 - 80*a*x^4*y^2 - 48*a*x^3*y
      - 21*x^6*y^2 - 10*x^5*y + x^4 - 16*x^2*y^5)

I = R.ideal([P2, P3, P4, P5])
assert I == R.ideal(1), "AUDIT FAIL: ideal is not the unit ideal"
assert I.groebner_basis() == [1]
assert I.dimension() == -1, "AUDIT FAIL: variety is not empty"

# Explicit Bezout cofactor certificate 1 = sum g_i*P_i (via Singular lift).
singular.lib("elim.lib")
singular.ring(0, '(a,x,y)', 'dp')
Is = singular.ideal([P2, P3, P4, P5])
one = singular.ideal([1])
lift = singular.lift(Is, one)

print("PASS (Sage/Singular, independent of sympy): <P2,P3,P4,P5> = (1)"
      " in Q[a,x,y]; variety dimension = -1 (empty over the algebraic"
      " closure); explicit Bezout cofactors exist (lift computed).")
