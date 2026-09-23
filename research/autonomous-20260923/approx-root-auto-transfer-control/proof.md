# Exact control: an approximate root does not automatically transfer a Keller mate

**Scope.** This is a no-go for an automatic algebraic replacement in FA/15
section 5(2), not an exclusion of a noninvertible source or of the marked
row-8c chart. The carrier is the original polynomial plane `C[f,u]`.

Put `U=u^2+f`, `H=U^2+u`, `P=H^2+U`, and `Q=H`. The triangular maps
`(f,u)->(U,H)` and `(U,H)->(P,Q)` have Jacobian one, so `(P,Q)` is a
polynomial automorphism with `J_(f,u)(P,Q)=1`. Their displayed inverses are
`U=P-Q^2`, `u=Q-U^2`, and `f=U-u^2`, proving both compositions directly.

In the `u`-degree filtration, `deg_u(U,H,P,Q)=(2,4,8,4)`. Since `H` is monic
of `u`-degree four and `P-H^2=U` has degree two, `H` is the monic quadratic
approximate root of `P` in `u`. The automatic replacement `(H,Q-H)` is
`(H,0)` and has zero Jacobian. If “residual” means the error in the square,
`(H,P-H^2)=(H,U)` is Keller with determinant `-1`, but its `u`-degrees are
`(4,2)` and have gcd two, so the reviewed coprime-degree theorem does not
apply. The lawful target shear `P-Q^2=U`, paired with `Q=H`, does give a
Keller pair of degrees `(2,4)` and is an automorphism.

Thus the approximate root and its residual do not *automatically* furnish a
coprime-degree Keller pair. A composite-degree descent needs a specified
polynomial transformation of both outputs that preserves their constant
Jacobian and lowers the reduced source degree. This tame control does not
refute a stronger lemma using the hypothetical noninvertibility or exact
row-8c markings. It also does not rule out the full coupled odd-Magnus route.
