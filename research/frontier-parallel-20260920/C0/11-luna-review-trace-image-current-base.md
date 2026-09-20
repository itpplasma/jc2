# Luna review: universal trace image, finite defects, and source-kernel classes

20 September 2026. **VERDICT: PASS WITH SCOPE.** This is a fresh review at
the current main base, independent of the author-proof packet and of the
earlier review at a different base. It does not promote `C0`, `E`, or JC2.

## Frozen inputs

The worktree was clean at the freeze. The exact base was:

    05274c1a0d025e72f4be21c1df5066841853cd7f
    review: certify all-fibre interpolation scope

The reviewed packet and its integration contract have these SHA-256 digests:

    research/frontier-parallel-20260920/C0/02-universal-trace-sections-and-kernel-classes.md
      143ad9b68d0b13aadb41c14d35822cd2fd8246b5f20aae807912b8e5685a022b
    research/frontier-parallel-20260920/C0/04-integration-and-review-contract.md
      a0008d3b91848ad9b4fa48ea2ba22850f7835d4f8db97be14b432694606c8ab7

The directly used source records at the same freeze were:

    docs/proof.md
      fcf5feab4357cb00b28821aafbe53afd58478c5a0772f464b361b65b2bcc9534
    docs/normalization-boundary-budget.md
      c6d4358394230a4d23f9919827508f2a47bb49ba2f956743865994fd8a965b74
    docs/proof-graph.yaml
      03f02d0deb8738e601b9a2b418c1466b76b508b1d052ac5eb348d104335caaba
    docs/route-ledger.md
      2b8e5f09e0ac0a82be878e2f0d0beb823703e73c24bd7106ab4d7cf000ceebd6

No PLAN, proof-graph, or route-ledger file was edited by this review.

## Reviewed claim and hypotheses

I reviewed only the source-global additive trace statement and its immediate
kernel consequence:

    T = Tr_(L/K)(S) = R + D_R*(d_U/d) + D_R*(d_V/d),
    R[1/d]/T = direct_sum_p delta_p^(r_p-1),
    K0/(D_U K0 + D_V K0) = C^r.

Here `S=C[x,y]`, `R=C[P,Q]`, `L/K` is the finite separable field extension,
`A` is the full integral closure of `R` in `L`, `U=Spec(S)` is the ORIGINAL
open immersion into `X=Spec(A)`, `E=X\U`, and `D` is the exact reduced image
of `E`, with reduced equation `d`. The scope requires characteristic zero and
the named Brylinski--Kashiwara/Torrelli minimal-intersection-homology input,
including its analytic-to-algebraic adapter. `T` is an additive
`D_R`-submodule, not a ring.

## Replay controls

The frozen repository context was replayed with:

    python3 scripts/proof_context.py --frontier --deps 1

It reported `repository_status: OPEN`, `unknown_dependencies: []`,
`dependency_certificate: false`, and the selected frontier remained
`AUDIT_20260920_E_NONZERO_RESIDUE_PRODUCER`. This is a context/index check,
not a mathematical certificate. The packet has no dedicated checker.

Two small exact controls were run independently with SymPy:

    resultant(v**3 + u*v - V, u + 3*v**2, v) = 4*u**3 + 27*V**2
    norm_identity_ok = True
    keller_kappa = 1
    top_exactness_ok = True

The first line checks the packet's localized-cusp norm control. The second
uses `F=(x+y^2,y)` and a polynomial antiderivative to check the displayed
whole-plane frame identity. These controls do not certify the universal
trace theorem. `git diff --check` passed at the frozen base.

## Audit

### 1. Source and module adapter

The earlier normalization proof supplies the needed source passport: `A` is
finite over `R`, `A` is contained in `S`, and the map from the original plane
to `X` is an open immersion. It also proves that the actual boundary is pure
of codimension one in the plane case. Thus the packet may use the actual
missing set and its exact image; it does not replace that image by a branch
divisor, a ramification divisor, a compactification, or a one-to-one list of
boundary components.

The field trace commutes with the lifted target derivations

    D_U=(Q_y*partial_x-Q_x*partial_y)/kappa,
    D_V=(-P_y*partial_x+P_x*partial_y)/kappa.

Consequently `T` is a `D_R`-submodule, `R` is contained in `T` via
`Tr(r/mu)=r`, and `T` has poles only on `D`. Whole-plane polynomial de Rham
exactness gives `T=partial_U*T+partial_V*T`. This last identity is used only
for the original `S=C[x,y]`, not for a localized cusp, a deleted divisor, or
an anonymous cover.

### 2. Generic saturation, including residue degree and self-identification

At a height-one component `D_i`, completion of the same finite normalization
over the target DVR splits into every local factor. A factor has total field
degree `e_j*f_j`, with both ramification and residue degree retained. On a
missing factor the original open immersion inverts an element of positive
valuation, so the factor becomes its fraction field; a retained factor stays
the integral DVR at the generic point. Product idempotents isolate the missing
factor after completion. For every `h` in the completed target fraction field,

    Tr_(L_j/Khat)(h/(e_j*f_j)) = h.

This is the key local calculation. It remains valid for an unramified missing
factor (`e_j=1`) and for nontrivial residue degree (`f_j>1`); it does not
silently identify ramification with deletion or take a maximum over branches.
Faithfully flat completion therefore gives full generic localization of
`T/R` along every actual `D_i`, even when several boundary components map to
one target component (self-identification).

The only imported step here is the analytic Torrelli statement: the minimal
intersection-homology module is the smallest `D`-submodule agreeing with the
generic local-cohomology module, and its hypersurface fundamental-class
generators are `d_U/d` and `d_V/d`. The packet states the required
analytic-to-algebraic descent via analytification and faithful flatness. I
find no direction reversal or missing branch hypothesis, but this adapter is
an external conditional input rather than a proof supplied in this packet.

Let `T_min` be the inverse image of that minimal module. The preceding
generic calculation and the Torrelli input give `T_min subset T`. Their
quotient is supported only at the finite singular points of the complete
reduced `D`: at a smooth point the minimal module is already the full local
cohomology module. It is a holonomic finite-support subquotient of the
localization module.

The packet's punctual lemma is sufficient here. A nonzero finite-support
`D_R`-module has a nonzero quotient by the two coordinate derivatives: after
translation, the locally nilpotent coordinate operators give the standard
`C[partial_U,partial_V]`-module generated by their joint kernel. Every
quotient of `T` has zero such quotient because
`T=partial_U*T+partial_V*T`. Hence `T/T_min=0`. This proves the stated
source-global trace identity under the named analytic/algebraic adapter,
without any smoothness assumption on `X` or on a finite endpoint.

### 3. All finite singular strata

For the normalization `nu:Dtilde -> D`, the constant-sheaf sequence has stalk
cokernel `C^(r_p-1)` at a point with `r_p` analytic branches. The
covariant de Rham/Verdier-dual convention in the packet reverses this to the
local-cohomology quotient by `direct_sum_p delta_p^(r_p-1)`. Thus a cusp with
one branch contributes no point summand while remaining singular; tangencies
and higher multibranch points are counted by branch values, not by an
intersection multiplicity. This is exactly the self-identification defect
needed by the displayed quotient. The orientation is conditional on the
packet's stated de Rham convention and Torrelli adapter; no contrary
variance is used.

For the kernel statement, `lambda_i=dlog(d_i)` has the independent component
residues. The trace identity supplies actual preimages `a_i,b_i` in the
original polynomial ring. Closedness gives
`c_i=D_U(b_i)-D_V(a_i)` in `K0`; changing preimages changes `c_i` by derivative
images in `K0`. The long exact sequence of

    0 -> K0 -> S -> T -> 0

and the vanishing of positive-degree de Rham cohomology of the whole source
plane identify these classes with `H^1_dR(T)` and give the stated `C^r`
quotient. All punctures at infinity are retained in the preceding
normalization calculation. No rank-zero branch, smooth-normalizer, or
localized-source assumption is used.

## First unsupported bridge

There are two distinct boundaries, and they should not be conflated:

1. The first external applicability condition for the reviewed universal
   identity is the analytic-to-algebraic Torrelli adapter just identified.
   Accepting that named standard adapter, the generic saturation, punctual
   argument, all-branch quotient, and `K0` calculation pass at scope.
2. The first unsupported implication after the reviewed theorems, and the
   first one relevant to closing C0/E, is

       nonzero [c_i] in K0/(D_U K0+D_V K0)
         -> a trace-zero polynomial primitive / closed polynomial lift.

   Ordinary exactness of the full polynomial-plane de Rham complex does not
   imply exactness after restricting to `K0`. Nor may separate trace sections
   be multiplied: `T` was never shown to be a ring. This is the precise
   remaining bridge, not a defect in the residue-degree or branch-count
   calculation.

## Conditional suffix and non-claims

Under the explicit source, characteristic-zero, Torrelli, and
analytic-to-algebraic hypotheses, theorems U, Q, and K are accepted with the
scope above. The all-order numerator and later C0 consumers remain
conditional on this reviewed input and on their own source adapters.

This review does not claim a universal closed-lift theorem, multiplicative
closure of `T`, a field-degree-one conclusion, an off-diagonal-to-original-
plane descent, E closure, C0 closure, or JC2. It also does not claim that
point branch defects are graph cycles, that a localized control is a plane
source, or that the current graph status is proof closure.

No packet repair is needed for the reviewed statements. Reopening the
conditional boundary requires either an explicit algebraic proof of the
analytic adapter or an exact source-global closed-lift/multiplicative
argument. No shared dashboard, PLAN, proof graph, or route ledger was
changed.
