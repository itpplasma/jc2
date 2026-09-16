# R10-05: global source class — research delivery

Branch: `worker/r10-05-global-source-class-20260915`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Date: 2026-09-15. Research choice: FOLLOW THROUGH with the integral
normalization and logarithmic source trace developed in the continuation.

**Unrestricted JC2, universal H9 and universal H10 are NOT proved by this
packet.** The literal ordinary/source-character model is ruled out at its
stated scope. A faithful marked replacement and a genuinely different
logarithmic global invariant are constructed. The latter is nonzero for
a hypothetical nonautomorphic polynomial Keller pair, but its contradictory
regularity has not been deduced from the full source system.
All new mathematical statements remain AUTHOR PROOF pending independent
review. No repository proof-graph node or formal theorem was promoted.

## Continuation: the new single global invariant

Start with the integral closure N of C[P,Q] in C(x,y), which is finite over
C[P,Q] and contained in C[x,y]. Put K=C(P), q=Q and delta=J(P,-)/kappa.
The finite integral module

    Pcal=(N+N*delta(N))/N

has generic realization Omega_(N_K/K[q]), with dimension B_fin(Q).
Let Delta_N(q) be the trace discriminant in an INTEGRAL K[q]-basis of
N_K, and A(q) its d/dq connection matrix. Then

    tr A=(1/2)*Delta_N'/Delta_N,
    Theta_(P,Q)=(kappa/2)*d log Delta_N,
    sum_(finite q values) Res Theta=(kappa/2)*B_fin(Q).

The weights of the finite residues are nonnegative integers. All boundary
places are included; no source-character averaging is used. The infinity
residue is the negative of that sum, not an omitted contradiction.
A hypothetical nonautomorphism forces B_fin>0 and a nonzero logarithmic
class. This is not the already exact source differential dQ.

The exact remaining target is

    delta(N_K) subset N_K,

or equivalently that Theta has no finite pole in its integral frame.
Polynomial regularity delta(C[x,y]) subset C[x,y] does NOT by itself
supply a proof of regularity at the missing boundary. A finite source
ansatz is also not automatically a full-rank stable K[q]-lattice.

Read `11-integral-different-and-logarithmic-source-trace.md` for the proofs,
including discriminant index corrections and a rational-frame falsifier:
for q=z^3, a forbidden frame change can erase tr A while the ramification
remains. Integral-basis invariance is a load-bearing hypothesis.

### A precise correction to the proposed contact-to-boundary route

On one actual normalized F=p branch with ord_s(t)=-b and source
J(F,G)=C*t^(T-1), define

    j_s=-ord_s(F_u)-b*T.

Then ord_s(dG)=j_s-1. Positive j_s means finite G, negative j_s a pole;
zero is impossible. It is transported through radial adapters only on
the SAME place, with the appropriate cover-ramification factor.
At a terminal positive contact, every t=infinity branch with finite
angular coordinate has j_s=-nD and is a pole of G. Thus R10-03's
root-switching EXISTENTIAL continuation is not an enumeration of every
finite-value ramification place. This is a limitation on a proposed
application, not a refutation of R10-03's stated theorem. See note 10.

### Exact polynomial-orbit growth and a stronger sufficient criterion

Let D_n be the pole divisor of the pair (delta^n x,delta^n y) on the
geometric P-generic fibre. If a_s is the larger coordinate pole order,
then for all sufficiently large n,

    D_n=sum_(s in S_fin)(a_s+n*e_s)[s],
    deg D_(n+1)-deg D_n=B_fin+|S_fin|.

This counts even unramified missing points. A coordinate with pole order
a at a finite-value point of index e has exact order -a-ne after n
iterations, not just an upper estimate.

Either sublinear total-degree growth of both coordinate orbits, or a
finite FULL-RANK delta-stable K[q]-lattice spanning C(x,y), would force
all four polynomial inverse identities. The criteria are proved in note
12; their universal producers are not constructed.

## Earlier results retained

### 1. Universal face-source exactness

Whenever the exact H6 auxiliary equation is

    W R E' - a R' E = -h R,

the normalized cyclic cover v^W=R satisfies

    d(E/v^a)=-(h/W) du/v^a.

Both sides have the SAME deck character. The source is already exact
there, not only after averaging. The first defect coefficient
C=-kappa R^(mn-m-n) E has the corresponding exact integrating-factor
primitive. This holds uniformly at the stated auxiliary-face scope.
It rules out that literal nonzero ordinary de Rham candidate, not every
stronger marked class. See 09.

### 2. Marked primitive image

For an infinity divisor D and a permitted primitive space W0 subset L(D),

    E(D,W0)=H^0(Omega^1(D+S))/dW0,
    0 -> L(D)/(W0+k) -> E(D,W0) -> E(D) -> 0.

E(D) injects into ordinary affine de Rham cohomology. An exact source can
therefore have an obstruction in the LEFT term because its primitive
violates descent or other marks. Affine shifts and the literal integral
coefficient lattice must be retained. See 01.

### 3. Saturated complete raw source

For all marks and all Jacobian rows Tg=b, a verified monomial
homogenization H,b_R satisfies

    b in im(T) iff (XY)^N b_R in im(H) for some N.

Unsaturated initial classes and generic saturation do not prove survival
on every coefficient fibre. Explicit specialization countercontrols are
included. R10-04 has overlapping saturation work, acknowledged rather
than double-counted. See 05.

### 4. Complete-boundary budget and polynomial inverse descent

Summing over every finite-value infinity place of Q gives

    B_fin(Q)=sum_s(e_s-1)=2g-2+d+r,

where d is the generic degree and r the number of poles. The packet
proves that C(P) is relatively algebraically closed in C(x,y), so the
geometric generic fibre has the correct full plane-map field degree.
Consequently

    B_fin(Q)=0 iff the polynomial Keller pair is an automorphism.

The forward proof passes through d=1 and elementary coprime-pullback
polynomial inverse descent, recovering all four identities. Finite-value
unramified boundary points are not silently discarded. See 06a/06b.

### 5. Local-nilpotence consumer

If delta is locally nilpotent, finite slice/Taylor sums construct the
inverse after identifying ker delta=C[P]. The local-nilpotence hypothesis
is not deduced universally. See 06.

## Calibration outcomes

| System | Exact outcome | Boundary |
|---|---|---|
| Corrected H5 | The shared-mode residue dual is a3-h3*a0=-kappa/9. The cyclic source form is exact; family A's source cover has genus one. | No ordinary nonzero H^1(O) class; full polar-image coverage remains at R9-04 scope. |
| Bottom affine moment | M'=h*kappa*tau^q, realized by five actual polynomial automorphisms. | Polynomiality does not force zero slope; the u-base is not the P-fibre. |
| B16, m0=0 | Exact Pell/norm conversion, retaining the nonlinear square and EVEN root descent. | No B16 emptiness, no m0!=0 coverage, and no universal identification of its source b with kappa. |

An all-M sheet-selector theorem gives the sharp infinity-pole degree
2M-1; its artificial selector cost is not imposed on Q without proof.
The three scoped calibrations have NOT been identified universally with
the new determinant-line class. R10-11's vertical component torsion is
likewise a complementary integral layer, not automatically B_fin.

## Exact replay and evidence

Run from this directory with Python 3 and SymPy:

    python check_calibrations.py
    python check_boundary_different.py

Observed pinned-source results: **47 + 701 = 748 exact checks PASS**,
Python 3.13.5, SymPy 1.14.0, both exit status 0. The new suite compares
independently constructed trace/connection matrices, integral and
nonintegral frames, monogenic-order index squares, monomial/cubic/elliptic
curve controls, complete contact source transport, exact orbit divisors,
rational-mate failures of descent and actual polynomial automorphisms.
These are identity controls, not a universal coefficient search.

`13-validation-and-continuation-handoff.md` records exact source Git blobs,
SHA256 digests, test groups, replay digests and the unsuccessful closing
inference. The old uploaded checker differed from its committed version
only by six comments; the EXACT committed bytes were reconstructed,
hash-verified and rerun without changing that repository file.
No repository-wide gate, Lean check or independent referee run was
performed. No result was promoted to PROVED HERE.

## File index

- 00: initial working packet and falsifiers.
- 01: global objects, marked primitive quotient and exact sequence.
- 02: H5 calibration; 03: bottom-moment calibration.
- 03a: sharp sheet-selector pole budget.
- 04: B16 calibration and square-character descent.
- 05: complete saturated marked source complex.
- 06: inverse/local-nilpotence consumers.
- 06a: boundary ramification budget and birational inverse descent.
- 06b: generic-fibre constant-field and component proof.
- 07: original exact tests; 08: primary references and source ledger.
- 09: universal literal face-source character exactness.
- 10: placewise source sign and contact-coverage limitation.
- 11: integral derivative-defect module and logarithmic trace invariant.
- 12: all-place orbit growth and full-rank stable-lattice criterion.
- 13: continuation validation, exact hashes and remaining implication.
- check_calibrations.py; check_boundary_different.py: executable evidence.

The unresolved step is the universal construction of integral trace
regularity, a full-rank stable lattice, or an equivalent complete marked
exclusion. Defining these invariants and proving their criteria does not
supply that construction. All work remains on the designated worker
branch, with no changes to main, max, other workers or the proof graph.
