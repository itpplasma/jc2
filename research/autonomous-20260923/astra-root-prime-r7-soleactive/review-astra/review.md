# Independent Astra review: sole-active root capacity

VERDICT: INDEPENDENT-PASS-WITH-SCOPE.

Fresh independent audit, 23 September 2026. No bad bridge found in the
frozen root-budget implication. No authoritative state or Git index edits.

## Frozen inputs and dependency checks

Base recorded in the freeze:
`d23f3842787691667a51614eedc15eee6fb96887`.
Candidate patch SHA-256:
`48b445a624d5b62670bcb1056f5611c0ab216d611afc7996cc613ab1726ab950`.

I recomputed the patch digest, checked exact equality of the added proof
text with `proof.md`, and verified all six source hashes in `freeze.json`:
Theorem R, its independent Luna review, the uniform small-support
monodromy document, BB7/MG, SA9, and the BM2 trigonal window. All matched.
No Git operations were performed; the base identifier is the recorded
freeze base, not a newly checked Git ancestry claim.

I read the scoped Theorem R statement and its existing review, the generic
inertia formula in section 5 of the monodromy document and section 2 of
BB7, the SA9 count, the BM2 multi-cycle window, and the three-dimensional
normalization control. I also inspected the GI statement and its
visible-face argument in `row8c-nonmonomial-poleone-max/proof.md` as a
cross-check of the GI corollary already included in the pinned Theorem R
dependency. This review composes the existing reviewed Theorem R; it does
not replace its independent geometric audit.

## Reconstructed implication

For each distinct nonzero root of the positive-pole D0 leading coefficient,
Theorem R supplies a distinct missing prime of the same finite normalizer
Y, with transverse ramification index at least two. A finite map cannot
contract such a prime to a point. Its image is a branch curve, so under
the sole-active hypothesis it is W.

At a generic point of W, avoid singularities and special residue fibres.
A prime with ramification index e_i and residue degree f_i contributes
exactly f_i disjoint cycles of length e_i. Every ramified prime is missing
because the retained original plane map is etale. Thus, for the full
collection of ramified primes over W,

    c = sum_i f_i >= k >= number of distinct nonzero roots.

Here k is the number of ramified missing primes, and each f_i is a positive
integer. Index-one missing companions contribute fixed sheets only;
companions over other inactive components likewise contribute no
nontrivial generic W-meridian cycles. Their presence does not weaken the
inequality.

For c=1, there is exactly one ramified prime over W and its residue degree
is one. The normal index need not be one and is not inferred to be one.

## GI consumer and exact scope

The inspected GI corollary requires the reviewed original-source visible
contract, in particular m>=2, r=mD, ord_0(a)=D, and a chosen nonzero root
whose multiplicity is not divisible by r. The primitive argument then
forces a different nonzero root of multiplicity divisible by r: its
rational primitive coefficient has a zero at the chosen root, a nonzero
finite limit at infinity, and therefore a finite pole, which cannot be
at zero or at the chosen fractional-multiplicity root.

Theorem R applies to both roots. Therefore this contract is impossible
on a sole-active single-cycle source, including arbitrary unramified
companions. This is a conditional source adapter; the source is not
automatically admitted to the visible contract.

The SA9 count c=1, u=0 is consistent with its displayed inequalities and
is merely an application context. The unreviewed SA9 exclusion is not a
dependency of the root-capacity theorem. The repaired face
a=B^6(B-1)^4 has only one nonzero root and does not supply the required
visible contract, so this result does not exclude it by itself.

## Controls, minimization, and nonclaims

Separate local transverse covers of indices three and two over the same
target curve give meridian type (3)(2). This correctly refutes the
inference from one active target curve to one ramified source prime.
It is a local control, not a asserted global Keller realization. The
recorded mu=10 trigonal 3+2 window has c=2, so two roots alone produce no
contradiction there.

The inertia inequality itself is a general finite-cover fact. The
substantive plane-specific input is Theorem R's surface base-point and
two-form argument. Consequently this composition does not force the
three-dimensional normalization control to be invertible.

Unnecessary dependencies for the central inequality: the SA9 exclusion,
MG's generation and collision inequalities, and the trigonal window.
They explain applications and limits but are not used to prove capacity.

FIRST BAD BRIDGE: none within this scope.

NON-CLAIMS: no universal chart admission, new general R7 exclusion,
exclusion of every sole-active source, bound of one for multi-cycle
sectors, or unrestricted JC2 conclusion.

REOPENING CONDITION: produce two distinct nonzero leading roots on one
original toric D0 of an actual single-cycle residual source, or establish
its admission to the exact reviewed GI visible contract. The current
missing bridge is root production, not the capacity count.
