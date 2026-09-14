# Finite moment coordinates: the collapsed residual equations are integrable for every m

14 September 2026 (reviewed 14 September, 04:30). **PROVED HERE at the
stated scope, independently audited: Opus adversarial review with a
2544-check oracle importing nothing from the lane
(`controller-uniform/review-m3-collapse-endgame-opus.md`, oracle under
`controller-uniform/review-m3-opus/`), no defect found; the moment pairing
matrix is unit triangular with vanishing super-diagonal (m=2..12), the
triangular relation I_j=-m t_{m-j}+poly holds (m=3..9), the all-m
triple-root necessity holds (m=2..8) without the high-row normal form; the
m=2 exception is real and load-bearing (an s-linear source is invisible
to the single m=2 moment). Recorded in
`chris-wave-independent-reviews-20260913.md`.** Original header: AUTHOR
PROOF; independently implemented exact identities. Read against
`chris@346ddefdde8552e91e1eab9a2a103d274eaa80d5`.

This closes the general-m integrability subproblem explicitly left open in
`s-coordinate-reduction.md`, section 3. It does NOT prove r-collapse, the
remaining rational endgame, a whole corner exclusion, or JC2. In particular,
"m-1 moments" is not a claim that only m-1 scalar parameters remain.

## Working packet

TARGET: replace the finite m<=6 integration checks by a proof for every m.
INPUT: an actual polynomial F,G over the differential field C(w), the
conditional r-collapse, and the finite high-row normal form when used.
FIRST GAP: are all lower rows exact derivatives in suitable coordinates?
PREDICTION: the divergence identity below diagonalizes the source terms.
FALSIFIER: a nonzero residual polynomial invisible to all the proposed moments.
CHECK: a triangular residue pairing with nonzero diagonal, followed by an
independent symbolic comparison with directly differentiated Jacobian rows.

## 1. Finite residues and a universal identity

Write Res_s H for the coefficient [s^-1] of a Laurent series at s=infinity.
It is coefficient extraction, not the oppositely signed geometric residue at
infinity. The coefficient of a product of a bounded-degree polynomial with a
fractional power of a monic polynomial depends on finitely many coefficients.
No convergence, infinite-tail vanishing, or limiting argument is involved.

For any rational q and polynomials F,G over C(w), the product rule gives

    d_w(G F_s F^q) - d_s(G F_w F^q) = F^q J_(s,w)(F,G).          (1)

Since Res_s d_s H=0, and coefficient extraction commutes with d_w,

    d_w Res_s(G F_s F^q) = Res_s(F^q J(F,G)).                    (2)

The identity also holds over an algebraic differential extension of C(w),
with the chosen root and extended derivation. It does not assert that a
primitive in that extension belongs to the original coefficient field.

## 2. The complete residual system in moment coordinates

Let m>=3 and

    F=s^m + sum_(i=0)^(m-2) D_i(w) s^i.

Suppose G has passed the high rows, so R=J(F,G) has s-degree at most m-2.
For j=1,...,m-1 put

    I_j = Res_s(G F_s F^(-j/m)).

Then for any prescribed polynomial K(s,w) of s-degree at most m-2,

    J(F,G)=K  iff  I_j'=Res_s(F^(-j/m)K),  j=1,...,m-1.        (3)

Proof of the converse, which is essential: if Q=R-K has degree at most m-2,
then the pairing Q -> (Res_s F^(-j/m) Q)_j is invertible. Indeed,
F^(-j/m)=s^-j(1+O(s^-2)); the j-th pairing is the coefficient of s^(j-1)
in Q plus terms involving strictly higher coefficients. Its matrix in the
ordered monomial basis has diagonal entries one. Thus all pairings zero
forces Q=0. No generic coefficient is inverted.

In the shifted cubic problem the right side is a(w)s+b(w). Therefore (3) is
simply

    I_1'=b,       I_2'=a,       I_j'=0 for 3<=j<=m-1.          (4)

The empty final range when m=3 is intended. These are all the residual rows,
not a selected subset. The original polynomiality/descent constraints on G
are retained separately; solving (4) in rational functions does not supply
such a G.

### Explicit triangular relation to the self-tail

Write S=sum_(k=0)^n c_k F^(k/m), c_k constant, G=[S]_+, and
T=S-G=sum_(ell>=1)t_ell s^-ell. For j<m each term
F_s F^((k-j)/m) is a constant multiple of an s-derivative: the possible
exception k=j-m is negative and is absent. Hence Res_s(S F_s F^(-j/m))=0,
so

    I_j = -Res_s(T F_s F^(-j/m))
        = -m t_(m-j) + a polynomial in D_i,t_1,...,t_(m-j-1). (5)

This proves polynomial triangularity and integrability for every m. It is
not an extrapolation from m=4,5,6. All integration constants I_j are retained.
The generating prescription (5) computes them by finite multiplication.

At m=2 the s-linear source lies in a high row: the constant coefficient of
G need not be constant in w. Formula (2) still holds, but (3) is not asserted
for an s-linear K when m=2. The existing H_0 term must be retained.

## 3. Universal triple-root necessity after r-collapse

This argument does not require the high-row normal form. Let deg_r F=m>=2,
with leading coefficient M(w)^m, and put

    T_0 = [r^(m-1)]F / (m M^(m-1)).

Let J_(r,w)(F,G)=a(w)r+b(w). Define

    A_1=Res_r(G F_r F^(-1/m)),
    A_2=Res_r(G F_r F^(-2/m)).

The first two terms of F^(-1/m) are
M^-1 r^-1 - T_0 M^-2 r^-2; F^(-2/m) starts M^-2 r^-2. Therefore

    A_1'=b/M-a T_0/M^2,       A_2'=a/M^2.                     (6)

Both A_i are rational functions when F,G,M are. For the shifted cubic chart,
a=-kappa and b=-kappa*w, with kappa nonzero, so 1/M^2 has a rational primitive.

If M is a cubic, this forces a triple root. At a simple root alpha the
residue of 1/M^2 is -M''(alpha)/M'(alpha)^3. For a squarefree cubic the
nonzero linear polynomial M'' cannot vanish at every root. For a cubic
M=c(w-alpha)^2(w-beta), alpha!=beta, M''(beta)=4c(beta-alpha)!=0.
These cases contradict the zero-residue property of a rational derivative.
The only remaining multiplicity pattern is M=c(w-alpha)^3. The normalized
cubic in the repository has c=-1.

This implication is now proved for ALL m, not just m<=6. The conclusion is
necessary, not sufficient: the triple root has a rational primitive and is
not by itself a contradiction. Nothing here produces r-collapse.

## 4. Exact scope for the Laurent wall

The differential-field statement permits Laurent functions of w. It also
permits using the other chart variable as the polynomial spectral variable.
It does not permit throwing away negative powers of the spectral variable:
for a genuinely Laurent spectral F,G, use (2) as necessary moments, and
retain the full negative Jacobian rows. The m-1-row equivalence in (3)
requires the displayed polynomial spectral degree bound.

## 5. Validation and provenance

`check_finite_moment_coordinates.py` passes 275 exact checks. It compares
independent product-rule residual rows with differentiated moments for every
m=2,...,10, checks the unit-diagonal pairing and nonmonic expansions, and
retains a genuine Laurent Keller control. The universal proofs are (1)--(6);
the finite range is regression coverage, not their proof.

Upstream: `s-coordinate-reduction.md`; the audited high-row normal form in
`uniform-chart-reduction-and-n5-witness.md`; the audited m=2 theorem. The
moment identity was also derived in the earlier session's uncommitted
`structural-residue-strategy-and-m3-candidate.md`, section 1. The present note
adds the invertible moment coordinates and all-m equivalence.

Fractional-power polynomial systems and residue Hamiltonians are established
techniques; no historical novelty is claimed for the product-rule identity.
Relevant primary literature: Guccione--Guccione--Valqui,
https://arxiv.org/abs/1406.0886 ; Szablikowski--Blaszak,
https://arxiv.org/abs/nlin/0510068 . Neither is invoked to supply residual
emptiness here.

Integration guard: this is an author-proof checkpoint for H2/H3. It should
not be read as closing H2, H3, H5, B>20, or unrestricted JC2.
