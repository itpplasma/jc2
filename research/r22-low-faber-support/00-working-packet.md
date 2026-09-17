# R22 low Faber/native-support working packet

17 September 2026. Luna worker packet. This is a finite associated-graded
support calculation, not a closure of the RNS equation.

TERMINAL CLAIM: exclude every polynomial nondivisible RNS Keller pair, or
produce one with an exact noninvertibility certificate.

ESTABLISHED: in the monic shear `x=X+Y`, `y=Y`, a polynomial Keller mate has
the scalar Faber form `Q=sum_m c_m Phi_m(P)` at the reviewed AUTHOR-PROOF
scope. For an RNS corner with `g=u+v`, `P` has top homogeneous form
`((X+Y)^u Y^v)^r` and `Q` has native rectangle
`0<=deg_x<=su`, `0<=deg_y<=sv`, with the `(su,sv)` coefficient nonzero.

FIRST GAP: the scalar Faber form has not been intersected with the complete
native rectangle. The first cheap layer is its associated-graded, highest
total-degree support. It may force scalar channels to zero, but it cannot by
itself prove the lower-degree support equations or the Keller equations.

FALSIFIER: direct positive-part construction of `Phi_m(P)` disagrees with the
predicted top homogeneous form; or a nonintegral top form has no forbidden
rectangle monomial in a case where the arithmetic prediction says it does.

FORBIDDEN INFERENCES: a finite associated-graded support count is not the
full scalar-Faber/native-support intersection; a surviving scalar mode is not
a Keller mate; and a fixed degree pair does not imply unrestricted RNS
closure. The prior raw arbitrary-`e_j` low-system solve is deliberately not
used after the controller pivot.

CHECK: derive the top form symbolically, predict its native support, replay it
against direct exact Faber extraction at a smaller tuple, and enumerate all
ordered unequal positive splits with `g=16` for `(r,s)=(2,3)` and `(3,5)`.
