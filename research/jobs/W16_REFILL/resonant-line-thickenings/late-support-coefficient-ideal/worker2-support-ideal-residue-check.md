# Worker 2: support ideal and residue check

**Disposition: conditional full-array exclusion verified.** For fixed admissible
`m,h,k` and endpoint data, the support/power/Jacobian rows have no complex
solution with `kappa != 0` and the original polynomial pair in
`C[s,t]`. This checks the support-ideal/residue bridge; it does not assert
actual chart admission or universal coverage of other profiles.

The support maximum must be taken over every nonzero monomial in the three
finite arrays, with zero included. If its value is at most `1/2`, each term
already satisfies `2v+i >= 2e` for its array endpoint `e`. If it is greater
than `1/2`, the endpoint terms and the termwise sign check in
`support-maximum-audit.md` give initial forms of exact weights
`mh,mk,rho`; at least one initial form has a second monomial. The full power
identity has strictly higher remainder weight by `D(r-1/2)>0`, and the
Jacobian forcing has weight greater than the possible left weight by `r`.
Weighted Euler therefore gives
`(2-1/r)(rho F_x H-mh F H_x)=0`. In this branch the factor is nonzero.
The two initial-form identities force
`F=alpha T^(mh), V=beta T^(mk), H=gamma T^rho`, where `T=x+bz` and
`b != 0`; homogeneity gives `r=1`. These steps use both coprimalities
`gcd(h,k)=1` and `gcd(m,rho)=1`.

The shear `x=y-bz` preserves both full identities: the added terms in the
`z` derivatives cancel in the Jacobian expression. Recomputing the support
maximum over the complete sheared arrays, a value above `1/2` would force a
non-pure term on their least-degree face, while the shear made those forms
the pure powers of `y`. Thus every term satisfies `2v+i>=2e` after the
shear (and this conclusion is immediate in the original coordinates in the
`r<=1/2` branch).

Set `y=Yz^2`, `t=1/z`. Each term of `P` or `Q`, including its source factor
`t^(2e)`, then has nonnegative `z` exponent. Hence the unchanged functions
extend as polynomials in `(Y,z)`. Since the original pair has
`J(P,Q)=kappa`, the polynomial one-form
`P dQ-kappa*s dt` is closed and has a polynomial primitive on affine two
space. Restrict its pullback to `Y=0`. The `P dQ` term is a polynomial
differential in `z` and the primitive restricts to a polynomial, so both
have zero residue. Since `s=a-bz` there,
`s dt=(-a z^(-2)+b z^(-1))dz`; its residue forces `kappa*b=0`.

In the `r>1/2` branch this contradicts `b != 0`. In the `r<=1/2` branch
take `b=0` from the outset; the boundary values `P(a,1/z),Q(a,1/z)` are
polynomials in `z` by extension and in `z^(-1)` because the original pair
lies in `C[s,t]`. They are constants. Both `t` derivatives vanish on
`s=a`, contradicting the same constant Jacobian `kappa != 0`.

Thus the full support/power/Jacobian subset is already impossible under the
reviewed endpoint adapter. The literal `I` rows remain imposed on the
unchanged pair; only their consequence `P,Q in C[s,t]` enters the final
boundary argument. No translated pair is assigned new source membership.
The finite first-support relation and the displayed finite second-row
calculation are not used.
