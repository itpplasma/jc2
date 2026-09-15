# R10-11: integral marked source complex and source-pencil replacement

2026-09-15. Worker: `worker/r10-11-integral-marked-source-complex-20260915`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.

**Status:** AUTHOR PROOFS and exact executable controls, independent review
pending. The literal integral construction, localization-kernel theorem,
complete homogeneous-kernel theorem, actual-corner affine no-go, and
replacement source class have been delivered. **Universal nonvanishing on
the full H9/H10 corner family has NOT been proved. Neither H9+H10 nor JC2
is claimed closed by this package.**

The failure of ordinary cohomology was followed by a concrete replacement,
not just a proposed framework: there is an explicit infinite smooth family
with a proved nonzero integral source class and exact annihilator, a general
classification of the ambient polynomial-descent kernel, an actual-corner
no-go for the naive affine factorization, and an integral quotient class
identified with the neighboring small adjoint problem.

## 1. The exact finite object

The finite base is the literal COEFFICIENT-PARAMETER ring A, with only stated
nonzero scalars inverted. A bounded nonzero monomial space cannot be a
C[P]-module: multiplication by nonconstant P produces infinitely many
independent powers and leaves the support bound. This obstruction occurs
before localization. A may be reducible or nonreduced.

With the complete original Q rectangle M, every Jacobian coefficient in F,
and all affine-linear marks Bq=d in N, define

    K_mark = [ M --T=(D_P,B)--> F direct-sum N ],
    D_P=J(P,-), E=coker T,
    beta_kappa=(kappa*1,d).

Every allowed source monomial is a literal basis column. The source row is
retained even if identically zero. All nonlinear marks remain in the full
incidence on these SAME coefficients; they are not declared linear or
moved into an F-only coefficient base without justification.

The complex has exact plane-to-H6/R7 binomial chain isomorphisms, including
all inverse marks, both endpoint observations and the source Jacobian
twist -h*t^(rho-h-1). Its coker commutes with arbitrary base change. Its
raw-source vanishing agrees with the saturated R10-04 Rees test on EACH
coefficient fibre; family saturation is not silently specialized.

Full nonlinear data are retained by the finite polynomial incidence ring
R_inc and its explicit Koszul complex. This includes B16 square graphs,
defect graphs, actual contact relations and all required unit equations.

Read: **01**, **04**, **05**.

## 2. The actual-corner no-go and its repaired source class

Write c0=[(0,d)], c1=[(1,0)] in E. On a smooth complex coefficient fibre
with coprime 1<m<n, the nonzero actual top-Q mark implies

    c0 != 0,        [beta_kappa]=c0+kappa*c1.

Therefore the FULL literal source section over A[kappa] is NOT generally
kappa times a kappa-independent class. This is proved on the actual
rectangle/top-face scope, not only by an abstract toy matrix.

The repair introduces one scalar s scaling ALL mark values together:

    T_proj(q,s)=(D_P q, Bq-s*d),
    E_proj=coker T_proj=E/(A*c0),
    alpha=[(1,0)] in E_proj.

Then the source image is EXACTLY kappa*alpha. Every actual marked polynomial
mate q makes it vanish using the actual lift (q,1). Thus alpha is a genuine
integral kappa-proportional NECESSARY obstruction, with unchanged literal
monomial support and no rational functions of P as coefficients.

The information lost by quotienting is explicit:

    0 -> A*c0 -> E -> E_proj -> 0.

Vanishing of alpha alone can admit s=0 or another wrong normalization.
The EXACT original problem is recovered by retaining s-1=0 and every
nonlinear incidence equation. The two-column source map
(s,kappa)->s*c0+kappa*c1 preserves the full affine information.

On each smooth fixed-P corner fibre there is at most one admissible kappa.
The unresolved affine-linear alternative is c1=lambda*c0 with lambda!=0;
then kappa=-1/lambda solves that matrix problem, and the nonlinear marks
still have to be imposed. No assertion here excludes that alternative
uniformly over all actual corners.

Read: **08**; executable source-plane controls in
`check_affine_source_pencil.py`.

## 3. A proved nonzero integral source class for every b>=1

For

    Z=1+x^b*y,       P_b=x*Z=x+x^(b+1)*y,
    D_b=J(P_b,-),    R_b=C[P_b],

P_b has no critical point; an explicit polynomial Bezout identity proves
its gradient generates the unit ideal. The generic fibre is
C(P_b)[x,x^-1], and

    D_b(1/(b*x^b))=1,       D_b(Z^b/b)=P_b^b.

Nevertheless, in the INTEGRAL quotient C[x,y]/D_b C[x,y],

    Ann_(R_b)([1])=(P_b^b),
    R_b*[1] ~= R_b/(P_b^b).

Thus [kappa] is nonzero for every nonzero complex kappa and forbids a
polynomial Keller mate for P_b, even though its ordinary generic-fibre
source form is exact with the displayed rational primitive. The exact
required denominator exponent is b and is unbounded across this smooth
two-generic-endpoint family.

These polynomials are NOT claimed to satisfy every nontrivial H6 corner
mark, and are NOT Keller counterexamples: the theorem proves they have
NO Keller mate. They establish that the integral class is genuinely useful
and can prove an all-parameter contradiction rather than merely record it.

Read: **02**, independently rederived in **03**, **06**.

## 4. General classification of the lost polynomial-descent information

For any smooth P in C[x,y], put B=C[x,y], R=C[P], K=C(P), D=J(P,-), E_B=B/DB.
Let pi_a be the components of the smooth fibre P=a and
V_a=C^{pi_a}/C*1. The general AUTHOR PROOF gives

    ker(E_B -> B_K/D(B_K))
      ~= direct_sum_(a in C) H^1_(P-a)(R) tensor_C V_a,

    H^1_(P-a)(R)=R[1/(P-a)]/R.

At pole order k this is the concrete finite quotient

    E_B[(P-a)^k] ~= (R/(P-a)^k) tensor_C V_a.

The proof constructs unique compatible component idempotents in
B/(P-a)^k, proves that D kills them, and identifies their horizontal jet
algebra. Their lifts are polynomial operations, not free sheet selectors.
The local-cohomology support is the VERTICAL denominator divisor; it is
not mislabeled as a Cech class of an unconstructed infinity cover.

The constants-field hypothesis initially isolated in 03/06 is discharged
in **07** for EVERY smooth P, not just for an already existing Keller pair.
The proof reconstructs the normalization/line argument of the refreshed
R10-05 note and uses the gradient unit ideal to exclude a nontrivial
polynomial composition factor. Classical curve inputs retain attribution.

A primitive with a finite denominator has a finite component-principal-part
test; the resulting class is independent of the chosen primitive. A finite
residue dual with its exact jet/pole budget is explicit. For P_b it evaluates
the source to kappa/b. Ambient pole removal does NOT guarantee the remaining
polynomial primitive belongs to the prescribed bounded marked lattice.
Those additional layers remain in the comparison sequence of **02**.

## 5. Complete homogeneous modes and the small adjoint interface

For a smooth P with nonzero corner coefficient at (mU,mV), the ENTIRE raw
Jacobian operator on the full n-rectangle has

    ker D_P = span_C{1,P,...,P^floor(n/m)},
    rank D_P=(nU+1)(nV+1)-floor(n/m)-1.

This concerns the COMPLETE operator, not U1's outer equations. It does
not authorize deleting fractional outer modes before imposing the middle
and opposite-endpoint rows. For the full mark matrix B, the remaining
homogeneous mark matrix is simply H_P=B*[1,P,...,P^floor(n/m)].
These exact fibrewise results do not claim automatic kernel base change
on nonreduced coefficient rings.

The refreshed R10-09 unit-pivot reduction has

    T_small*z=b0+kappa*b1,
    number of columns=(n-m)V+1.

On its stated Delta-unit stratum, the exact Schur quotient identifies

    alpha <-> [b1] in coker[T_small,b0].

Therefore a kappa-independent normalized full adjoint is precisely a dual
separator of our integral class:

    nu*T_small=0, nu*b0=0, nu*b1 a unit.

The source-affine term is retained, and the actual Schur map lifts this
dual back to the full raw matrix. Nonzero module classes do not always
admit such a global A-valued dual; the Ext/torsion/nilpotent controls in
**04** explain that distinction. No universal separator is asserted.

Read: **07**, **08**, **09**.

## 6. Required calibrations and exact executions

| Calibration | Agreement established | Remaining scope boundary |
|---|---|---|
| Corrected H5 | Full reversal and source discrepancy -kappa/9, both A roots | Complete global polar-image implication retains R9-04's stated scope and pending review |
| Bottom affine moment | Exact source slope, normalized cochain and its adjoint defect | Nonzero slope alone is not an obstruction; actual automorphisms are accepted |
| B16 fixed source | Full corrected E, A(0)=-m0^2/4, both origin sectors, full square graph/even character | No all-d source-fibre emptiness or converse ODE-to-plane realization claimed |
| Positive contact | Full plane residual and both additional chart rows, not only the contact source face | Rejects the explicit completed control, not every coupled correction; refreshed 12-row prefix is not mistaken for a full solution |
| Raw Rees | Complete literal matrix conjugacy, source transport and per-fibre saturation | Initial-symbol nonmembership is not source survival |

Run from this directory with Python 3 and SymPy:

    python3 check_integral_marked_complex.py
    python3 check_horizontal_idempotents.py
    python3 check_complete_kernel.py
    python3 check_affine_source_pencil.py

First executions and the final replay passed: **500+129+48+25=702 exact
checks, zero failures**, SymPy 1.14.0. Executed local bytes were verified
against connector-returned Git blob hashes. Hashes, counts and evidence
boundaries are in **90**, **91**, **92**. No repository-wide gate, Lean run
or independent referee acceptance is claimed.

## 7. Exact conditional JC2 implication and the missing theorem

For each retained corner and each coprime 1<m<n, let I be the COMPLETE
literal incidence ideal, including all original marks, every coefficient
of J(P,Q)-kappa, exact auxiliary graphs and all stated unit relations.
The fixed system has no nonzero-source complex solution exactly when

    R_inc[1/kappa]=0,

or equivalently kappa^N belongs to I for some N. A certificate gives an
explicit contraction of the localized Koszul complex, as proved in 04.

A proof of that statement for EVERY complete starting-corner system would
exclude the prepared counterexample witness in `docs/jc2-assembly.md` at
its documented reviewed/quoted foundation assumptions. It would bypass
the separate H9/H10 steps and imply unrestricted JC2. Alternatively,
nonvanishing of alpha on every admissible fibre is a sufficient source-only
certificate; where alpha vanishes, the exact s=1 nonlinear incidence must
still be excluded. If only H9-adapted residual systems are covered, the
separate universal H9 alternative remains necessary.

**The missing theorem is precisely this all-corner nonvanishing/emptiness,
not construction of the integral object or comparison with ordinary
cohomology.** The package does not prove that every admissible source
must have a nonzero vertical component class, a surviving bounded-mark
class, or a normalized small adjoint. It also does not prove that every
conceivable universal class is impossible: only the specific affine
factorization and purely additive square-detection shortcuts are refuted.

## 8. File and provenance map

| File | Content |
|---|---|
| 00 | Frozen packet, startup sources and falsification predictions |
| 01 | Literal complex, exact sequences, chart maps, Rees identification |
| 02 | Four-layer localization comparison; exact P_b source annihilator |
| 03 | Component-principal-part obstruction and finite pole removal |
| 04 | Precise additive no-go controls; full nonlinear Koszul replacement |
| 05 | All five calibration maps, including their nonlinear/affine boundaries |
| 06 | Horizontal idempotents and local-cohomology classification; strengthens 03 |
| 07 | Smooth constant fields, complete polynomial kernel and marked rank |
| 08 | Actual-corner affine no-go; source plane and kappa-proportional quotient |
| 09 | Refreshed R10-04/07/09 comparison and exact small-adjoint class |
| 90--92 | Actual execution records, hashes and final 702-check replay |

Each mathematical checkpoint and executable was committed separately on
this worker branch. The parent chain begins at the current-main SHA above;
all added files are confined to this task directory. No sibling, main,
max, shared registry, PLAN or proof-graph change was made. The branch is a
research delivery for independent review, not a parallel project dashboard.
