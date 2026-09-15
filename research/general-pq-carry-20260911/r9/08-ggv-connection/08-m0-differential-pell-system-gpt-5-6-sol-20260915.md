# R9-08: universal differential-Pell form of the full m=0, c=0 equation

Status: AUTHOR DERIVATION / new attack surface. This is an exact reformulation of the original square in the `m=0,b!=0,c=[y^2]A=0` stratum. It is not yet an exclusion theorem.

## 1. Eliminate q from the differential equation without losing its square

Put

`V=A/b`, `F=q^2/(4b)`.

For `m=0`, the ORIGINAL square is

`E/b^2 = 6(V-F-y/6)^2-4y V V'-y^2/6+4yF`.

After expansion,

`E=0  <=>  3(V-F)^2-yV+3yF-2yVV'=0`.                 (1)

Regard (1) as a quadratic equation for F. Its discriminant is

`9 y [ y+(8/3)V(V'-1) ]`.

For the actual polynomial F define

`K0=2F-2V+y`.

Then, identically on every full solution,

`K0^2 = y^2+(8/3)y V(V'-1)`.                           (2)

Because `V=y+O(y^3)` and `F=O(y^4)` in the marked m=0 stratum, `y|K0`. Set

`U=V/y`, `L=K0/y`.

Then

`3(L^2-1)=8U(U-1+yU')`,                                (3)
`2U-1+L=2F/y`.                                         (4)

Choose once a square root of b over C and put

`C=q/(2 sqrt(b) y)`.

This changes only the sign of C. Equation (4) becomes

`U+G-1=y C^2`,                                         (5)

where

`G=(L+1)/2`.

Equation (3) becomes the degree-balanced differential identity

`3G(G-1)=2U(U-1+yU')`.                                 (6)

The exact degrees and marked values are

`deg U=deg G=2d-1`, `deg C=d-1`,
`U(0)=1`, `G(0)=0`, `C(0)=0`.                          (7)

Thus the full scalar equation is a polynomial differential Pell/Belyi-type system: the sum `U+G-1` is `y` times a square, while the two adjacent values `G,G-1` control the Euler derivative of U.

No reality, squarefreeness or root classification entered (1)-(7).

## 2. Reinsert the reduced rational T: the canceled factor K

Now write the reduced `T=N/P`, `D=P-2yN`. The preceding SL2 checkpoint proved `P|A`; write

`A=bPZ`.

Equation `(PZ)'=1+3yNY` and the marked origin imply `Z(0)=0`, hence write

`Z=yK`                                                       (8)

with polynomial K. Then

`U=P K`.                                                     (9)

The determinant identity `P Y-2N Z=1` gives

`G=-2yN K`,                                                  (10)
`G-1=-P Y`.                                                  (11)

Indeed `G=F/y-U+1`, while `F=ZD-y`, and the same identities reduce it to (10).

Substitute (9)-(10) in the square equation (5). One obtains the exact polynomial Pell equation

`D K-y C^2=1`, `D=P-2yN`.                                  (12)

This is not merely a norm or residue condition: K is the actual common cancellation factor between A and `q^2+4by`. Explicitly,

`A=b y P K`,                                                 (13)
`q^2+4by=4b y D K`,                                         (14)
`q=2 sqrt(b) y C`.                                          (15)

Equations (13)-(15) reconstruct the reduced ratio

`(q^2+4by)/(4A)=D/P`.

Thus P and K partition the nonzero zeros of A into the denominator/pole part and the canceled numerator part, with all multiplicities retained.

## 3. The SAME K is constrained by the full differential residual

Substituting `Z=yK` into the reviewed exact residual

`P(PZ)'-6yN^2Z=P+3yN`

gives the linear first-order equation

`y P^2 K' + [P^2+y P P'-6y^2 N^2] K = P+3yN`.          (16)

Equations (12) and (16) are simultaneous. Their degree data are

`deg D=ell`,
`deg K=2d-ell-1`,
`deg C=d-1`.                                               (17)

The leading term of (16) is resonant because `6 theta^2=2d`; it therefore retains the canonical infinity termination problem rather than reducing to a trivial leading-degree contradiction.

The exact T-only square test in this stratum can now be stated without roots:

> Find a polynomial K of degree `2d-ell-1` satisfying the linear connection equation (16) such that `(D K-1)/y` is a polynomial square of degree `2d-2`, with the marked origin order inherited from q.

Conversely, given reduced P,N with the correct origin/infinity data, a K and C satisfying (12),(16), and the normalizations that make `q=2sqrt(b)yC` monic for some `b!=0`, equations (13)-(15) reconstruct A,q and the reviewed syzygy recovers the original square. Hence this is a full-equation compatibility test, not a local-prefix condition.

## 4. Immediate divisor consequences, stated without overreach

Equation (12) implies

`D | (1+yC^2)`.                                             (18)

This means `-1/y` is a square in the complete Artin algebra `C[y]/(D)`. Over C this is NOT by itself an arithmetic obstruction. Repeated roots of D impose the corresponding Hermite jet conditions and are retained.

Likewise (5)-(6) imply `U | G(G-1)`. The factors `G` and `G-1` are coprime. In the T presentation the pole part is exactly visible through

`U=PK`, `G-1=-PY`,

so the factor P lies on the `G=1` branch and the canceled factor K lies in U without being silently identified with P.

No conclusion such as squarefreeness of D, K, U, or C is asserted.

## 5. Why this is potentially stricter than ramification counting

Riemann-Hurwitz or polynomial-abc applied to (12) alone can at most count the ramification of the map `y C^2`; arbitrary complex squarefree factors of `1+yC^2` survive. The terminal content is that the chosen factor K must ALSO solve the independent-looking but equivalent-to-full-residual connection equation (16). Thus a valid obstruction must combine the Pell divisibility with the resonant differential termination, not count roots of (12) in isolation.

## Prediction before the next attack

For one-contact Laguerre profiles the pole data P,N already satisfy a finite recurrence. Equation (16) should determine K uniquely by infinity normalization; inserting that K in (12) may yield a lower-degree square/resultant condition than the existing `C0/O0` or `C3/O3` pair. If it merely reproduces those pairs, record the equivalence rather than claim a new exclusion.

For high contact mass, (12) is attractive because it does not name contacts at all: every collision is represented by the exact factors of P,D,K.

## Persistence decision

**FOLLOW THROUGH on the new path.** Next executable step: eliminate K between (12) and (16) to obtain the induced first-order equation for the square `C^2`, and test whether the square ansatz forces a strict valuation/degree condition beyond the reviewed R6 bounds. In parallel, specialize (12),(16) to the one-contact `v=0` Laguerre band to see whether its open coprimality pair collapses to a simpler square obstruction.
