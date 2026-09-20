# Luna review: general simultaneous Nori ledger

20 September 2026. **PASS, explicitly scoped.** This is an independent
proof audit of `C/06-general-nori-ledger.md` and its arithmetic checker. It
does not promote a source adapter or the universal positivity claim.

## Frozen review packet

The review input was frozen before reading at

    checkout HEAD = 2d8046fd8ecfc915334425a0ce0e846a9a34c7db

with these exact SHA-256 digests:

    C/06-general-nori-ledger.md
    0dd66023cc7de2b9f894f522599598f5f5455d22f56183c55fb9ebdc43a1d8fb

    C/check_general_nori_ledger.py
    5d62961751c2e8cda6eeb2b27d1140eac5c5fcfe75b605fe241c74f9be818ba2

The candidate's stated source pin `a0d1429d...` does not contain these
untracked paths (`git ls-tree` is empty for both). The mathematical review
therefore applies to the frozen file digests above, not to a falsely implied
Git blob; this is a provenance repair still needed at integration.

## Reviewed scope and verdict

**VERDICT:** PASS for the rational intersection/genus ledger and the
simultaneous Nori interface under its explicit geometric hypotheses.

**REVIEWED SCOPE:**

* self-intersection and delta/genus identities for each irreducible component
  in one global point-blowup sequence;
* rational and positive-genus formulas, including off-component, shared,
  terminal multiplicity-one, and retained-pair-node conventions;
* the reducible nodal Nori application with the full boundary and all
  component inequalities;
* the exact scope of the integer checker and its mutation controls.

**FIRST BAD BRIDGE:** none within this scope. The remaining universal step is
source production of a resolution satisfying the hypotheses, not an error in
the ledger once such a resolution is supplied.

## Independent reconstruction of the ledger

Let (d_i) be the projective degree of the image ̄(C_i), and let (m_{i,b})
be the multiplicity of the strict transform of (C_i) at the (b)-th global
center, with zero when that center is off (C_i). A blowup gives, independently
of genus,

    (C_i after blowup)^2 = (C_i before blowup)^2 - m_{i,b}^2,

so after all centers

    C_i^2 = d_i^2 - sum_b m_{i,b}^2.                         (1)

For the normalization of ̄(C_i) of genus (g_i), the plane arithmetic-genus
formula and the blowup delta recursion give, when the only unblown singularities
are ordinary self-nodes counted by (n_i),

    (d_i-1)(d_i-2)
      = 2g_i + 2n_i + sum_b m_{i,b}(m_{i,b}-1).             (2)

Subtracting twice (n_i) from (1), then using (2), gives exactly

    C_i^2 - 2n_i
      = 3d_i - 2 - sum_b m_{i,b} + 2g_i.                   (3)

For rational components (g_i=0), this is the candidate's (L), and strict
positivity is exactly

    sum_b m_{i,b} < 3d_i - 2.                              (4)

The calculation handles a center shared by components componentwise: a smooth
branch through it contributes one, while an off-component branch contributes
zero. A terminal smooth center contributes (m=1) to self-intersection and
zero to the delta sum. These are precisely the linear costs in (3), not
square costs.

The pair-node convention is correct. A transverse intersection of distinct
components is smooth on each individual (C_i), so it contributes neither to
the normalization genus formula nor to (n_i). It is nevertheless an ordinary
node of the reduced union (C=\bigcup_i C_i), and therefore belongs in the
nodal-divisor hypothesis. The imported Nori scope reviewed in
`C/08-nori-orevkov-primary-scope.md` calls this component count (r(C_i)):
incident pair intersections are not silently added to the self-singularity
count. If a different theorem convention is used, its larger node count must
be substituted before applying Nori; (3) alone does not authorize that change.

## Simultaneous reducible Nori application

Under the imported `NORI83-P327` statement, the kernel

    pi_1(X minus (C union E)) -> pi_1(X minus E)

is abelian when (X) is smooth projective, (C) is a reduced nodal divisor,
(C_i^2>2r(C_i)) for every irreducible component, and (C) meets the second
divisor (E) transversely. The ledger supplies (C_i^2>2r(C_i)) only when
(r(C_i)=n_i) is the self-node count and (4) holds for **every** (i).
One failing component cannot be discarded.

The application is valid with the following full-resolution reading of the
candidate's hypotheses:

1. `pi` is one embedded/log resolution of the whole reduced divisor
   (D\cup L_\infty), not separate componentwise resolutions. Its final
   reduced total transform (E) is SNC; no residual branch lies at a boundary
   crossing, no C--C--E triple remains, and all retained C--C intersections
   are isolated transverse pair nodes.
2. Every affine blowup center lies over (D). The final (C_i\cap E) points
   are smooth points of the relevant component and of (E), with transverse
   local branches. These are the actual hypotheses needed for the Nori
   interface, not just a degree passport or a common point at infinity.
3. (E) is the **full** reduced total transform of (L_\infty) and every
   exceptional divisor from every chosen affine or infinity center.

With (S_{\rm fin}) the finite images of the affine centers, (2) and (3)
give

    X minus E = P^2 minus (L_infty union S_fin)
              = A^2 minus S_fin.

This is simply connected because a finite subset of complex (A^2) has real
codimension four. Since (S_{\rm fin}\subset D), the other complement is

    X minus (C union E) = A^2 minus D,

so the Nori kernel is the whole affine complement group. If the word
“resolving” were interpreted more weakly than this full embedded-resolution
reading, the three conditions above are the exact repair; partial boundary,
an off- (D) affine center, or a boundary triple invalidates the whole-group
identification while leaving only Nori's abelian-kernel conclusion.

## Checker audit and replay

The checker was executed independently from the frozen file:

    python3 research/frontier-global-20260920/C/check_general_nori_ledger.py

It exited zero and printed the four mutation rejections, the three rational
profiles, the positive-genus cubic repair, and

    PASS: 3 global-center rational profiles, pair-node convention,
    positive-genus repair, and 4 mutations.

I also reconstructed the three profile identities and the genus-one cubic in
a separate short exact-integer command; it returned

    (d,sum(m),n,g,left) = (3,5,0,0,2), (4,5,2,0,5),
                           (6,8,6,0,8), (3,0,0,1,9)
    PASS: independent profile reconstruction and pair-node convention

The checker is appropriately scoped as arithmetic support. Its `Profile`
tuples are synthetic metadata: it does not construct parametrized plane
curves, prove that a global center list is geometrically realizable, resolve
singularities, verify SNC incidence, or check Nori's imported theorem. The
`m'=2` row therefore demonstrates that the formula does not syntactically
exclude nonprimitive degree data; it is not an existence example of an actual
JC2 nonproper component.

## Surviving conditional suffix and open gap

The valid suffix is:

    actual full resolution + all-component strict inequalities + full boundary
      => abelian kernel, and (when the full-boundary adapter applies)
         abelian affine complement.

The first unresolved universal implication remains

    actual polynomial Keller nonproper divisor
      => a single global resolution with (4), nodal/normal-crossing scope,
         and the required complete source-labelled application.

No positivity for all source trees, no exclusion of (m'_i>1), no treatment of
non-nodal singularities, and no JC2 conclusion is established here.

**UNNECESSARY DEPENDENCIES:** coprimality, (m'_i=1), a one-component
assumption, and a prescribed infinity multiplicity sequence are unnecessary
for the ledger itself; only the actual projective degree, normalization genus,
and global center multiplicities enter.

**REOPENING CONDITION:** freeze an actual multi-component resolution tree and
its affine node census, verify the full-boundary source adapter, then apply the
ledger component by component before consuming Nori.
