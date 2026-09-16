# R10-10 predictions: exact q-root differential factor

Status: frozen before symbolic expansion.
Decision: PIVOT from the square-norm dead end to a second source-preserving divisor.

Use the complete actual-source equation with `m!=0`, `b=xi^2`, `c=-3b`.
Define

    N = 2y A A' - 3A^2 + b y A + 3b^2 y^3.               (1)

## Predictions

1. The FULL equation should force a literal divisibility

       N=(3/16) q J_q                                    (2)

   for an explicit polynomial `J_q`, without localizing at `q`, `A`, a
   discriminant or a coefficient.

2. Modulo `q`, since `q(0)=m!=0`, `y` is a unit; since the already proved
   `gcd(A,q)=1` holds, `A` is a unit.  With

       X=A/(b y)

   in the finite algebra `S[y]/(q)`, (2) should become the Riccati-type
   differential congruence

       2y X X' - X^2 + X + 3y = 0.                       (3)

3. Reducing (2) modulo `A` should give

       q J_q = 16 b^2 y^3                mod A.           (4)

   Consequently `q` and `J_q` are units on the selected A-factor, and a
   source-specific norm/product identity follows with no genericity.

4. The norm identity alone may again be tautological.  The hoped-for new
   information is a SECOND factor allocation: either `J_q` admits a low
   degree/source cover incompatible with the quartic `H/K` allocation, or
   (3) supplies a trace/residue identity not implied by the existing source
   norms.

5. If `J_q` has generic degree `3d` and no additional low-degree structure,
   record that obstruction and pivot rather than pretend (2) closes the
   source fibre.

Repeated q-roots and every coefficient-zero stratum remain included: all
claims must be polynomial identities before any root interpretation.
