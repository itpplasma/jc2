# R8-8 lemma 5: no hidden right-rank strata on the admissible profile locus

AUTHOR PROOF, awaiting independent review. Work over an algebraically closed
field of characteristic zero. Use an admissible R4 label, the ENTIRE unmarked
coefficient envelope (8.1), and its fixed actual nonzero-source profile. Put
R=bQ+P, rho(r)=R, rho(v)=-Q, M=Pm>0, t=rv^b, u=r^(-Q)v^(-R).
The leading rho-form of F is F0=t^m A(u), with A(0)=1, deg A=K and A
squarefree. No middle coefficient is assumed nonzero; both e strata and every
profile root are retained. Statements about the unmarked gauge slice do not
assert invariance of additional literal-descent marks. No completion-emptiness
theorem is asserted by the rank result.

## Working packet

TERMINAL CLAIM: exclude all K>=3 completions, uniformly in Q.
ESTABLISHED: reviewed R4 sections 5-8; R6 completion Theorem 1 (profile
squarefreeness); the R8 exact target-gauge slice on this branch.
FIRST GAP addressed: the earlier all-profile relative-module presentation
retained every rank stratum because generic rank alone was insufficient.
FALSIFIER: a polynomial commuting with F but not in k[F], despite the simple
factor of its leading form; a rank drop on that profile open locus.
FORBIDDEN: injectivity implies inconsistency; discard a zero middle stratum;
replace full polynomial equations by a row prefix; equate unmarked and marked
systems. CHECK: checks/check_r8_alpha1_centralizer_rank.py, direct coefficient
matrices and direct differentiation. Finite-field checks are regressions only.

## 1. A weighted centralizer theorem

**Theorem 5.** Let F in k[r,v] have positive rho-degree M. If its leading
rho-form F0 has an irreducible polynomial factor of multiplicity ONE, then

    {H in k[r,v] : J(F,H)=0} = k[F].                         (1)

This allows a weight with one negative coordinate. It does not use a
nonnegative filtration or an unproved polynomial-centralizer theorem.

Proof. Take a nonconstant commuting H, with leading form H0 and integer
rho-degree D. The highest-weight bracket gives J(F0,H0)=0: any term involving
a lower component has smaller weight than M+D-(R-Q). This remains true when
the highest bracket itself vanishes. Contract dF0 wedge dH0=0 with the weighted
Euler field E=Rr*d/dr-Qv*d/dv. Homogeneity gives

    M F0 dH0 - D H0 dF0 = 0.

Therefore d(H0^M/F0^D)=0 in k(r,v), including when D is zero or negative.
A rational function with both partial derivatives zero is constant in
characteristic zero: first view it in k(v)(r), then in k(v). Hence

    H0^M = c F0^D, c in k*,                                (2)

as a rational-function identity. At a multiplicity-one factor p of F0, (2)
gives M*ord_p(H0)=D. Thus D is a nonnegative multiple of M. If D=0, (2)
says H0 is constant. If D>0, write D=jM; (2) then implies H0=c0 F0^j,
since a rational function whose M-th power is constant is constant.
Subtract c0 F^j, or H0 if D=0. The result still commutes with F and its
rho-degree strictly decreases. Every subsequent nonzero result has
nonnegative rho-degree by the same valuation argument. Strict descent of
nonnegative integers terminates. This proves H in k[F]. The reverse
inclusion follows by the chain rule. QED.

The reduced-factor hypothesis is essential. F=(r+v)^2 commutes with r+v,
which is not in k[F]. No conclusion is inferred for that repeated-face
control.

## 2. Application to every completion profile

The actual profile satisfies

    n A' B - m A B' = gamma u^(K+L-1), gamma != 0.

Since A(0)=B(0)=1, any repeated nonzero root of A would annihilate the
left side, a contradiction. Thus A is squarefree (cite R6, Theorem 1,
rather than importing any stronger profile-rigidity conclusion).
After clearing the Laurent monomial, a nonzero root of A gives a simple
factor of r^Q v^R-lambda. This binomial is reduced in characteristic zero;
indeed a common factor with either partial derivative would be a monomial
factor, whereas lambda!=0. It has no factor r or v. Thus at least one
irreducible factor remains of multiplicity one in the polynomial F0.
Theorem 5 applies to EVERY polynomial F with those ties and any lower
coefficients. It does not require F to admit a completion.

## 3. Exact rank, not just generic rank

Let q=floor((n-1)/m). Let V be the finite vector space of variations G with
r-degree<n, v-degree<bn, positive rho-deficit from Pn, and with the entire
lower bound R*i-Q*h<=Pn. Its ties are zero. For a fixed F in the envelope,

    ker(J(F,-): V -> k[r,v]) = span(1,F,...,F^q).             (3)

Proof. A commuting variation is in k[F] by Theorem 5. If its largest F-power
is j, its leading rho-form contains r^(jm)v^(bjm), which cannot cancel with
lower F-powers. Hence jm<n and j<=q. Conversely those powers satisfy ALL
bounds: their highest r-degree is jm<n, highest v-degree is bjm<bn, and
rho-degree jPm<Pn. Constants are included. QED.

Impose the precise G-gauge slice

    [r^(jm)v^(bjm)]G=0, 0<=j<=q.

Its intersection with (3) is zero: descending in j, each F^j has pivot
coefficient 1 (or epsilon^(mj), a unit before normalization), and lower
powers cannot reach that monomial. Consequently J(F,-) on the sliced
variation space is INJECTIVE at every such F. No positive-dimensional
right-coordinate fiber or exceptional rank-drop stratum remains there.

For the all-profile bilinear presentation, this also proves full column
rank of the ENTIRE matrix M(X), not just the G-coefficient submatrix.
Write x_h for the coefficients of A, y_j for those of B, y_N for the first
nonzero tail, and impose the triangular profile equations

    m j y_j = sum_h ((m+n)h-mj) x_h y_(j-h),

with y0=1 and y_(L+1),...,y_(N-1)=0. In a homogeneous right-kernel vector,
the rows j=1,...,L successively force every delta y_j=0 because mj is a
nonzero constant. The row j=N then forces delta y_N=0. The Jacobian rows
become J(F,delta G)=0, and the G-gauge slice kills delta G by (3).
The inverse-variable row is harmless: its right variation is already zero.
Thus

    rank M(X) = number of right variables                     (4)

on the WHOLE open locus deg A=K, disc(A)!=0, for arbitrary lower F
coefficients and arbitrary inverse-variable value. Every actual solution
lies on this open locus. A special middle-zero profile is not removed.

This strengthens the preceding continuation's instruction to keep every
rank stratum: that warning was correct without a proof, and (4) now
excludes all deficient-rank strata at the admissible scope.

## 4. Scheme consequence and the exact remaining question

Localize the left polynomial ring at x_K*disc(A). The maximal minors of M
have no common zero by (4), hence generate the unit ideal (Nullstellensatz
in this finite-type localized ring). On the open sets of these minors,
ordinary Gaussian elimination makes M a block column [I;0]. Its cokernel
is therefore a vector bundle. The full consistency condition is exactly
that the class of h in this cokernel vanish. There is a UNIQUE right
coordinate on this zero scheme; local formulas glue by injectivity.
Consequently projection of the completion scheme is an isomorphism onto
this closed zero scheme in the profile-open left space, not merely a
constructible rank-stratified image.

This gives NO reason for that section to have no zeros. The remaining
obligation is its nonvanishing for the prescribed full source. In particular,
column injectivity is not (CI), not maximal-rank multiplication on a
residual quotient, and not a B16 dictionary.

## Controls and validation

The checker rebuilds the full bounded right-column matrices and verifies
(3) before and after the slice, at actual finite-field profiles and at
independently perturbed lower F coefficients. It differentiates F^j and
checks every support bound rather than taking these columns on faith.
Both rational b=3 roots, direct automorphisms, Jacobian-zero compositions,
and Abhyankar's C,D are included. The repeated-face example tests that the
hypothesis is necessary. The archived f+alpha*w, Max finite-row, and (32,48)
coefficient lists are NOT replayed: this is a centralizer theorem with full
bounds, not a completeness or descent test for those archived pairs.
No source-prefix test, assumed descent, or leading-perfect-power inference
is used. The uniform result is the written proof; the modular runs do not
prove it. Independent review and repository-wide gates remain outstanding.
