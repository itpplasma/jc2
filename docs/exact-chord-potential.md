# Polynomial potential on the collision space

Author derivation, 9 September 2026, based on `4442c5c`; independent review
pending. JC2 remains open. This calculation repairs the alleged absence of
a global primitive in the source-line approach.

## Global formula

Let `F=(P,Q)` be the actual polynomial map on `U=C^2`, with
`Jac(P,Q)=kappa != 0`. There is a polynomial `R` satisfying

    dR = Q dP - kappa y dx.

Indeed, set `A=Q P_x-kappa y` and `B=Q P_y`. The Jacobian identity gives
`A_y=B_x`, and the polynomial

    R(x,y) = integral_0^x A(s,0) ds + integral_0^y B(x,t) dt

has the required derivatives. All integrals here are polynomial
antiderivatives over the characteristic-zero ground field.

On the entire affine fiber product `W=U times_F U`, with endpoints `p,q`, put

    h(p,q) = (x_p-x_q)(y_p+y_q)/2 + (R(p)-R(q))/kappa.

This is a regular function, antisymmetric under endpoint interchange and
zero on the diagonal. Equality of the two target coordinates gives

    dh = [(x_p-x_q) d(y_p+y_q) - (y_p-y_q) d(x_p+x_q)]/2.

On the nonvertical chord chart write
`p=(t,at+b)`, `q=(u,au+b)`, `v=t-u`, and `w=(t+u)/2`. Then

    dh = wv da + v db.

Thus the closed chord form has a global polynomial-endpoint primitive.
No vanishing of the first cohomology of the collision space is needed.
Along the straight source segment from `q` to `p`, the same formula is

    h(p,q) = (1/kappa) integral_[q,p] Q dP.

The image segment is a closed path. Complex symplectic action has no
positivity implication that would force its endpoints to agree.

## Coordinate invariance and composition

The potential is unchanged by every polynomial target automorphism. To
see this, write that automorphism as `alpha=(A(u,v),B(u,v))`, with constant
Jacobian `c != 0`. The polynomial target form

    B dA/c - v du

is closed, so equals `dT` for a polynomial `T`. For the transformed Keller
pair the constant Jacobian is `c kappa`, and its source primitive satisfies

    R'/ (c kappa) - R/kappa = T(F)/kappa + constant.

The right side takes equal values at collision endpoints. Thus `h'=h` on
the same fiber product. In particular, a Kaliman target change preserves
this potential as well as the finite normalization.

There is also an exact composition law. Put `S=R/kappa+xy/2` and
`omega(p,q)=x_p y_q-y_p x_q`. Then

    h(p,q) = S(p)-S(q) + omega(p,q)/2,
    h(p,q)+h(q,r)-h(p,r) = det(q-p,r-p)/2

whenever all three endpoints have the same image. The second identity
follows by cancellation of the three `S` terms. The defect from an additive
cocycle is precisely the oriented source triangle area. Subtracting the
area term already gives the polynomial coboundary `S(p)-S(q)`; an unknown
additive primitive is therefore not the remaining obstruction.

## Escaping endpoint valuations

Consider a component of the off-diagonal fiber product and the normalization
of the first endpoint plane in its function field. At a boundary prime
divisor let the first endpoint stay finite while the second has expansions

    x_q = a z^(-m) + higher-order terms,
    y_q = b z^(-n) + higher-order terms,

where `a,b` are nonzero residue-field elements and `m,n>0`, `m != n`.
In the completed discrete valuation field choose a coefficient field and
differentiate with respect to `z`. The functions of the first endpoint are
regular, so

    d(R(q)/kappa) = (Q(p)/kappa) dP(p) - y_q dx_q

has leading term `mab z^(-m-n-1) dz`. Consequently

    R(q)/kappa = -mab z^(-m-n)/(m+n) + higher-order terms.

The mixed products with the finite endpoint have smaller pole order than
`m+n`. Substituting into the formula for `h` gives

    h = (m-n)ab z^(-m-n)/(2(m+n)) + higher-order terms.

In particular `ord(h)=-(m+n)`. This is conditional on that actual valuation;
it does not assert its existence. Equal pole orders and nonpositive pole
orders are outside this calculation. Exactness of `dh` is compatible with
this pole: the derivative of a rational function has zero residue.

## Remaining global step

The diagonal is closed because `F` is separated and open because `F` is
etale. The off-diagonal part is therefore also affine and clopen in `W`.
Vanishing of `h` on the diagonal imposes no vanishing condition on the
other components.

Endpoint traces do not automatically repair the boundary. Write
`S=R/kappa+xy/2`, `mu=[C(x,y):C(P,Q)]`, and
`tau_f=Tr_{C(x,y)/C(P,Q)}(f)`. Summing over all generic second endpoints,
including the diagonal, gives directly

    Tr_q h = mu S(p) - tau_S(F(p))
             + [x_p tau_y(F(p))-y_p tau_x(F(p))]/2.

These traces are rational functions. Their polynomial descent remains
unproved, and different poles can cancel in a trace. The missing producer
is an actual boundary exclusion or another global argument excluding
off-diagonal components. Neither an unknown primitive nor unknown residues
remain valid descriptions of this gap.

## Provenance

The controller derived the primitive and target invariance directly from
the polynomial Jacobian identity; the Astra-low endpoint worker derived
the composition, valuation, and trace formulas from that primitive. The scratch evidence is
`meta-audit-evidence/exact-chord-potential-astra.md` in the parent workspace.
No external literature theorem or proof text is imported for these
calculations. No historical novelty or independent certification is claimed.
