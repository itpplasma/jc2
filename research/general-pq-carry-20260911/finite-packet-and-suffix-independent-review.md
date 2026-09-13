# Finite-packet and inversion-suffix review

13 September 2026. Independent controller review at commit
`1f414a95d157b598a5f718825de0e6132bea8f3e`. This records mathematical
evidence for the controller's scoped promotion in the source-reduction
wave; it is not a separate status dashboard or a regularity producer.

## Verdict and frozen inputs

PASS for the complete finite-packet theorem and its conditional detector.
PASS for the inversion suffix at its stated premises. The universal raw
block identities and canonical expansion are valid; the carry algorithm's
terminal quotient has a one-index presentation error, repaired below.

Reviewed Git blobs, in the same order as the named sources:

- `full-d-adic-block-calculus.md`: `14cdd8db2fcd90cf1dbbd893c233d7e209c5c3d2`.
- `canonical-d-adic-tail-normal-form.md`: `dd2e1cf49c06a3263531489e3db513f4692ce26a`.
- `finite-magnus-transverse-packet.md`: `b22606da017e1674c7e6581ff97c79b29ec4eb3b`.
- `docs/proof.md`: `cf49d2ef93d1ff293da5b1abb8a27fe7933c6619`.

The first three sources are under `research/general-pq-carry-20260911/`.
They were read in full, not inferred from their checkers or graph status.

## Raw blocks and canonical division

The approximate root removes exactly the D^(p-1) digit. Monic division
therefore gives p-1 digits of t degree less than beta, uniquely. The
multinomial expansion, mixed partial identities and weighted Euler identity
follow in the universal ring with independent digit variables. They do not
assert identities after forgetting quotient carries.

The Magnus index set must be bounded above, as it is for the actual packet
r<=q. For a raw negative block F_k, every contribution has
sum_h (p-h)nu_h=k+r and p-h>=2. Consequently

    deg_t F_k <= (beta-1)*floor((k+q)/2),
    deg_t(F_k*D^-k) <= (beta-1)*floor((k+q)/2)-beta*k.

This tends to negative infinity and proves the required coefficientwise
convergence and finite influence on each canonical block. It is a degree
bound for the whole numerator, not an inference from its D exponent alone.
To determine the first J canonical blocks it suffices to retain those k
with beta*k-(beta-1)*floor((k+q)/2)<=beta*J.

The canonical representative basis t^d*D^-k, 0<=d<beta, has disjoint
leading-degree intervals. Successively cancelling the largest remaining
t degree proves existence and uniqueness. It also proves the scalar
window and the polynomial-part identities without any later-tail deletion.

For the finite raw sum sum_(k=1)^M F_k*D^-k, set Q_(M+1)=0 and divide

    F_k+Q_(k+1)=D*Q_k+R_k,       k=M,...,1.

Then the exact telescoping identity is

    sum_(k=1)^M F_k*D^-k = Q_1+sum_(k=1)^M R_k*D^-k.

Thus Q_1, not Q_0, is the polynomial part at the terminal step of the
printed recursion. This fixes the indexing without changing any canonical
R_k, any scalar theorem, or the finite-packet proof. No separate repair
commit is justified for this presentation issue.

## Complete finite-packet extraction

For the literal unscaled A=P in the source chart, the inverse monic root
Z=A^(1/n) has t=Z+O(Z^-1), since A is depressed. At fixed Z,

    partial_z B = -J_zt(A,B)*t_Z/(n*Z^(n-1)).

This establishes the sign, the constant coefficients above exponent 1-n,
and the absence of a derivative contribution at exponent -n. The actual
source action gives b_i(zeta*z)=zeta^(-alpha*i)b_i(z). For constant b_i,
coprimality of alpha,beta forces beta|i. The exceptional integrated
constant at i=1-n has nontrivial character and vanishes. These are complete
root powers; no positive-part endpoint character argument is used.

The finite representative retains every r from -p through q. The free
a_(-p) is not deleted. Removing lower r preserves the entire scalar window
by actual Laurent order and the canonical expansion just reviewed. It does
not preserve arbitrary old tail budgets. The full bracket identity follows
from differentiating a function of P, not from a finite computation.

## Integral cover and exact detector

The gradient of P is nowhere zero by the original Keller identity. Thus
P=0 is reduced, and at every irreducible component Y^p-P is Eisenstein.
The degree-p cover is irreducible and smooth, with its literal plane field
as the fixed field of Y -> xi*Y. No coefficient or Keller-sheet cover is
identified with this group.

V=sum a_r Y^(r+p) is integral, since all exponents are nonnegative. Its
annihilator may have smaller degree; irreducibility is required only for
the full cover, not for the generated subfield of V.

For K=floor(q/p)+2, differentiation gives the printed falling-factorial
identity. Its zero modes are precisely p|r; every other exponent after
K derivatives is negative and distinct. Hence one-divisor regularity is
equivalent to absence of all noncomposition modes. Grouping exponents modulo
p proves the equivalent plane-field criterion, using transcendence of P
to prevent cancellation among its distinct integer powers. Composition
alone contradicts the nonzero scalar or the original Jacobian.

This implication supplies no regularity producer. The genuine automorphism
control in the source was checked and does have the asserted pole.

## Original polynomial inverse suffix

The algebraic-independence proof uses a least-degree polynomial relation
and the invertible original Jacobian. The relative presentation then proves
etaleness and flatness. For coprime f,g in R, flatness makes multiplication
by g injective on S/fS; g*(f/g)=f implies f/g=fu and therefore gu=1.
The unit group of C[x,y] forces g constant. This proves S intersect K=R
without assuming faithful flatness or properness.

When mu=1 this intersection puts x,y in R. The two source inverse equations
follow by construction; injectivity of substitution proves the two target
inverse equations separately. The printed affine transport directions are
correct, including the warning about the incorrect converse formula.

The trace-dual proof of finiteness of the actual normalization uses an
integral K-basis and normality of R. Its inclusion in S follows from
normality of S. Zariski's Main Theorem applies to the quasi-finite separated
birational map from the original source, giving the open immersion after
finite birational descent to normality. The dimension-two normal carrier
is Cohen-Macaulay, so the stated equal dimensions allow miracle flatness.

Under the separate, unproved preservation hypothesis D_i(A) subset A,
trace compatibility makes the discriminant ideal stable under both target
derivatives. A nonzero derivative-stable ideal in C[P,Q] contains a
constant. The resulting finite-etale cover is connected, so simple
connectedness of the complex plane gives one sheet. This argument does
not assume the preservation hypothesis from D_i(S) subset S.

The classical input scopes were checked directly at Stacks tags 082K,
00R4 and 0BJF on 13 September. They supply, respectively, quasi-finite
separated factorization, miracle flatness, and the finite-locally-free
discriminant criterion. They are not new results proved by this project.

## Evidence and nonclaims

The existing finite-packet checker passed: eight canonical-window states,
162 source/chart cases and 13,158 transverse monomial checks, with resultants
and genuine automorphism controls. Those finite tests are supplementary;
the arbitrary-parameter arguments above carry the review.

No unrestricted residual elimination, transverse regularity, cusp
reduction, historical priority or formal proof-assistant certification
follows from this review. The older superseded primitive and fixed-tuple
AUTHOR PROOF notes were not independently reviewed by this record.
