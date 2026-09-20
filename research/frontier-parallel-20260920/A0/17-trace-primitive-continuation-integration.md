# A0-13--16 continuation: exact results, remote writes and remaining primitive gap

20 September 2026. This is a scoped integration/handoff record, NOT an
independent review or a new proof-status dashboard. All new claims retain
their recorded AUTHOR-PROOF or incoming PASS-WITH-SCOPE status. A0 and JC2
remain OPEN. Only research/frontier-parallel-20260920/A0/ was written.

Initial live main: `0b29f37d47a931aa0812acb6a8a42151d15ba253`.
Pre-write main for this handoff, read twice:
`c4a8164f9fa51ca16ad07a2905642b64ba5ace6e`.
The final comparison adds the normalized-correspondence packet and E work;
none changes the source, trace, codifferent or restricted-module dependencies.

## 1. Actual remote commits, not local-only artifact commits

The GitHub contents write actions were exposed in THIS continuation. They
were invoked on main and their written files were fetched back remotely.
These calls update remote main; no successful local git push is claimed.

| Mathematical packet | Actual remote commit | Verified blob |
|---|---|---|
| 13-algebraic-trace-image-and-kernel-cohomology.md, initial integration | a26eccb49d669a4545709d511f5f2ea00171ca1e | 300c97ff2ec8459fbb71fc1a7abee8366c9ba960 |
| 14-multiplier-rigidity-and-differential-idealizers.md | 5155446c36db146749d78f0799d5e78ea391e542 | c5c49009a513b04b00d4db9957ccc55a579897d0 |
| 15-canonical-radial-residues-and-integral-bracket-annihilation.md | 6a470cfedbc5993b1bd5a8876cee98236d6783d5 | 94d32e5d01768ed49e78142b0116ce4a099770d4 |
| 13, requested finite-flat proof repair | 6af40f797b0395fc7311c488ad5b07e242c0dce2 | e4b81450ba115df3bc3d39889b0341d3f64fc940 |
| 16-normalized-correspondence-determinant-defect.md | c78cddfe5da470619b484451ac410e911c81db7c | ed249c2c62cb0ebff93604b8b3eeafeb75a54be8 |

A0-13 and A0-16 integrate proofs previously delivered as UNPUSHED attachments.
The earlier local artifact commits are not being relabeled remote commits.
The overlapping finite-divisorial frame producer already on main as A0-10
was reused, not duplicated or counted again as a distinct discovery.

## 2. Exact mathematical changes

### Algebraic trace identity: a dependency bypass, not annihilation

For the complete reduced missing target image d and T=Tr(B), A0-13 proves

    T=A+D_A(d_U/d)+D_A(d_V/d),
    H^1_dR(T)=C^r,
    H^2_dR(K0)=C^r, K0=ker Tr, r=number of distinct target components.

The lower inclusion uses finite polynomial trace-dual frames of ACTUAL missing
prime ideals. The quotient by those generators is supported at finitely many
points and is zero by the polynomial-plane top-form identity plus the
explicit point-module lemma. Rational partial fractions compute H1.

This removes the analytic/minimal-intersection-module comparison as a
necessary dependency for THIS equality and THIS complete scalar-kernel
cohomology calculation. It does NOT automatically identify the module with
an intersection complex, compute every singular point multiplicity, or prove
a trace-regularity/closed-lift theorem. Those additional applications retain
their own exact hypotheses. No holonomicity or A0-07 exceptional-point
extension is used in the replacement proof.

### New multiplier and differential-operator rigidity

A0-14 proves, for every trace-regular A-submodule W in a finite separable
field extension which contains 1 and is stable under both target derivatives,

    {b in L:bW subset W}=A.

Powers of a multiplier have regular traces, so Newton identities make the
multiplier integral. The multiplier RING, not W, is finite over A. Its
connection makes Fitting ideals and its nonzero discriminant differential;
local freeness and a unit discriminant give a connected finite etale cover
of C^2, hence A itself.

For the actual H,Hsat,K0,H0,Hsat_0 this leads to the ALL-finite-order identity

    {T in D(B):T W subset W}=D_A.

Iterated commutators with P,Q extract each top PBW coefficient as a
multiplication operator; multiplier rigidity and induction prove the result.
No A-finiteness of these restricted modules is assumed.

The original source Euler field preserving any one of those modules would
already force A=B: finite homogeneous spectral projections recover the
independent linear parts of P,Q. This gives all four inverse identities
under that added preservation premise. It is not a proof of the premise.
The statement does not cover an arbitrary infinite-order/nonlocal homotopy.

### Canonical residue evaluator and a real but limited annihilation subspace

For c in K0, let Hc=sum c_n/(n+2) in the ORIGINAL source homogeneous grading.
The polynomial form eta_c=Hc(x dy-y dx) satisfies d eta_c=c dx wedge dy.
A0-15 traces that primitive AFTER its reconstruction and defines

    R_i(c)=Res_(h_i) Tr(eta_c).

It proves that R is onto C^r and its kernel is exactly D_U K0+D_V K0.
Sufficiency includes the missing adapter: a rational target primitive f
has both derivatives in T; its class in the finite-point quotient A[1/d]/T
is horizontal and hence zero, so f belongs to T and lifts to an actual
source polynomial. No multiplication closure of T is used.

For the finite source-kernel class c_a, R_i(c_a)=ord_(h_i)b_a, recovering
its positive missing-sheet determinant weights, NOT annihilating them.
Scalar-blind same-image combinations are retained in Hsat_0 even when the
scalar evaluator vanishes.

Independently, for EVERY s,t in the actual integral normalization S,

    c_st=J(s,t)-Tr(J(s,t))/mu

has the EXPLICIT Hsat_0-valued polynomial primitive

    s dt-(1/mu)F^*Tr(s dt).

This uses D(S) subset S^vee and Tr(S D(S)) subset A. It supplies genuine
annihilation for centered integral brackets. It does not cover arbitrary
polynomial brackets or trace-dual frame brackets by fiat.

### Source-trivial determinant defect: exact normalized complementary module

A0-16 keeps both base changes of the missing ideal I=p_E explicit:

    I tensor_S B=B,
    N_E=(S/I) tensor_A B !=0.

A polynomial separability idempotent in S tensor_A B splits off the actual
source section. N_E is zero on that diagonal but entirely on the complementary
finite projective B-module. Its inclusion determinant is h(P,Q)^f, and at
every retained source divisor over h its length is f, not e*f.

Thus source triviality cannot be used to make the TARGET-pushforward
inclusion determinant a unit. The missing defect survives on a precise
same-source object. The exact-J=1 localized quadratic control explicitly gives
N_E=B_*/(1-t) on the complementary factor; the polynomial non-Keller F2
control gives IB=B with nonunit determinant x. No complementary algebra is
asserted etale, trivial, or a polynomial plane.

## 3. Incoming reviews and the repair actually made

The following reviews ARRIVED ON MAIN; they were not performed by this author:

* A0/12-luna-review-source-kernel-matrix-factorization.md, blob
  b3cafab9a00451bba4bc114a14c9d1563eb64388: passes SK/TK with scope and
  requires an explicit two-dimensional Cohen--Macaulay finite-free argument.
* A0/14-luna-review-algebraic-trace-image.md, blob
  c9637a48ad586630afd2cce94297b545e6e792fc: accepts T/K with that same
  finite-flat repair; leaves annihilation and further IC applications open.
* A0/15-luna-review-multiplier-rigidity.md, blob
  2eb8ad1992f64215e920e32c3dbee5d04627d5ff: accepts multiplier and
  finite-order stabilizer statements at their hypotheses; preservation itself
  remains unproved.

A0-13 Section 2 was UPDATED REMOTELY using its fresh blob SHA to insert the
requested repair: reflexive S-modules are maximal Cohen--Macaulay on the
normal surface; the two target parameters are regular at every point above
a closed target point; depth over A_m is two; Auslander--Buchsbaum gives local
freeness and Quillen--Suslin gives global freeness. The repaired paragraph
was fetched back remotely at 6af40f79. No finite-flat premise was silently
added, and no independent verification of the edited version is claimed.
A0-14 Section 9 already supplies the same argument. A0-15 and A0-16 have
not acquired an independent review in this handoff.

## 4. First remaining implication, without reversing its direction

The boundary c_full/c_a is already nonzero in the restricted hull cohomology
under the stated source hypotheses. An ordinary B-valued polynomial primitive
already exists. Reproving either fact is not the desired contradiction.

The integral-bracket theorem has not been connected to that boundary class:
frame entries lie in B, but one side is only in a trace-dual/divisorial
lattice, not both sides in S. Products being trace-regular and the SUM
sum g_i h_i=1 do not make all factors integral or make individual products
units. The local logarithmic form z^-r d(z^r) records the failed extension.

A sufficient genuinely new input for that route would be an independently
source-forced decomposition of this particular c_full into centered integral
brackets plus already Hsat_0-exact terms. No such decomposition is asserted.
Other routes may replace it by a contradiction in the normalized complementary
module or a different source invariant. The fixed finite source and its actual
restricted primitive space must remain the same in both evaluations.

Neither source-radial preservation, arbitrary finite-order source operators,
source ideal triviality, all target moments, nor replacing Hsat_0 by K0 has
supplied that missing implication. No top-level red parent is removed.

## 5. Finite review obligations, not invented receipts

For A0-13: verify the inserted depth/free argument and trace-dual polynomial
descent; reconstruct the arbitrary-size point-module lemma, both rational
primitive descents and the two long exact sequences.

For A0-14: verify finite generation of the MULTIPLIER RING, differential
Fitting/discriminant ideals, the separable-domain hypothesis, PBW commutator
extraction and both mu=1/mu>1 trace-zero cases. Do not extend the theorem to
an arbitrary integration operator or a localized target.

For A0-15: check canonical radial signs and the full coefficient trace;
verify that zero residues give a primitive in T before lifting to B; prove
every coefficient of the integral-bracket primitive lies in Hsat_0; reject
the substitution of a dual lattice for S. Replay the non-Keller c=J(F2)
control, where Tr(c)=0 does NOT make the traced source volume closed.

For A0-16: verify both base rings, the polynomial separability projector,
complementary block and length f; replay both literal controls. Deleting the
first-factor missing boundary before measuring N_E is a deliberate mutation
which must be rejected, not a proof of vanishing.

Controls and expected identities are finite and explicit in each packet;
all-degree assertions have written proofs. No CAS, Lean or fresh independent
model was executed by this author. Upstream checker receipts were read as
upstream evidence, not copied as new execution.

## 6. Read chain and execution limits

Major live refs resolved and compared in this continuation:

    0b29f37d47a931aa0812acb6a8a42151d15ba253
    b3543966b38486504e53e605f72135169e770931
    34f558c8cebfa23686dc34422cb7aed25b4bd343
    b74411c0caa3cbcff24e6d7a53426c8c452a13fa
    e404c29bd5d41da69d238965a0504fdd6c8706be
    ae47b92d20fa5045735058d0c11aef3262f94418
    d9947832ada3ca959ae8e6e0d72d79cb77a867d1
    b8db915e193164d7888dc6a4f56e4307e4105d0e
    6af40f797b0395fc7311c488ad5b07e242c0dce2
    c4a8164f9fa51ca16ad07a2905642b64ba5ace6e

The revised AGENTS/PLAN at e404c29b and revised research-workflow at d9947832
were read. Their changed mathematical warnings and review boundaries were
retained; no strategy/dashboard rewrite was made from this lane.

Direct Git network access failed with 'Could not resolve host: github.com'.
Thus no local clone, repository gate or local git push was performed.
The available contents API DID commit the mathematical packets to remote
main, and written content was fetched back at the actual returned commits.
Concurrent edits were preserved; no reset or force push occurred.

Primary Stacks pages 032L, 07Z6, 0BVH, 0AVT and 00R4 and the Quillen--Suslin
reference specified in the notes were checked at their relevant scopes.
The references establish the stated classical algebra, not A0 annihilation
or historical novelty. Complete bibliography/dashboard changes are proposed
for coordinator integration, not performed outside this write scope.
