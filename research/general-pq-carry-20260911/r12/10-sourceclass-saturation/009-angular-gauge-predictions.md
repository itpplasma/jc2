# Predictions before the angular-gauge normal-form checker

Date: 2026-09-16. Status: frozen predictions only.

P1. For any formal series `c(T^-1)` with zero constant term, the contact-side
map

    (Z,T) -> (Z+c(T^-1), T)

preserves `T^(S-1) dZ wedge dT` exactly and leaves the normalized terminal
eigenfunction `T^-H` unchanged.

P2. Its weighted symplectic flux is represented by

    C*T^(S-1)c(T^-1)dT.

Every monomial `c_j T^-j` is Hamiltonian for `j!=S`, with primitive
`C*c_j*T^(S-j)/(S-j)`.  The unique non-Hamiltonian angular-translation
monomial is `j=S`, with residue `C*c_S dT/T`.

P3. After the polynomial-descent flux equation of note 006 has killed the
`j=S` coefficient, every formal straightening admits a unique contact-side
angular translation gauge in which the coefficient of `z^0` in every
positive-order Z-row is zero.  This gauge operation never changes T.

P4. Applying the gauge recursively changes higher Z-rows through substitution
of T, but a triangular coefficient recursion determines one and only one
`c_j` at each order.  Finite-jet tests recover the chosen constants and leave
all T coefficients byte-for-byte unchanged.

P5. The complete original-image/endpoint equations are NOT asserted invariant
under this gauge.  They must be transported if the gauge is used inside H9.
The safe conclusion is narrower: rationality/nonrationality of `T^-H` is
independent of all constant angular modes other than the already excluded
row-S flux.
