# R12-07.1: repair of the first escape Newton step

Status: AUTHOR PROOF / exact negative control; independent review pending.
Source under audit: pinned R11 Fable `09-escape-side-first-descent-step.md`,
Theorem 2.1 and the first-step input in `14-strategy-and-fallbacks.md`.
Checker: `check_key_newton_descent.py`.

## 1. The advertised row-leading statement is false

Put u=xy-1. For every integer H>=2 define

    f_H = x*u^H + x^3*y*u^(2H),
    x = t^H + z*t^(H-1),  y = t^(-H).

This has exactly the R11-09 chart shape R*=H>R=H-1>=1, with nonconstant
centre A(t)=t^H, a_*=1, and gcd(R*,H)=H, r'=h'=1. In this chart u=z/t,
so the EXACT pullback is

    f_H(X,Y) = z^H*(1+z/t) + z^(2H)*(1+z/t)^3.             (1)

Its maximal t degree is zero, with nonzero residue z^H+z^(2H).
Thus nu(f_H)=0. The restricted valuation is primitive: nu(y)=H and nu(u)=1,
so the value group of C(x,y) is Z. No source-root normalization issue is used.
Also f_H(x,0)=(-1)^H*x, so d_0=1.

For each 1<=j<=2H+1 the second summand contributes

    (-1)^(2H-j+1) binom(2H,j-1) x^(j+2)

to [y^j]f_H. Its coefficient is nonzero. The first summand has x degree only
j+1 in its rows 0<=j<=H. Consequently

    d_j(f_H)=j+2  (1<=j<=2H+1).                            (2)

There is NO j>=1 with d_j=d_0+j=j+1. This contradicts both the asserted
existence of a row-leading cancellation partner and its asserted leading
coefficient equation in R11-09 Theorem 2.1.

The smallest fixture is

    f_2=x*(xy-1)^2+x^3*y*(xy-1)^4.

Its row-degree vector is (d_0,...,d_5)=(1,3,4,5,6,7), but its pullback is
z^2*(1+z/t)+z^4*(1+z/t)^3, with no positive t power. This is a counterexample
to the theorem's stated assertion about ONE polynomial. It is not a claim
that f_H belongs to a polynomial Keller pair or to every H6 marked stratum.
The claimed calculation for arbitrary f uses only these displayed chart
and one-polynomial hypotheses. If one interprets the surrounding setting as
also requiring the existence of an ACTUAL polynomial Keller escape pair,
this example does not instantiate that additional hypothesis. The precise
verdict is: the standalone Newton calculation and its written justification
are false at the stated algebraic scope; the hypothetical full-Keller
conclusion has not been disproved by a non-Keller control.

### The precise failed inference

At the coefficient t^(R* d_0), a row with larger leading weight can contribute
through a lower x coefficient. For a centre with several terms, it can also
contribute through a lower term of A(t)^i. The proof collected only row-leading
terms whose leading weight equals R* d_0. That truncation is invalid.
In (1), cancellation of t^H uses lower-x terms of rows whose leaders have
weight 2H. Finite support does not repair the missing terms.

### Audit of the upstream checker

The pinned `check_r11_escape_descent.py` tests its row-leading formula only
on fixtures where the selected row weight is already the maximal weight,
or skips the formula when d0<1. Thus it never tests the missing hypothesis.
For the H=2 control above its exact `pred` formula equals 1, whereas its
`got=[t^2]f_2(X,Y)` equals 0. This is an explicit failing input for P2/P3.
Its later P6b uses `... or True`, and P6c merely verifies
`J-y*cancel(J/y)=0`, an identity that does not establish polynomial
divisibility. The script also prints its failure count without a nonzero
exit on failure. These are checker-scope defects, not refutations of the
separately valid monomial-exclusion proof. The new checker uses explicit
fail-fast conditions and independent rational-coefficient Laurent arithmetic.

The primitive deeper chart x=t^3+z*t, y=t^(-3) also admits the one-polynomial
control 1+f_3, of valuation zero: its pullback is

    1+t^(-3)*z^3*(1+z/t^2)+t^(-6)*z^6*(1+z/t^2)^3.

Here H-R=2 and gcd(nu(y),nu(xy-1))=gcd(3,2)=1. Its residue is constant,
which is allowed in the arbitrary-f lemma. This remains a scope control,
not an actual Keller pair or a dicritical pair construction.

## 2. Corrected highest-weight-face theorem

Let f=sum a_ij x^i y^j be a nonzero polynomial and let

    X=A(t)+z*t^R,  Y=t^(-H),
    A(t)=a*t^r + lower powers,  a!=0, r>R, r>0, H>0.

All t exponents here are integers. Define the actual maximal weight

    M=max_{a_ij!=0}(r*i-H*j),
    F_M(x,y)=sum_{r*i-H*j=M} a_ij x^i y^j.

Then

    [t^M] f(X,Y) = F_M(a,1).                              (3)

The coefficient in (3) is independent of z. If nu(f)>=0 and M>0, it vanishes.
Put g=gcd(r,H), r'=r/g, h'=H/g. Choose (i0,j0) on this face with j0 minimal.
The entire face has the UNIQUE expression

    F_M = x^i0*y^j0*C(x^h' y^r'),                         (4)

where C in C[W] is nonzero and C(0)!=0. Consequently

    C(a^h')=0.                                           (5)

In particular C has at least two terms. If a^h' has multiplicity q>=1 in C,
then (x^h' y^r'-a^h')^q divides F_M in the ORIGINAL polynomial ring.
This is a divisibility of the initial form, NOT an assertion that it divides f.
The bound is

    deg C <= min(floor((deg_x f-i0)/h'),
                 floor((deg_y f-j0)/r')).                 (6)

Proof. The largest exponent contributed by a monomial is r*i-H*j, with
coefficient a_ij*a^i and no z. All other terms of that monomial have strictly
smaller t exponent. This proves (3). Two points on the face differ by
(h'k,r'k), since r'(i-i0)=h'(j-j0). Minimality of j0 makes k>=0 and gives
(4); its k=0 coefficient is nonzero. Equation (3), M>0 and nu(f)>=0 give
(5). Factor C at its nonzero root and substitute to obtain the divisibility.
The rectangle bounds on i and j give (6). QED.

For f_H above, M=2H and

    F_M=x^3*y*(xy-1)^(2H),
    i0=3, j0=1, C(W)=(W-1)^(2H).

This is consistent with (1) and (2), unlike the old d_0-based assertion.
The old equation is recovered when r*d_0 really IS the maximal weight and
one retains its complete face. It must not be used without that extra condition.

## 3. Exact decoder for EVERY row, including both ends

For arbitrary integer q and k>=0,

    [t^q z^k] f(X,Y)
      = sum_{i>=k,j} a_ij binom(i,k)
          [t^(q+H*j-R*k)] A(t)^(i-k).                     (7)

This is just the binomial expansion of (A+z*t^R)^i. It is finite and exact.
It retains every coefficient of f, every centre term and every z power.
No fraction-field span, zero-stratum deletion or row-prefix approximation
occurs. In particular it remains valid over any characteristic-zero
coefficient algebra, including one with nilpotents; it uses only sums,
products and integer binomial coefficients.

The substitution C[x,y] -> C[t,t^(-1),z] is injective: a nonzero coefficient
of the highest z power comes from the highest x coefficient alone and remains
nonzero after y=t^(-H). Thus keeping f and (7) retains literal descent. The
converse statement that every Laurent polynomial is in the image is false.

The coefficientwise Jacobian identity must be transported by the chain rule:

    J_(t,z)(P(X,Y),Q(X,Y))
       = H*t^(R-H-1)*J_(x,y)(P,Q)(X,Y).                   (8)

The sign in (8) is POSITIVE for the variable order (t,z). With order (z,t)
it is negative. Deleting the factor in (8) changes the source equation.

## 4. Why the repair is not yet A-DESC

Theorem (3)-(6) constructs a genuine common-root constraint on the top face.
It does not construct a new polynomial Keller pair or a new escape valuation
that preserves nonnegative values of both source polynomials. The decoder (7)
makes that next obligation exact; it does not prove the needed exclusion.
A proof graph may consume the corrected face theorem at this scope. It must
block the old d_0 row-leading theorem until repaired in the source packet.
