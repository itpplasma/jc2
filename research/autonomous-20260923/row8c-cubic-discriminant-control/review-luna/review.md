# Fresh independent review (Luna): cubic discriminant control

**Verdict: PASS WITH SCOPE.** I independently checked the frozen proof at base
`c2defdd1fc577e92ab70a1f9e5265fe0cca2394b` (proof SHA256
`29798144343e57c4418672e5d853e975afb302d9e5901ea8fa77f460cf30cb54`, patch
SHA256 `e3716fbce3e2ddebe267d07715984023cf7e06e0fb32c54a7575367cfd106a1c`).
The displayed example is a polynomial automorphism with constant Jacobian, and
its generic cubic discriminant is nonsquare over both stated function fields.

## Reconstruction

For `P=f+u^3+u`, `Q=u`, the Jacobian matrix in source coordinates `(f,u)` is
`[[1,3u^2+1],[0,1]]`, with determinant `1`. The proposed inverse is
`G(p,q)=(p-q^3-q,q)`. Substitution gives

`G(P(f,u),Q(f,u))=(f,u)` and `F(G(p,q))=(p,q)`, where `F=(P,Q)`.

Thus both inverse compositions hold coordinatewise, giving all four scalar
identity equations. In particular this is stronger than merely a Keller pair.

The generic-fibre polynomial is `u^3+u+(f-t)`. For a depressed monic cubic
`u^3+pu+q`, the discriminant is `-4p^3-27q^2`; here it is
`-4-27(f-t)^2`. Over `C(f,t)`, set `v=f-t`. The two roots of
`-4-27v^2` are distinct, so the corresponding prime divisors have valuation
one. A square in the rational function field has even valuation at every
prime divisor; hence this discriminant is not a square, nor a nonzero constant
times a square. The same argument with `v=f` proves the assertion over `C(f)`.

## Scope and consequence

This retires precisely the unrestricted implication proposed for FA/13 §5(2):
that a cubic output with a polynomial Keller mate forces its `u`-discriminant
to be square up to constants. The control has an actual polynomial inverse,
so weakening the premise from automorphism to Keller pair cannot rescue that
general implication.

The example does not satisfy a marked row-8c source contract: it supplies no
E1/N valuations, selected missing-prime data, or same-missing-prime condition.
Accordingly it does not refute a cubic discriminant theorem that explicitly
uses those additional hypotheses, establish that the residual row-8c source
has this form, or close row 8c or JC2. There is no invalid bridge in the
stated control; the boundary drawn in the proof is correct.
