# R8 MR continuation: extremal specialization, not bare modular rank

**Hypotheses/status.** Let O be a DVR with fraction field K and residue
field k. Give x_1,...,x_n strictly positive integer weights w_i and let
f_1,...,f_m in O[x] be homogeneous of specified positive degrees e_i.
All coefficient reductions must be defined. Zero reduced forms are
allowed. All results below are AUTHOR PROOF, not independently reviewed.
For GGV use the COMPLETE corrected R5 residual rows, d>=4, and BOTH
leading-root components, with all coefficient-zero strata retained.
This note does NOT prove uniform MR_d or B16.

Branch: worker/r8-maximal-rank-gpt-6-astra-pro-20260916.
Continuation base: fcc3d6c4083a08f59b97778edd5a6816d1565243;
main read at 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

    TERMINAL CLAIM: uniform canonical-row maximal rank and the residual
      radical consequence; this checkpoint proves an extremal transfer.
    ESTABLISHED: R5 exact presentation; prior R8 weighted first-defect
      theorem; the earlier complete-prefix specialization theorem.
    FIRST GAP: no uniform supply of extremal canonical special fibers.
    FALSIFIER: a field presentation with its first Euler discrepancy
      negative, or a failed rank sandwich in the attached checker.
    FORBIDDEN: arbitrary modular deficiency => char-zero deficiency;
      final Hilbert match => all-weight stepwise MR; finite d => all d.
    CHECK: check_r8_extremal_specialization.py; original-square residual
      replay at d=4, exact independent integer examples and rank bounds.

## 1. The initial-window transfer

Set S_F=F[x_1,...,x_n], A_F=S_F/(f_1,...,f_m) for F=K,k, and

    P(t)=prod_i(1-t^e_i)/prod_j(1-t^w_j).                 (1)

The Euler series (1) uses the SPECIFIED generator degrees, even if a
reduced form is zero or redundant. Put h_F(t)=dim_F(A_F)_t.

**Theorem 1.** If h_k(t)=[t^t]P for every integer 0<=t<=D, then
h_K(t)=h_k(t) throughout the same window. Every O-module (A_O)_t in
that window is free. Every positive Koszul homology on the f_i, and
every prefix multiplication kernel in TARGET weight, vanishes through
D over both fields. No complete-intersection hypothesis is needed.

Proof. For any field F let A_i=S_F/(f_1,...,f_i) and
Z_i=(0:_(A_(i-1)) f_i)(-e_i), graded by target weight. The multiplication
exact sequence gives H_i=(1-t^e_i)H_(i-1)+H_(Z_i). Iterating gives

 H_(A_m)-P=sum_i H_(Z_i) prod_(j>i)(1-t^e_j).             (2)

If delta is the least weight where ANY Z_i is nonzero, the coefficient
of (2) at delta is sum_i dim(Z_i)_delta>0: all shifted contributions
use weights strictly below delta and vanish. All earlier coefficients
are zero. Hence the first Hilbert discrepancy from the RAW Euler series
is positive, never negative. This is the prior R8 first-defect argument;
we use its entire initial window, not positivity of one Euler number.

In every degree the original coefficient Macaulay matrix is a finite
matrix over O. A nonzero minor after reduction remains nonzero over K,
so rank_k<=rank_K and h_K<=h_k coefficientwise. If h_K differed from P
within 0..D, its first discrepancy would be negative because h_k=P
there. This contradicts (2). Thus h_K=h_k=P in that window.

Write each finite O-module (A_O)_t as a free part plus finite torsion
summands O/(pi^a). The generic dimension is the free rank; the residue
dimension is that rank plus the number of torsion summands. Equality
of the two dimensions therefore proves torsion-freeness and freeness.

By (2), an initial Hilbert match forces all Z_i to vanish in that
window. To see the Koszul assertion directly, add f_i successively.
The mapping-cone long exact sequence identifies H_1 of the new complex,
when earlier positive homology vanishes in the window, with the kernel
of multiplication by f_i on A_(i-1), in target weight. For H_j, j>=2,
both adjacent old positive homologies vanish. Induct on i, starting
with the empty regular sequence. Positive shifts never leave the known
window upward. This proves vanishing of all positive homology. QED.

The freeness conclusion is for the FINAL quotient in the initial
window. The theorem also gives prefix Euler matches there from Z_i=0,
and therefore freeness of those prefix components by the same argument.
It does not assert flatness or maximal rank in higher degrees.

## 2. A bounded certificate for the full weighted fingerprint

Let W=max w_i. Suppose P has strictly positive coefficients in degrees
0..D and its coefficient at D+1 is nonpositive.

**Corollary 2.** Assume the residue-field computation certifies

    h_k(t)=[t^t]P (0<=t<=D),
    h_k(t)=0      (D+1<=t<=D+W).                         (3)

Then A_K and A_k have EXACT Hilbert series [P]_+, both have top weight
D, and A_O is a finite free O-module. Thus the homogeneous zero locus
over either algebraic closure is the origin. All prefix kernels vanish
in target weights <=D, but all-weight stepwise MR is NOT inferred.

Proof. If a monomial has weight t>D+W, choose any variable dividing it.
Its quotient monomial has smaller weight >=t-W>D. Induction starting
from the W zero components in (3) proves every higher component zero.
The same spanning statement lifts to K by minors, and each component with zero
residue fiber vanishes by Nakayama. Apply Theorem 1 below the cutoff.
Positive-weight generators vanish at the origin, and all variables
are nilpotent in the finite graded quotient. QED.

The same conclusion follows from a certified complete modular weighted
Groebner basis with Hilbert series [P]_+. There is no computation of a
characteristic-zero Groebner basis in this argument. A modular UNIT
ideal in an inhomogeneous saturation is a different statement and is
not covered by this corollary.

## 3. Which nonmembership statements become exact

**Corollary 3.** Under the hypotheses of Theorem 1, let g in O[x] be
homogeneous of degree t<=D. If g mod pi is outside (f mod pi), then g
is outside (f) over K. Under Corollary 2 every modular nonmembership witness lifts;
every element of degree >D is in the ideal. Modular membership of a
particular lift is NOT asserted to imply characteristic-zero membership.

Proof. Let M be the degree-t Macaulay matrix, oriented with ideal
vectors as rows. Theorem 1 fixes rank_K M=rank_k M=r. Nonmembership
mod pi means that appending g gives rank r+1 over k, hence at least
r+1 over K by a nonzero augmented minor. Thus g is outside the exact
row space. Homogeneous components identify this with ideal
nonmembership. QED.

This needs BOTH bounds for rank M. Without the extremal initial match
it is false: f=p*x, g=x has g outside (f mod p) but g in (f) over Q.
Here the residue Hilbert function does not match the Euler series
1 in weight 1. The checker includes this hostile example.

Applications to GGV, conditional on the indicated complete modular
records, not new unperformed rank computations:

* A complete modular Froberg fingerprint at a given d lifts its entire
  Hilbert function, socle cutoff and length exactly, without a separate
  Koszul-column-count upper bound at each weight.
* A modular monomial nonmembership within the cutoff then lifts too;
  so a complete modular monomial dichotomy becomes exact at that d.
* Modular nonmembership of b^N also lifts within the cutoff. Combined
  with the zero components above it, this can establish the exact
  minimal b exponent without a large characteristic-zero left-kernel
  reconstruction, PROVIDED the complete extremal fingerprint is certified.
* A kernel basis for an inverse component, specified by Cramer minors
  chosen modulo p, becomes an exact characteristic-zero basis because
  its unaugmented rank is now fixed by Theorem 1.

For example, the controller's d=8 modular record has cutoff 49 and
length 43133. If its COMPLETE canonical modular Hilbert computation is
used as input, these are exact in characteristic zero, and its modular
b^3 nonmembership at weight 45 lifts. Vanishing above 49 then gives
b^4 membership at weight 60. This is a stated implication from that
record, not a claim that this checker recomputed the d=8 matrices.

At irreducible GGV leading-root fields a nonzero exact field minor is
nonzero at both complex embeddings. At split degrees, such as d=12,
apply the theorem separately to both rational factors. Reducing at one
factor never certifies the other factor. No free coefficient c or q_i
has been inverted in any assertion.

## 4. Why this does not prove MR above the cutoff

Our pre-existing exact control in
r8-froberg-does-not-imply-stepwise-mr-20260916.md has weights (1,2,4)
and forms

    c^2, u^9, v^5, c*u*(u^2+v)^3, u^4*v^4+c*u^8.

Its final Hilbert function equals the d=4 fingerprint, but its first
added row has rank 3, not 4, from source weight 4 to target weight 15.
The final cutoff is 14. It therefore obeys Theorem 1 exactly where
claimed and refutes extension of that conclusion beyond its window.
The canonical GGV rows are not replaced by this control.

This separates two open canonical targets: final Froberg equality,
and stepwise MR at every weight. The former would already give the
residual radical consequence, while the latter is strictly stronger
as a general algebraic condition. This checkpoint removes a proof-
certificate obstacle, not the need for an all-d canonical argument.

## Controls and prediction accounting

The completed checker run gives 31 PASS, zero failures, 0.526 seconds
(plus the imported constructor's own checks), with a 58-second hard cap.
The new checker constructs the actual d=4 residuals by the ORIGINAL
square expression using the existing self-contained constructor. It
compares the finite-field ranks at both split residues with the formal
Euler coefficients through 14 and proves the zero stopping window
15..18, then independently verifies the same ranks over Q(sqrt(12)).
It also checks the first-defect identity on small exact monomial
presentations, the p*x hostile example, and a Froberg-matching control
that nevertheless fails the above-cutoff stepwise condition. No new
all-d statement is justified by these fixed examples.

The original constructor checks every non-residual coefficient and
retains every R_e. Thus the completion f+alpha*w, Max's finite-row
family, the (32,48) near-Keller and extreme-row controls cannot pass
by an omitted-row inference: this note makes no new descent/coverage
claim. Jacobian-zero compositions and P=x+y^n,Q=y+P^k are not asserted
to enter a counterexample chart. The Abhyankar control supplies no
premise here; there is no new perfect-power inference. The d=3
exception is outside the GGV d>=4 application and is not discarded
by applying the abstract theorem without its modular hypotheses.

Initial arithmetic reconnaissance compared sequential dimension
truncation with the product truncation at d=4..100. It found no
mismatch. This is arithmetic ONLY and is not used in any theorem.
The initial search for a short non-Koszul canonical identity has not
yielded one and supplies no rank assertion.

## First gap

No uniform extremal special-fiber theorem for the actual R5 rows has
been supplied. Theorem 1 does not manufacture a good prime or a rank
certificate for an arbitrary d. The actual canonical tail maps above
the final cutoff still require proof even after a final fingerprint
has been certified. Uniform MR_d, (Res_j) and B16 remain OPEN here.
