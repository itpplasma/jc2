# Independent audit: ordered simultaneous-event repair and source capacity

Date: 2026-09-21.  Reviewer: independent focused audit at merge
`f08caaf84a996abe37684d92c5462ccab5109f7c` (parent
`3cff7594e2d0a4ab290086e6334fedfb9c0f0963`).  I read `AGENTS.md` and the
`proof-audit` skill before auditing.  No authoritative file was edited.

## Frozen inputs

The audited packet is
`research/frontier-prompts-20260921/UNION-CORE/ordered-multicore-c00b3ee8-astra/`.

| file | SHA-256 |
|---|---|
| `proof.md` (changed proof) | `d5060688c803d1a0cbb057656c86d993243de0506d7e62a78fcda36fb09914f7` |
| `review-addendum.md` | `c92205beb2cc8b6d63fdbfa0bc089c37374ac8819264bd23153cb44dd49db1d4` |
| `source-capacity.md` | `6e2a9d72965af43a0c49e5334d077f393f04525ae02d692d13e7b2871e676528` |
| `check_ordered.py` | `e7dc6f4e73470aa6ab08ab7a30e376c04ae212fe38b1671d22494f969a9695c0` |
| `check_capacity.py` | `c75f90c08cc0d05c75debf3a0b691fd152ac945a95a07dacfa93169cab2710cc` |

The earlier review at `review-ordered-multicore-663c97d4/review.md` was used
only for its already reviewed 8f3094a6 suffix.  It is not silently transferred
to the changed proof or to `source-capacity.md`.

## A. Simultaneous node/collapse repair

**VERDICT: REPAIR.**  The first proof's omitted bridge is repaired exactly in
the changed proof.  The repaired theorem can be restored at its full stated
nonnegative-real-centre scope (for the displayed family and its stated
actual-source hypotheses).  The original 8f3094a6 bytes themselves retain
only the previously reviewed distinct-event scope; this verdict is for the
changed `proof.md` plus `review-addendum.md`.

### First bad bridge

The old collapse paragraph asserted that all exterior puncture trajectories
extend collision-free through a collapse disk.  That assertion is false as a
literal event-list assertion: an outer pair can have a node at the same base
value as a different component's collapse.  The exact repair is not a
perturbation or a genericity assumption.

For (r=3,k=2), with centres (1,theta,3),

\[
 f_1-f_3=\frac4{27}(90u^3+65u^2-400u-484),
\]

and the cubic has exactly one root (theta in (1,3)) and is squarefree.
At (theta), (f_1=f_3>0), so the outer components have three distinct
nonzero common (v)-values; the simple difference gives transverse nodes.
The middle component has (f_\theta(\theta)=0), hence its three punctures
collapse at (v=0).  Thus this is genuinely the omitted simultaneous
node/collapse event, not merely a labelled-puncture example.

The all-parameter event analysis in `proof.md` §2 supplies the needed
uniform replacement: same-side radii are strictly ordered; every even-(k)
opposite-side crossing is unique and transverse; and at a fixed positive
(u) two distinct crossings have different radii.  Hence every finite
simultaneous event consists of one or more disjoint nonzero node disks and,
possibly, one central collapse disk.  A node never involves the collapsing
component, because its roots are at (v=0) while every outer crossing is at
(v\ne0).

### Relative factorization and common frame

Shrink a base disk around the event and choose a central disk Δ about
(v=0), together with pairwise disjoint disks Δ_j about all nonzero node
values.  The root paths on the actual upper bypass stay in their assigned
disks, with an empty annulus at each boundary.  Isotopy extension in each
disk, relative to its boundary and with the section point (v=0) fixed in
Δ, realizes the actual root motion.  The supports are disjoint, so the
central motion and all outer half-twists commute as actual supported
motions.  This is a factorization of the given curve's motion; no node is
moved to a new base value and the polynomial divisor (D) is not deformed.

The phrase in the addendum about an isotopy “over the whole base disk” is
understood in the only needed sense: the noncolliding roots are trivialized
over the disk, while each colliding cluster is trivialized along the
punctured bypass/upper semicircle.  No punctured-fibre trivialization through
the critical value is required or claimed.

Each outer node has the same exterior stem for its two meridians.  The local
ordinary-node relation ([a,b]=1) holds in the full complement group.  The
two Artin conventions therefore reduce respectively to

\[
 (aba^{-1},a)\equiv(b,a),\qquad
 (b,b^{-1}ab)\equiv(b,a)
 \pmod{[a,b]=1}.
\]

After matching component labels at the exchanged endpoints, the meridian of
each component is the same group element as before.  This argument does not
assume that either of (a,b) was already in the acquired subgroup.  With
several simultaneous nodes, the disks and supported relations are disjoint.

For the central cluster, its actual (k/r) (or ((r+k)/r) at a zero
centre) winding remains inside Δ; no permutation-of-labels shortcut is made.
Comparing the two combs changes an older outer meridian only by

\[
 wmw^{-1},\qquad w\in\pi_1(\Delta\setminus\{
 \text{central punctures}\})\subset K_i.
\]

The same prefix of the single section path bases (K_i) and the source sheet
set (A_i).  Apply the outer node relations first, then the central
correction.  Since the supported motions commute before quotienting, there is
no unaccounted mixed pure-braid correction; after adjoining (K_i), every
such (wmw^{-1}) remains in the acquired subgroup.  This also covers a
simultaneous event at which the node meridians had not previously been
acquired.

The one-path induction and the monic-fibre surjection from the original
review are unchanged.  Therefore all final-fibre meridians lie in the
subgroup generated by the prefix-based full local groups (K_i).  The
C/287--288 source ledger then gives the same common fixed sheet contradiction;
outer nodes are relations only and incur no selected source-point charge.

### A status fields

**REVIEWED SCOPE:** The simultaneous-event replacement, including the exact
cubic witness, all simultaneous outer nodes, common stems, node relations
without prior subgroup membership, central-collapse commutation, the shared
connector/source frame, zero-centre initialization, ordered induction, and
the already reviewed source composition.

**FIRST BAD BRIDGE:** The original collision-free exterior-trajectory claim
at a collapse value.

**REPLACEMENT ARGUMENT:** Disjoint Δ/Δ_j supported isotopies along the
actual upper bypass, followed by common-stem node relations and the
relative-inner-disk (K_i) correction.

**CONDITIONAL SUFFIX THAT SURVIVES:** The displayed ordered family with
distinct nonnegative real centres is excluded as a complete reduced
nonproper divisor of an actual degree-μ Keller map for every μ>1, under the
C/31, C/126, C/201--202 and C/287--288 source hypotheses. Common triangular
affine/shear transports remain in scope.

**NON-CLAIMS:** No realification of arbitrary complex centres; no theorem for
arbitrary complete divisors; no pure-braid or independent-rewhiskering
principle; no universal UNION-CORE closure.

**REOPENING CONDITION:** Reopen if a later version uses an isotopy through the
critical fibre, fails to give common exterior stems, changes the section
prefix separately for local groups and source sets, or treats the finite
checker as a topology proof.

## B. Source-capacity certificate

**VERDICT: PASS (scoped).**  The source theorem and its two stated family
exclusions are correct under the exact complete actual-source hypotheses
listed in `source-capacity.md` and inherited from C/126, C/201--202 and
C/287--288.  This is a separate result; it is not inferred from A and does
not produce a certificate for arbitrary divisors.

### Source theorem reconstruction

For a component meridian, (J_i=\operatorname{ind}(\sigma_i)) and the
missing part has at least one cycle, so (0\le J_i\le e_i-1).  At a finite
analytic branch β of multiplicity (m), a generic local projection gives
the full branch complement (m) conjugate positive meridians.  C/126's
distinguished-branch factorization makes these meridians transitive on each
assigned missing local orbit (O).  With

\[
 a_O=|O\setminus R_\beta|,\quad r_O=|O\cap R_\beta|,
 \quad j_O=\operatorname{ind}(\sigma_\beta|O),
\]

the cycle-tree inequality gives

\[
 |O|-1\le m j_O,\qquad r_O\le m j_O-a_O+1.
\]

For a fixed branch occurrence, C/126 supplies

\[
 \sum a_O=e_i,\qquad \sum j_O=J_i,
 \qquad t_\beta\le\sum(a_O-j_O)=e_i-J_i.
\]

Therefore

\[
 \sum_{O\text{ assigned to }\beta}r_O\le(m-1)J_i.
\]

The orbit-to-defect identity Δ_y=Σ_O r_O and the original source ledger

\[
 \mu-1=\sum_i e_i+\sum_y\Delta_y
\]

then imply

\[
 \mu-1\le \sum_i(e_i+I_iJ_i)
 \le \sum_i(1+I_i)e_i-I,
 \quad I_i=\sum_{\beta\subset C_i}(\operatorname{mult}\beta-1).
\tag{B1}
\]

At every finite target point, the same source ledger gives

\[
 \sum_i b_{(y,i)}e_i\le\mu.
\tag{B2}
\]

For weights satisfying (C), multiply (B2) by λ_y and use the column
inequalities:

\[
 \sum_i(1+I_i)e_i\le L\mu.
\]

Combining with (B1) yields

\[
 (1-L)\mu\le1-I.
\]

Thus (I\ge2,L\le1) is impossible, and (I=1,L<1) is impossible.  The
boundary (I=1,L=1) is correctly left open.

No branch multiplicity is substituted for the number (b_{(y,i)}) in (B2),
and no fixed missing one-cycle is silently counted as a retained source
point.  The proof uses the original sheet action and connectors, not a
reconstructed quotient source or normal generation.

### Complex family application

For nonzero distinct complex centres, the parametrizations are finite
birational; the two leading distinguishing coefficients of

\[
 f_a(u)=(u-a)^k(u+\alpha a)^r
\]

are (-k(1+\alpha)a^2/2) and
(-k(1-\alpha^2)a^3/3).  Equality of two such polynomials forces equality
of the nonzero centres.  Each component has one unibranch point of
multiplicity (k) and one ordinary (r)-fold point with (r) smooth
analytic branches, so (I_i=k-1).  At the selected ordinary points
(y_i=(-\alpha a_i,0)), extra branches from other components can only
increase the incidence counts; the (y_i) themselves are distinct.

For (k\ge2) and (hk\le r), put

\[
 T=\{y_i\},\quad \lambda_{y_i}=k/r,
 \quad L=hk/r\le1.
\]

Every column receives at least (r(k/r)=k=1+I_i), and
(I=h(k-1)\ge2), so the source theorem excludes the complete divisor for
all μ>1.  This remains valid on opposite-centre infinity walls and on
finite cusp/multiple-point coincidences because those add branches rather
than remove the (r) branches at (y_i).  A zero centre is correctly
excluded from this application: its two displayed intrinsic points merge
and (I_i=r-1), not (k-1).

For (k=1), all finite analytic branches are smooth and the capacity bound
forces every Δ_y=0, hence μ=1+\sum e_i.  If all (e_i\le1), every component
meridian is the identity (a nonidentity permutation cannot have support one);
normal generation by one meridian per irreducible component then makes the
actual complement action trivial, contradicting its connected degree-μ
action.  Thus (E=\max e_i\ge2).  At the (r)-fold point of a component
with (e_i=E), (B2) gives (rE\le\mu\le1+hE), hence

\[
 (r-h)E\le1,
\]

which is impossible for (r\ge h+1).  The packet correctly makes no claim
for (k=1,r\le h).

### B status fields

**REVIEWED SCOPE:** The full conditional source-capacity theorem; its branch
generator, orbit-index, orbit-to-defect and weighted-certificate steps; the
nonzero-complex-centre family for (k\ge2,hk\le r); and the (k=1,r\ge h+1
endpoint.

**FIRST BAD BRIDGE:** None inside that scope.

**REPLACEMENT ARGUMENT:** None required.  The exact source hypotheses must
remain attached to every use.

**CONDITIONAL SUFFIX THAT SURVIVES:** The certificate is only a conditional
producer: configurations without weights satisfying (C), the equality case
(I=1,L=1), (k\ge2,hk>r), (k=1,r\le h), zero centres in the displayed
complex application, and arbitrary divisors remain open.

**NON-CLAIMS:** No arbitrary certificate existence, no based-generation
theorem, no universal UNION-CORE exclusion, no realized Keller source for
the equality mutation, and no novelty certification.

**REOPENING CONDITION:** Reopen if a consumer drops completeness or actual
finite normalization, C/126 missing-branch separation, the common connector
frame, full analytic-germ meridional generation, or the distinction between
branch count and branch multiplicity.

## Checks and independent oracle

Commands run at the frozen worktree (Python 3.14.6, SymPy 1.14.0):

```text
python3 research/frontier-prompts-20260921/UNION-CORE/ordered-multicore-c00b3ee8-astra/check_ordered.py \
  --output research/frontier-prompts-20260921/UNION-CORE/review-ordered-addendum-f08caaf8/ordered-checks.json
PASS_AUTHOR_EXACT_CHECKS; assertions=5604; mutation_controls_detected=12

python3 research/frontier-prompts-20260921/UNION-CORE/ordered-multicore-c00b3ee8-astra/check_capacity.py \
  --output research/frontier-prompts-20260921/UNION-CORE/review-ordered-addendum-f08caaf8/capacity-checks.json
PASS_AUTHOR_EXACT_CHECKS; assertions=4895; mutation_controls_detected=9

python3 -B research/frontier-prompts-20260921/UNION-CORE/review-ordered-addendum-f08caaf8/check_independent.py
PASS_INDEPENDENT_ALGEBRA {'simultaneous_witness': True, 'capacity_sign_grid': True, 'endpoint_grid': True}
```

The packet checkers test exact algebra, finite permutations and mutations;
they explicitly do not certify topology, source applicability, or universal
quantifiers.  `check_independent.py` is a separate small oracle for the
cubic witness and certificate signs (SHA-256
`e27c717f716c4d7eb068748540e21611adb9a1d7e38a5ac72018302039945b2a`); it
also is not a topology proof.

## Required graph/plan status correction

The already integrated node `C_20260921_ORDERED_TIED_INFINITY_MULTICORE`
should no longer say that full nonnegative-centre uniformity is OPEN because
of the simultaneous event.  Update it to `INDEPENDENT-PASS-WITH-SCOPE`, point
its review to this file (while retaining the earlier review as a historical
dependency), and state that the changed proof now covers all distinct
nonnegative real centres, including simultaneous outer-node/central-collapse
values.  Keep the existing boundaries: no arbitrary complex-centre
realification, no arbitrary complete-divisor producer, and no universal
UNION-CORE closure.  Keep the C/287--288 composition conditional on its
reviewed actual-source hypotheses.

`source-capacity.md` is a distinct theorem and must not be folded into that
ordered-generation node.  Add a separate graph entry, if promoted, at
`INDEPENDENT-PASS-WITH-SCOPE`, depending on the already reviewed source-index
identity, C/126 branch separation, the actual-source interface, and C/287--288;
record the exact residual ranges above and that existence of a certificate
(C) for an arbitrary divisor remains OPEN.  Do not mark the universal UNION
frontier closed.
