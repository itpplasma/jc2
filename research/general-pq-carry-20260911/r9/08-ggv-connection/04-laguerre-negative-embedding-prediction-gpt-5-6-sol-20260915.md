# R9-08 prediction checkpoint: negative embedding of the Laguerre band

Status: PREDICTION / algebraic observation before finite experimentation.

For the one-contact next band `s=2k-2` and the `v=0` Laguerre reduction, put

`A(x)=L_s^(theta-s-1)(x)`, `B(x)=L_s^(theta-s)(x)`,
`theta^2=k-1/3`.

Use the explicit finite coefficient formula

`L_s^a(x)=sum_{j=0}^s (-1)^j binom(s+a,s-j) x^j/j!`.

Under the real embedding `theta<0`, we have

`B(x)=sum (-1)^j binom(theta,s-j)x^j/j!`,
`A(x)=sum (-1)^j binom(theta-1,s-j)x^j/j!`.

For real `c<0`, `binom(c,r)` has sign `(-1)^r`. Since `s=2k-2` is even, EVERY coefficient of both A and B is strictly positive under the negative embedding.

This is stronger information than was used in the R8 Laguerre note. It does not by itself control nonreal delta.

## Predictions to test next

L1. The zeros of A and B under the negative embedding may all lie in the open left half-plane, possibly with an interlacing/Stieltjes quotient `A/B`. If true uniformly, the contact equation C0 could constrain a common C0/O0 root to a half-plane incompatible with the origin equation.

L2. If Hurwitz stability fails already for small k, the weaker property to test is whether the rational logarithmic derivative `delta B'/B` maps the right half-plane to a region excluding the C0 value. This can sometimes follow from positive-real root location even when full interlacing fails.

L3. If neither root-location property survives, abandon real-embedding analytic arguments: arbitrary complex common roots make coefficient positivity inert. Then seek an exact Euclidean remainder / resultant recurrence instead.

Finite checks will be treated only as falsifiers for L1-L2, never as all-k proof.

## Persistence decision

**FOLLOW THROUGH** on fallback B. Next executable step: test L1-L2 at small k using exact/high-precision root computation, then either prove the surviving root-location statement algebraically or pivot to a recurrence/resultant identity.
