# Candidate repair of the equal-pole degree bound

Audit the frozen candidate.md independently, including the following proposed
counterexample and repair. They are controller candidates, not accepted inputs.

The equality (d1-d2)M=(m1-m2)rho makes the degree difference a multiple
of rho/gcd(M,rho), and the root-order difference a multiple of M/gcd(M,rho).
Thus the claimed divisibility of the degree difference is reversed. The
claimed lower bound still follows from d1>=m1>=m1-m2>=M/gcd(M,rho).

For an exact actual-source valuation control, set c=1 and z=y-x. The
birational chart is

    x=u^(-3)(1+u^6 t), z=u^(-2)(1+u^6 t), y=x+z.

Its rational inverse is u=z/x and t=(u^3 x-1)/u^6. The divisor u=0
therefore defines a normalized divisorial valuation of C(x,y), not a cover
valuation. It has v(x)=v(y)=-3 and v(y/x-1)=1. Take the actual polynomial

    P=(y-x)^3-x^2.

Then P=t(1+u^6 t)^2 has finite nonconstant residue t. Its two homogeneous
terms have degrees3 and2, and both have valuation-6. Their degree difference1
is not divisible by M/gcd(M,rho)=3. The total degree bound3 is attained.

The statement under audit assumes no Keller mate for this P, so a second
output with constant Jacobian is not required to falsify its extra assertion.
The counterexample and repair supply no UFC sign and no JC2 source exclusion.
No forbidden-character, integral reciprocal, or source-global producer follows.
