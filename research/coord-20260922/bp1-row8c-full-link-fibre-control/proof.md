# Full-link linking obstructs a component-fibre shortcut

24 September 2026. **AUTHOR CONTROL; fresh independent review required.**
Base `9833100cfd91b0b2f50887dc1ccfa1c29bc9bd06`. This is a
same-normalizer control, not an original-plane Keller source or a Q54
fibre identification.

## Exact setup

Use the reviewed connected Kummer normalizer of `z^3=f_0 f_1` over
two distinct nodal degree-(2,3) cubics. In one affine chart let

    f_0 = y^2 - x(x+1)^2,
    f_1 = (i*y-c*(x+1))^2 + x(x+1)^2,
    c not in {0,2,-2}.

The component `C={f_0=0}` has normalization and a polynomial normal
frame

    gamma(w)=(w^2,-w^3-w),
    n(w)=(1,-3w/2),
    det(gamma'(w),n(w))=1.

The reviewed same-normalizer control supplies two distinct actual
index-three residue-one primes above the two cubics, with local `J=1`
charts on the etale open. It does not supply a global original `A^2`
source, a split E chart, or a marked Q54 boundary map.

## Full-link winding calculation

Substitution gives the exact polynomial identity

    f_1(gamma(w))=c*(w^2+1)^2*(c+2*i*w).             (1)

For fixed sufficiently small positive transverse `z`, put
`lambda_R(theta)=gamma(R*exp(i*theta))+z*n(R*exp(i*theta))` at large
`R`. Direct expansion gives

    deg_w f_0(gamma+z*n)=2,
    leading coefficient = -z*(3*z+4)/4,
    deg_w f_1(gamma+z*n)=5,
    leading coefficient = 2*i*c.

Choose `R` beyond all finite zeros and then the thin section radius
so the loop avoids both cubics. Its linking vector with the complete
divisor `D=C union {f_1=0}` is therefore

    ell(lambda_R)=(2,5).

The positive normal meridian `m_C` links only `C` once, so
`ell(m_C)=(1,0)`. The reviewed nodal same-prime component-knot
framing is `h_C=lambda_R*m_C^4`, hence

    ell(h_C)=(6,5).                                (2)

Now take the large weighted loop

    eta(theta)=(R^2*exp(2*i*theta),
                -(1+epsilon)*R^3*exp(3*i*theta)),

with `epsilon>0` fixed. The leading terms of `f_0(eta)` and
`f_1(eta)` have degree six and nonzero coefficients respectively
`+epsilon*(epsilon+2)` and `-epsilon*(epsilon+2)` times `R^6`.
For sufficiently large `R` the full-link vector is

    ell(eta)=(6,6).                                (3)

Every integral slope `m_C^a*lambda_R^b` on the thin component torus
has vector `(a+2*b,5*b)`. There is no such slope with vector `(6,6)`,
because `5*b=6` has no integral solution. In the abelianization
`H_1(A^2\D;Z)=Z^2`, equations (2)--(3) differ by the meridian of the
second component. A connector conjugation leaves this abelianization
unchanged. Thus the global weighted loop cannot be substituted for the
component-knot fibre on that torus by a change of whisker.

The Kummer character sums the two linking coordinates modulo three.
It sends `h_C` to exponent `11=2 mod 3` and `eta` to exponent
`12=0 mod 3`, so even their actions on its three sheets differ.

## General test and scope

For a complete divisor `D=C union D_1 union ... union D_r`, choose a
large parameter circle avoiding every `D_j` and then a transverse
radius small enough that its section loop is homotopic, under each
`g_j`, to `g_j(gamma(t))` on that circle. Put
`I_j=deg_t g_j(gamma(t))` for a reduced equation `g_j` of `D_j`.
The section and slope linking vectors are

    ell(lambda_R)=(2,I_1,...,I_r),
    ell(m_C^a*lambda_R^b)=(a+2*b,b*I_1,...,b*I_r). (4)

The `2` is the explicit degree-(2,3) component-section framing, not a
claim for arbitrary components. Equation (4) is only a necessary
abelian peripheral test. A successful actual row-8c/Q54 adapter must
first locate both actual primes and compute the complete target-link
vector of the Q54 fibre in one source-preserving boundary map. It must
then supply the stronger based connector identification. This control
shows why component-only winding or equal prime indices cannot supply
that map. It proves no row-8c or JC2 exclusion.

Sources at the frozen base:

- `research/coord-20260922/bp1-row8c-joint-prime/m-node-isolation.md` and `review-node-control-luna/review.md`.
- `research/coord-20260922/bp1-row8c-nodal-transport-repair/proof.md` and `review-luna-max/review.md`.
- `research/autonomous-20260923/row8c-two-level-transport-low/proof.md` for the distinct Q54 witness and its unfilled source adapter.
