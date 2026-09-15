# R7-6, checkpoint 1: the correctly graded source ideal

15 September 2026. AUTHOR PROOF for Theorem 1 below, unreviewed.
Terminal nonsparse K>=3 completion emptiness: OPEN. This is a repair of
which ideal can be tested for nilpotence, not an emptiness certificate.
Branch: worker/r4-alpha1-residual-emptiness-gpt-6-astra-pro-20260914.
Read main ecf2aa06272226f14f6a73a983c074ea07058f12 and worker 399c5a7.

## Working packet

TERMINAL CLAIM: exclude every completion (8.1)-(8.2) of the reviewed R4-6
note at K>=3, every Q, profile and zero stratum, without discarding modes.
ESTABLISHED: R4-6 Theorems 5.1, 6.1 and section 8, reviewed in
controller-uniform/reviews/r4-alpha1-residual-emptiness-astra-opus.md.
FIRST GAP: no gauge-fixed K>=3 analogue of the exact (C_d) ideal has been
proved primary. Weighted homogeneity alone does not establish this.
FALSIFIER: a term of the homogenized system with the wrong weight;
a failure of the explicit target-gauge family below to obey the bounds.
FORBIDDEN: transfer the fixed-d (C_d) primaryness or a fixed b-power to
these different ideals; discard a profile, zero coefficient, alpha=0 or
a source row; conflate tangent rigidity and reduced support.
CHECK: check_r7_alpha1_graded_source.py, direct coefficient/derivative
oracles, no Groebner basis. Predictions were fixed before execution.

T1 is used as a methodological constraint: the exact B16 residual ideal,
not a raw coefficient ideal, is the object whose support is tested; its
nilpotence exponent need not be fixed. T2's variable-power data cannot be
transferred without an explicit presentation isomorphism. T3 forbids
replacing the full higher rows by local contact data and polynomiality.
The b=3/K=2 theorem is not reworked here.

## 1. Ring and weights

Fix any reviewed label/profile with K>=3. Write

  C=b(b-1)-1, R=bQ+P, s=b-2,
  m=KQ+a, n=LQ+c, a+c=b-1, PK=ba-e, PL=bc-1+e.

Let F0,G0 be its actual faces from R4-6 section 6. Thus
J(F0,G0)=chi r^s, chi=-kappa !=0. Epsilon and every tied coefficient
are fixed scalars. Keep every free coefficient of R4-6 (8.1), including
constants. Assign

  wt(f_(i,h))=Pm-Ri+Qh,
  wt(g_(i,h))=Pn-Ri+Qh.

These are positive integers at free positions. A zero weight is exactly
a tied position, including tied coefficients fixed to zero. Temporarily
adjoin sigma,tau and replace only the source by

  J(F,G)=chi (r+sigma v+tau)^s,                     (1)
  wt(sigma)=R+Q, wt(tau)=R.

Let I_hat be the ideal of EVERY coefficient of (1) in this polynomial
ring over C. The original source is the slice sigma=1, tau=alpha.
This discussion concerns the unmarked polynomial completion system.
Additional literal-descent marks are not silently replaced: emptiness
of this larger system suffices for a marked system, whereas the converse
needs its own homogeneous mark presentation.

## 2. Exact grading and the primaryness obstruction

**Theorem 1.** Uniformly in the stated labels and all Q:

(a) I_hat is positively weighted homogeneous. The coefficient of r^i v^h
has weight Rs-Ri+Qh.

(b) The original unmarked completion system is empty for every alpha iff
sigma belongs to sqrt(I_hat). No fixed exponent is asserted.

(c) I_hat is NOT primary to the maximal ideal of all its parameters.
Its sigma=tau=0 fibre contains an affine space of dimension
floor((n-1)/m)+2, including nonzero points even after the two target
constant translations are fixed. Thus "all free coefficients vanish"
is false for this raw homogeneous ideal. It is not a refutation of
primaryness for a separately justified, normalized residual ideal.

*Proof of (a).* Give the coordinate monomials auxiliary weights
wt(r)=R, wt(v)=-Q. Each term of F (respectively G) then has weight Pm
(respectively Pn), after its coefficient weight is included. Directly
from P(K+L)=C and a+c=b-1,

  P(m+n)-R+Q=R(b-2)=Rs.

Differentiating in r and v lowers the sum weight by R-Q, so the entire
Jacobian has weight Rs. Each of r,sigma v,tau has weight R. Hence each
coefficient equation has the asserted weight. The lower bounds in (8.1)
are exactly Pm-Ri+Qh>=0 or Pn-Ri+Qh>=0. If equality holds, gcd(P,Q)=1
forces Q|(m-i) or Q|(n-i), respectively; these are exactly the tied
positions of the reviewed face. All remaining variables have positive
weight. If a row has negative weight it is identically zero; no such row
can invalidate the grading. This proves (a).

*Proof of (b).* Homogeneity gives the C* action multiplying each
parameter of weight d by z^d. If a solution has sigma !=0, choose z with
z^(R+Q) sigma=1. The resulting point is a solution of the original source
with some alpha=z^R tau. Conversely a point in the sigma=1 slice has
sigma !=0. Consequently emptiness for every alpha is precisely
V(I_hat) subset V(sigma). The radical formulation follows from Hilbert's
Nullstellensatz (Stacks Project, Theorem 10.34.1, tag 00FV, parts 1-2;
checked 15 September 2026). This uses algebraic closedness, not a modular
or finite-degree inference.

*Proof of (c).* Put k0=floor((n-1)/m). For arbitrary constants
A,B0,...,B_k0, set

  F=F0+A, G=G0+sum_(j=0)^k0 B_j F0^j, sigma=tau=0.       (2)

The Jacobian is exactly J(F0,G0), since d(F0^j) is a scalar multiple of
dF0. Thus (2) solves (1). Its bounds are not assumed: for j>=1,
F0^j has r degree jm<n, v degree bjm<=bn-1, and coordinate weight Pjm.
When added to G its coefficient deficit is P(n-jm)>0. Therefore every
monomial is at a permitted free position, never a tied position. The
constant of F has deficit Pm and is also permitted. All coefficients
of (2) depend linearly on A and the B_j; F0^0,...,F0^k0 are linearly
independent polynomials because their r degrees are distinct. This is
a closed affine linear space of the stated dimension. As n>m, k0>=1,
so fixing A=B0=0 still leaves the nonzero shear B1 F0. QED.

Setting sigma=1 at the outset does not repair part (c) by restoring an
origin: at the all-zero free-coefficient point the defect is
chi[r^s-(r+v+alpha)^s], which is nonzero. The fixed-source equations
are not homogeneous in just their free coefficients with the displayed
positive deficit grading.

## 3. Consequence for a (C_d)-type proof

At every K>=3 label the grading construction above is available, but it
is not the B16 (C_d) presentation and its origin-support statement is
false. A valid new primary-ideal route must either construct and justify
a normal form that accounts for the displayed target actions and all
remaining kernel modes, or prove sigma in sqrt(I_hat) directly. Nothing
here identifies a K>=3 label with the existing (C_d) by analogy.
The latter target retains every target shear rather than deleting it.

A useful controller computation is to eliminate the triangular high
rows at one K>=3 label, keep sigma explicit, and return the surviving
positive-weight variables, their exact coefficient map, and the equations
showing equivalence of the sigma!=0 loci. Only after that dictionary is
proved does a finite-colength experiment on the resulting ideal have the
same meaning as T1. No heavy CAS was run here.

## First gap

sigma in sqrt(I_hat) remains unproved at arbitrary K>=3,Q. The theorem
above rules out an incorrectly specified primaryness claim; it does not
exclude nonsparse completions. Further shape-deforming analysis is in
the next checkpoint, not replaced by this reformulation.

## Controls

The target-gauge family (2) is an exact hostile control to raw primaryness.
The faces themselves fail the full source sigma=1; this is tested directly.
All middle-zero face strata, e=0/e=1 and alpha=0 are retained algebraically.
The completion f+alpha*w fails the imported literal-descent hypothesis;
the finite-row and extreme-row controls and (32,48) near-Keller control
fail the complete bounds/rows, so no truncation assertion here applies.
Abhyankar's example has a different Jacobian divisor and is not used to
infer a coefficient root; the zero-Jacobian composition and constant-
Jacobian automorphisms are outside the fixed chi r^s face hypothesis.
These archived examples are hypothesis audits, not claimed replays.

Validation: 341341 exact checks over 297 admissible K>=3 labels in 0.532 s;
P1-P4 all pass. No mathematical prediction failed. No repository-wide
gate or independent referee approval is claimed.
