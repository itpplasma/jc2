# Zero-root first-face audit: working packet

17 September 2026. Mode: FALSIFY, then REPAIR. Terminal verdict remains OPEN.

TERMINAL CLAIM: Under the exact hypotheses of the shared signed-face adapter,
prove that `C(X)=H_E(X,1)` has a nonzero complex root, or exhibit an admissible
RNS signed face with `C=c X^h`. This only decides
`R20_ZERO_ROOT_FACE_GAP`; it does not decide split clusters at nonzero roots or
the unrestricted Jacobian conjecture.

ESTABLISHED: For a polynomial Keller pair in the RNS survivor, the first
positive signed slope is common; with primitive weight `(A,-B)` its initial
forms are `f=H_E^r` and `g=H_E^s` in `C[x,y]`. The northeast monomial of
`H_E` is `x^u y^v`. The source-line input gives a nonzero support coefficient
of `P` at `(0,j_0)` with `1 <= j_0 < rv`. The first slope `rho=A/B` is the
minimum of `(rv-j)/(ru-i)` over support points of `P` with `i<ru`.

FIRST GAP: The existing checker proves only that a *genuine two-term*
polynomial is not an `r`-th power. It has not proved that the signed form `f`
has exactly two terms, and general powers `H_E^r` may have many terms. The
needed implication is instead that the minimizing support point makes `f`
nonmonomial, whence `H_E` is nonmonomial, and that specialization `y=1`
cannot merge its distinct signed-weight monomials.

FALSIFIER: An exact support set satisfying the rectangle, source-line and
primitive signed-weight hypotheses for which `f=H_E^r` is nonmonomial but
`H_E(X,1)=cX^h`; or two distinct monomials of one `(A,-B)`-homogeneous
polynomial that acquire the same `X` exponent after `y=1`.

FORBIDDEN INFERENCES: `at least two terms` does not mean `exactly two terms`;
a finite binomial-coefficient test is not a universal perfect-power proof;
the ordinary leading monomial `x^u y^v` is not the whole first signed form;
zero coefficients cannot be divided by; and excluding the zero-root-only
case does not supply total ramification or close `R20_HGEN_GAP`.

CHECK: Give an all-support proof. Add an exact enumerative checker that builds
primitive signed-weight polynomials with arbitrary zero coefficient strata,
raises them to several coprime RNS powers, independently recovers the first
slope from the expanded support, and verifies that specialization has a
nonconstant residual factor in every admissible case. Only the
source-line-free monomial control may remain zero-root-only. Keep a direct
symbolic oracle for injectivity of the exponent projection on a signed-weight
line and a hostile `r=1`/monomial control.
