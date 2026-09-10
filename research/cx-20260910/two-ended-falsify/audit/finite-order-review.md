# Independent audit of the finite coefficient order

VERDICT: PASS

REVIEWED SCOPE: Sections 1–4 of `finite-order.md`, SHA256
`3fb338c1a0057d214132daad61f262e2da7e987061b16b79143288894e93daa7`,
with recorded base `cbd911a0090748908c5a4455c8ce313c60aa761a`.
The accompanying checker digest was independently verified as
`7f8df64d1bc976a126f0b39b1a86115f8deecb86012331c97410399cb04fbeee`.
This audit treats the scalar-tail, strip, exact-field and original-descent
inputs as hypotheses; it is not an independent audit of those upstream papers.

FIRST BAD BRIDGE: none in the reviewed scope.

EVIDENCE:

1. Put K=C(X), E=C(x). The compositum of F=C(X,h_j) with C(sigma)
   is C(z) by the exact-field hypothesis. Its degree over C(sigma) is L,
   so [F:K]>=L. Since F is contained in E and [E:K]=L, F=E.
   The R-submodule O of B is finite because R is Noetherian, and is free
   because it is torsion-free over the PID R. Integrality and the common
   fraction field give the claimed normalization.
2. For the determinant inclusion, localize to K and split E. The generator
   differences distinguish any two distinct embeddings because the h_j
   generate E over K. Thus the divided-difference determinant has only
   diagonal entries in the split tensor product. Its diagonal value at
   an embedding is that embedding of Delta. Contracting the first factor
   with Tr(a·) therefore has value a Delta in each second-factor embedding.
   Before localization the contraction belongs to O, since a belongs to
   its trace dual. This proves Delta O^vee subset O without any endpoint
   complete-intersection assumption.
3. Inclusion B^vee subset O^vee gives x^(N-L+1)B subset O. A negative
   exponent is impossible since O subset C[x]; hence N>=L-1. This also
   confines B/O to x=0 and makes its conductor a power of x. At X=0
   the inclusion determinant has valuation d, the normalization trace
   determinant has valuation L-1, and multiplication by Delta has
   determinant valuation N. Consequently the quotient lattice has length
   N-(L-1+2d), as claimed. There is no hidden factor L in this formula:
   Norm(x) is a nonzero constant times X.
4. The last completed-normalization sentence is valid, with the following
   useful detail made explicit. Write O_hat for the X-adic completion in
   C[[x]], and S=O_hat[f,g]. It is a C[[X]]-submodule of the finite module
   C[[x]], hence finite and closed in the X-adic topology. A marked row
   h=f-f(0) or g-g(0) with nonzero linear coefficient has formal inverse
   x=psi(h). Its polynomial partial sums belong to S and converge X-adically,
   so x belongs to S. Since C[[x]]=C[[X]][x], S=C[[x]]. No polynomial
   inverse of the original two-variable map is inferred.
5. Independent symbolic differentiation of the displayed three full-tail
   equations gives zero after the stated substitution and determinant
   27*x^25/1024. The other four controls also agree directly: the normal
   branch has determinant -X^5; the cusp determinant has order 8; its
   doubled presentation adds order 12; and the non-Gorenstein example
   has determinant 3*x^8. Numerical checks supplement the argument and
   are not its proof.

REPLACEMENT ARGUMENT: none required. The closure argument in item 4 is an
expansion of the existing proof, under its existing hypotheses.

CONDITIONAL SUFFIX THAT SURVIVES: the identity and conductor containment hold
for any finite order with the stated field and monomial determinant data;
marked rows with a nonzero linear coefficient normalize its completion.

UNNECESSARY DEPENDENCIES: The degree upper bounds on h_j, proper-power ends,
and Keller geometry are unnecessary for the order/trace-dual identity once
the algebraic hypotheses are given. Only the marked-row result uses the
original Jacobian at the origin. Gorensteinness is unnecessary for the
main identity; it is needed only for the optional c=2d specialization.

NON-CLAIMS: No JC2 proof, residual-sector exclusion, equality e=0, actual
inverse-sheet conductor formula, or independent validation of the upstream
strip and exact-field arguments follows from this audit. The full-tail
control remains outside the admissible residual sector.

REOPENING CONDITION: The route to exclusion needs a new bound on the
presentation-dependent quotient Delta O^vee subset O using full original
descent and the second end. The reviewed identity supplies no such bound.

External source checks: Stacks Sections
[49.6](https://stacks.math.columbia.edu/tag/0BVK),
[49.8](https://stacks.math.columbia.edu/tag/0BW0), and
[49.12](https://stacks.math.columbia.edu/tag/0BWB) were opened and their scope
checked. The determinant contraction and length argument above were
reconstructed directly; no external proof prose or implementation was copied.
