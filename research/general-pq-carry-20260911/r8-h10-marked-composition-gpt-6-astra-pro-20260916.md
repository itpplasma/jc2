# R8-6: polynomial composition inherits all three H5 marks

**AUTHOR PROOF; independent review pending.** Work over C, in the literal
H5 embedding of the reviewed R6 system (18). Fix c != 0 and a monic
H(z) of degree six with ord_(z=0) H = 1. The two outer faces, polynomial
plane descent and the entire finite H^h face are hypotheses. They are
satisfied by both requested A roots and by B. No source equation is
assumed in Theorem 1. The requested nonzero-source A/B emptiness is OPEN.

## Working packet and provenance

TERMINAL CLAIM: system (18) has no point with c*kappa != 0, for every
A: n=4m-1, m>=2, and B: 2n=5m-1, odd m>=3.
ESTABLISHED: R6 Theorems 1--3 and their independent conditional review;
R7's common-coefficient system, composition gauge and source-rank note.
FIRST GAP: the full-column-rank, non-composite F source-cokernel problem;
the determinant of the coefficient transfer does not decide it.
FALSIFIER: a marked F=A(W) with deg A not dividing m, or a normalized W
failing a prescribed face, finite order, or actual plane descent.
FORBIDDEN: generic coefficients, independent endpoint germs, dropping G,
finite checks imply all indices, uniqueness implies source impossibility.
CHECK: check_r8_h10_composition_strata.py, exact SymPy, no Groebner basis.

Branch: worker/r8-h10-families-gpt-6-astra-pro-20260916; initial main
5d318ba7f4a2e9122596464bc1573449ae78a9a3. The subsequent family-C review
controller-uniform/reviews/r7-h10-family-c-three-notes-opus.md is consumed,
not reproved: C is closed at its stated scope. Its unsupported general
surplus-index statement is not used. The current A/B first gap is unchanged.

All paths cited below are relative to research/general-pq-carry-20260911/.
R6 means r6-h10-two-endpoints-gpt-6-astra-pro-20260915.md, its
-first-source-jets.md companion, and the independent review
controller-uniform/reviews/r6-h10-two-endpoints-astra-opus.md (H1)--(H3).
R7 means r7-h10-explicit-family-systems-gpt-6-astra-pro-20260915.md and
r7-h10-source-rank-gpt-6-astra-pro-20260915.md. Neither its centralizer
lemma nor its source-rank theorem is claimed as a new result here.

## 1. The marked spaces

Write S_h(H,c) for the affine space of polynomials P in C[x,y] with

    supp(P) subset {(i,j)>=0: 2i-j<=6h, 2j-3i<=6h}.

In x=u*t^2, y=t^-1, put P=sum_l P_l(u)t^l. The prescribed marks are

    P_(6h)(u) = [u^3(u-1)^15]^h = R(u)^h;
    [u^(6h+2l)] P_l(u) = [z^l] K_c(z)^h, every l;
    delta^(3h) P((1+delta)*z^2/delta^6,delta^3/z)
           in C[delta,z,z^-1], with value H(z)^h at delta=0;
    K_c(z)=(z-c)^6(z-4c)^3/z^3.                         (1)

The last polynomial has finite delta degree; it is not a freely chosen
formal germ. R6 Theorem 1 gives the exact parametrization, including
every zero row. The coefficient at x^(18h)y^(30h) is one. This is the
unique monomial at maximum x degree 18h and maximum total degree 48h.
Indeed the polygon inequalities give i<=18h and, at equality, j=30h.
Its dimension at fixed H,c is N_h=(69h^2-13h)/2 by R6 Theorem 2.

## 2. Composition-index divisibility and inherited faces

**Theorem 1.** Suppose F in S_m(H,c) and F=A(W), with W a nonconstant
plane polynomial and A a univariate polynomial of degree d>=1. Then

    d divides m.                                        (2)

After an invertible affine change of W, one can and shall arrange that
A is monic with zero T^(d-1) coefficient. Put r=m/d. Then

    W in S_r(H,c).                                      (3)

Conversely, every W in S_r(H,c) and every monic A of degree d give
A(W) in S_(rd)(H,c). Lower coefficients of A, including zeros, are free.
In particular EVERY member of S_1(H,c) is non-composite.

*Proof.* Apply the actual finite substitution in (1). If the delta
valuation of W were nonnegative, that of A(W) would be nonnegative.
But F has valuation -3m. Thus W has a negative integral valuation,
say -a, and the leading term of A(W) comes from its degree-d term alone.
Consequently da=3m. Let W_0(z) be the nonzero leading Laurent polynomial
in z. For the leading coefficient alpha of A,

    alpha W_0(z)^d = H(z)^m.

Take orders at z=0 in C(z). Because W_0 is a Laurent polynomial its
order is an integer; because H has order one, d*ord_0(W_0)=m.
This proves (2), not just d|3m, without a coefficient-dependent pivot.
It also gives a=3r and W_0 a nonzero scalar multiple of H^r.

For each of the two weight vectors (2,-1) and (-3,2), F has degree 6m.
The corresponding degree of W must be positive (otherwise A(W) has
degree at most zero). Therefore deg_weight F=d*deg_weight W, with no
cancellation against lower powers. W has both weighted degrees 6r and
hence the size-r polygon support, since W already belongs to C[x,y].

Its first leading form raised to the d-th power is alpha^-1 times
R^m t^(6m), so that form is a scalar multiple of R^r t^(6r).
This also supplies the shared vertex x^(18r)y^(30r) with a nonzero
coefficient. Scale W to make that coefficient one; the leading
coefficient of A becomes one because F has the same monic vertex.
The opposite leading form is then exactly the prescribed K_c^r form:
its d-th power is the prescribed form of F, and the scalar root of
unity is fixed to one by the SAME shared vertex. No root is discarded.

At the finite end W has valuation -3r and leading Laurent coefficient
zeta H^r for some d-th root of unity zeta. The coefficient of z^(6r)
in this initial form is one: it comes from the complete first row
u^(3r)(u-1)^(15r)t^(6r), whose normalized value is
(1+delta)^(3r) z^(6r). Thus zeta=1. Every negative delta coefficient
vanishes by the valuation statement. This proves the entire finite
mark in (3), not merely its top z coefficient.

Finally translate W by a constant to remove the T^(d-1) coefficient
of monic A. Constants lie strictly below all three leading marks, so
(3) is unchanged. Characteristic zero permits division by d only.
Conversely W^d has exactly the marks of size rd. For j<d, W^j lies
strictly below both outer faces and its normalized finite expression
has the positive factor delta^(3r(d-j)). Adding arbitrary such terms
therefore changes none of (1). QED.

The hypothesis ord_0 H=1 is essential to the stronger divisibility.
With ord_0 H=e the proof gives only d|m*e at this step. In particular
it cannot silently be applied to a different corner with a repeated
zero in its finite angular polynomial.

## 3. Consequence for A/B: no lost composite stratum

On A, H=z(z-beta)^4(z-b beta), beta != 0, 2b^2-5b+5=0. Both roots
have b != 0, so ord_0 H=1. On B, H=z(z-beta)^5 has the same property.
Thus every polynomial composition in either entire marked parameter
space has an index d|m, and its root retains the same H and c.
At m=2 or 3 a composite root necessarily belongs to S_1, hence is
non-composite itself. These are assertions about all coefficients of F,
not about a sparse ansatz or about F alone satisfying a source equation.

This does not prove that a nonzero-source pair must be composite.
R7's source-rank Lemma 5 in fact proves the opposite: any polynomial
Keller component is non-composite. Theorem 1 identifies precisely the
possible indices of the discarded source-impossible composition locus;
it does not replace the source-cokernel obstruction on its complement.

## Checks, controls and prediction record

The checker constructs size-one polynomials by the R7 P5 interpolation
and expands actual powers and non-power monic compositions into plane
coefficients at (2,7) and (3,7). It independently extracts all support
inequalities, both outer faces and every finite divisibility coefficient
by the literal shift u=1+delta. Family A uses arithmetic in
Q[a]/(a^2-5a+10), beta=2, b=a/2, retaining both conjugate roots at once.
The universal proof does not specialize beta or c.

Run: 17,503 checks PASS in 24.089 s. An initial checker version timed
out while expanding a dense degree-nine zero-source Jacobian. That
redundant control was replaced by a directly differentiated triangular
composition; no mathematical prediction changed. The hard cap is 45 s.
No full source matrix rank, rational Groebner basis, independent referee
run, or repository-wide gate is claimed.

Zero-source compositions are retained and have J=0; triangular
P=x+y^3, Q=y+P^2 has J=1 and remains outside these marked faces.
Abhyankar's pair has J=C and does not supply a constant source.
The rational hidden defect (u-1)^4*t/u^7 passes both endpoint source
windows but fails descent at u=0; the checker rederives both substitutions.
The completion f+alpha*w, finite-row family, (32,48) near-Keller and
extreme-row fixtures are not rerun: Theorem 1 invokes no truncated
Jacobian identity, source completion, or leading-coefficient perfect-
power inference. Its power identity is the explicit hypothesis F=A(W).
They cannot be substituted for that hypothesis or for the finite mark.

## First gap

Exclude the full same-coefficient source compatibility locus with F
non-composite, uniformly in A and B. Neither smallest member is decided
by this note. Theorem 1 is an author proof of a new structural lemma,
not an A/B emptiness proof, an atlas-coverage theorem, or unrestricted JC2.
