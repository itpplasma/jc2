# JC2 dashboard

The unrestricted two-dimensional Jacobian Conjecture over C is **OPEN**. No
polynomial plane Keller counterexample has been found either. Nothing on `main`
is a proof of JC2 merely because it is present in the repository.

This is the only live dashboard. History and killed routes belong in
`docs/route-ledger.md`; exact imported theorems in
`docs/literature-statements.yaml`; structural dependencies and blocked
inferences in `docs/proof-graph.yaml`; execution rules in `AGENTS.md`.

## Terminal target

For every `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, prove `(P,Q)` is a
polynomial automorphism and construct `A,B in C[U,V]` with

    A(P,Q)=x,  B(P,Q)=y,  P(A,B)=U,  Q(A,B)=V.

The alternative terminal outcome is an explicit characteristic-zero
polynomial Keller pair with independently verified noninvertibility.

## Reviewed structural input

| Result | Scope | Status |
|---|---|---|
| U1 quadratic classification | complete `deg_y P=2`, unrestricted mate degree | AUTHOR-PROOF |
| U2 cubic classification | complete `deg_y P=3`, unrestricted mate degree | AUTHOR-PROOF |
| U5/C0 reduction | degree-minimal nontriangular nondivisible counterexample reduces by legal moves to RNS | INDEPENDENT-PASS |
| RNS all-row recurrence | arbitrary coprime `r,s>1`, one inhomogeneous endpoint | INDEPENDENT-PASS |
| Half-divisibility | `a^r | p_1^2`; for `r=2`, `a | p_1` | INDEPENDENT-PASS |
| Two-edge coupling | short boundary root is monomial | INDEPENDENT-PASS |
| Shared signed face | first signed forms are `H_E^r,H_E^s` in the original ring | INDEPENDENT-PASS |
| Normal-cofactor rigidity | literal stripping cannot preserve Keller | INDEPENDENT-PASS |
| Conductor identities | explicit collision/conductor polynomial; degree one iff unit | INDEPENDENT-PASS |
| Slope-one RNS sector | no polynomial Keller solution, arbitrary root multiplicity | INDEPENDENT-PASS; prior art not cleared - GGV arXiv:1605.09430 unread |
| All-rank canonical D-adic formula | exact reduced digits; highest canonical coefficient identified | AUTHOR-PROOF |
| Faber scalarity | every Faber coefficient of a polynomial Keller mate is scalar | AUTHOR-PROOF, and in TENSION with the carry-safe channel - see below |
| Degree one => inverse | consumer gives all four identities | CONDITIONAL-REVIEWED |

The terminal positive dependency remains

    RNS_RECTANGULAR_RESIDUAL -> ORIGINAL_DEGREE_ONE -> INVERSE_THEOREM.

## RNS hard core

After U5/C0 a hypothetical survivor has

    H=x^u y^v,
    u,v>0, u!=v,
    1<r<s, gcd(r,s)=1,
    P=H^r+U,
    Q=beta H^s+V,

with `U,V` in the literal closed exponent rectangles minus the northeast
corners and

    H^(r-1) J(H, rV-beta*s*H^(s-r)U) + J(U,V) = kappa.

Excluding all such polynomial solutions closes the positive route. One full
solution is already a genuine nondivisible-degree counterexample.

Classical constraints force `g=u+v>=16`, composite, with the GGHV small-degree
exclusion; the old finite CAS corpus sits entirely in an excluded region and is
now only an oracle.

Lang's positive-slope formulation is equivalent to JC2. RNS is therefore a
terminal normal form of the hard core, not a small subproblem.

## What R20 changed

### 1. Repeated-face geometry now removes a real universal subclass

The first mixed face is necessarily `C^r`. Under total ramification at a
nonzero root, the actual branch has a finite polynomial target limit
`q_0(p)`, so its image in the nonproper set is the graph

    {(p,q_0(p))}.

Chau's parameterization theorem forbids such a component for `r>=2`. Thus the
entire totally-ramified repeated-face class is excluded. There are **two**
geometric gaps, not one. First, a repeated cluster that **splits into several
smaller-index branches**; an explicit control shows this happens
(`R20_HGEN_GAP`). Second, and not previously named: every step of the argument
picks a **nonzero** root of `C`, so if `C = c X^h` - a pure power, no nonzero
roots - the construction is vacuous. That is not an exotic case; it is where the
monomial leading form and the monomial short edge live
(`R20_ZERO_ROOT_FACE_GAP`).

### 2. The unequal-slope Liouville obstruction is now an explicit relation

For the first `A<B` step at the stated transverse root,

    Res_gamma(x dy)
      = -B [p_1 C''-p_1' C'](alpha)/(2 C'(alpha)^3).

Keller therefore forces

    Delta(alpha)=p_1(alpha)C''(alpha)-p_1'(alpha)C'(alpha)=0.

This is instance-sensitive but not contradictory: `p_1=lambda C'` survives.
The open problem is now genuinely coupled: decide whether the full `P,Q`
recurrence plus nonzero endpoint permits `Delta=0`.

### 3. High approximate-root/Faber channels are no longer a frontier

The corrected all-rank canonical expansion is independently passed. In a
monic D-adic basis the exact digits are obtained by reducing every product
before reading its channel, and the highest canonical coefficient is known at
all ranks. The Faber calculation is stronger: for a polynomial Keller mate all
Faber coefficients are complex scalars, and every canonical D-adic digit of
index `>=r` then vanishes automatically for arbitrary scalar Faber
combinations.

Therefore **high-channel algebra cannot force the high scalars to vanish**,
and the old task "extend the carry-safe channel" is retired.

**Unresolved tension, and the retirement rests on it.** `R20_CARRY_SAFE_CHANNEL`
derives a NONTRIVIAL condition `deg_y J(D,E_{s-1}) < v` at channel `r+s-1`,
which is itself an index `>= r`. Either the automatic vanishing makes that
condition vacuous - in which case the carry-safe result line is superseded and
must be marked - or the two statements concern different objects and the
difference must be written down. Nothing on `main` resolves this. The live algebraic
obstruction is now:

    low canonical digits C_0,...,C_(r-1)
      + literal RNS pullback/support restrictions
      + legal normalization/descent.

In the resonant case `s-1=rk`, the legal target shear
`Q -> Q+cP^k` shifts the boundary scalar exactly and preserves RNS. Outside
that case, a formal/Tschirnhausen change of the approximate root is not a legal
RNS descent until support and the polynomial move are proved explicitly.

### 4. Two proposed bridges are dead

Kaliman's irreducible-fibre reduction is useful for JC2 in general and gives a
conditional denominator-removal theorem, but it is **not compatible with the
fixed RNS normalization**. The residue-pairing-rank proposal is identically
zero by a general primitive identity. Neither is a current RNS route.

## Ranked next work

The ranking rewards strict shrinkage of the survivor class and global
polynomial information over new necessary identities.

1. **Close both repeated-face gaps — `R20_HGEN_GAP` and
   `R20_ZERO_ROOT_FACE_GAP`.** Remove total ramification: for every sub-branch
   of a split cluster, compute the finite target limit and show one still sweeps
   a forbidden graph component of `A_f`. Then the harder half - a face `C=cX^h`
   with no nonzero root at all, where the construction is vacuous rather than
   difficult. Item 1 does not close the repeated face without both.

2. **Coupled `A<B` Liouville relation — `R20_RESIDUE_AB_RELATION`.**
   Feed `Delta=0`, especially the survivor `p_1=lambda C'`, into the complete
   coupled `P,Q` all-row recurrence and its inhomogeneous endpoint. Either prove
   incompatibility with `kappa!=0` or classify the surviving coupled family.
   Do not use P-only criticality or another finite prefix.

3. **Low Faber/native-support closure — new primary algebraic gap.**
   Start from the independently passed scalar Faber classification. Compute the
   first low digit among `C_0,...,C_(r-1)` on which the literal RNS rectangle
   imposes a nontrivial restriction. In resonant strata quotient the free scalar
   by the legal target shear. In nonresonant strata prove a support-compatible
   legal normalization or show why none exists. Success must produce either a
   support contradiction or a strictly decreasing polynomial invariant; more
   high-channel identities do not count.

4. **Branches and Q-poles at the two points at infinity — `R19_FIBRE_AT_INFINITY`.**
   Compute normalized branch counts and actual `Q` pole behavior. Chau counts
   branches, not set-theoretic points; several branches may lie over one axis
   point.

5. **Bounded reverse `A_f` reconstruction — counterexample lane.**
   Use the smallest currently admissible degree shape and simplest allowed
   resultant leading form. Solve only the first nontrivial compatibility layer
   with full RNS support. One exact reconstruction may be terminal; finitely
   many failures are only scoped exclusions. No giant elimination without a
   new symbolic pattern.

6. **Composite approximate root inside RNS — secondary discriminator.**
   Work directly in RNS, never through Kaliman. Ask whether
   `D=phi(h)` with mixed monomial leading form can satisfy the low canonical
   equations and literal support. This is downstream of item 3, not a primary
   route.

7. **Literature follow-through.**
   Read GGV arXiv:1605.09430 in full for lower-side/corner restrictions and
   Makar-Limanov arXiv:2106.06869 for the geometric-degree/Euler interface;
   recheck Lang's positive-slope equivalence in the primary proof. Verified
   published failures go to the route ledger as maintenance.

## Standing decisions

- Conductor is an interface, not an engine unless a new global input proves its
  unit property.
- Last-row work is a sector-theorem factory, not the primary closer.
- Poisson/Danielewski remains one bounded counterexample lane.
- Generic H9/H10 is parked; reopen only with a new producer surviving its
  controls.
- No new edge/row-only identities, fixed-support CAS escalation, or
  support-independent finite dual search.
- No Kaliman-to-RNS transfer, residue-rank route, or raw high-Faber-channel
  vanishing route.
- Of the parked unorthodox ideas, only bounded reverse `A_f` reconstruction is
  promoted to mathematical work; published-failure cataloguing is maintenance.
  Exact verdicts/reopen conditions are in `docs/unorthodox-ideas.md`.

## Review and evidence state

R16-C0 checkpoint 17 independently reconstructs the corrected all-rank
canonical D-adic formula, Faber scalarity, the resonant target gauge, the narrow
`A<B` relation, and the rational-primitive/fibre-torsion interface. The
split-cluster dicritical theorem remains AUTHOR-PROOF because its universal
extension beyond total ramification is exactly the open gap. Late U1/U2 still
lack hostile review. All reviews are model reviews, not human refereeing.

Evidence labels remain distinct: `INDEPENDENT-PASS`, `AUTHOR-PROOF`,
`QUOTED-CHECKED`, `EXACT-COMPUTATION`, `CONDITIONAL`, `NEGATIVE-CONTROL`,
`REFUTED`, `OPEN`. Finite computation proves only its finite system.

## Branch and gate state

`main` now contains the R20 approximate-root/Faber packet, R16-C0 checkpoint
17, and the repeated-face reconstruction packet; the repeated-face branch's
stale PLAN was deliberately not merged. Live worker refs should be treated as
execution/provenance lanes, not dashboards.

The merged worker packets report their scoped checkers passing, but this
controller update has **not** rerun the full repository gate or Lean build.
The terminal verdict remains **OPEN**.
