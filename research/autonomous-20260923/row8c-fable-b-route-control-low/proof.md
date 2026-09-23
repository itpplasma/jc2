# Cross-component punctures in the proposed curve cover

Status: AUTHOR-PROOF; independent review pending. Owner: Codex worker
`row8c_fable_b_route_control_low`. Consumer: the controller's audit of
`research/coord-20260922/fable-row8c/advice.md`, §1.2(B).

The proposed implication is that étaleness of the original open source makes
`Gamma_1 = F^{-1}(C_1) ∩ X` a constant-sheeted cover of `C_1^sm`, with its
compactified curve cover branched only above `Sing(C_1)` and infinity.
Strictly, the displayed domain must first be restricted over `C_1^sm`.
The first bad bridge is **étale ⇒ constant fibre count over `C_1^sm`**:
properness of this restriction has not been supplied. A missing prime over a
different component can meet its closure above a smooth point of `C_1`.
The following control refutes that local inference and identifies the omitted
monodromy factor. It does not refute the assertion restricted to actual Keller
planes, for which a further global exclusion of the configuration could exist.

## 1. Local obstruction and exact witness

Let the target have coordinates `(a,b)`, with `C_1={b=0}` and `C_2={a=0}`.
For any integer `e>=2`, take the finite map of smooth surfaces

    pi: Y=A²_(u,v) -> A²_(a,b),   (a,b)=(u^e,v),
    M={u=0},   X=Y\M,   F=pi|X.

The ring `C[u,v]` is free over `C[a,b]` with basis `1,u,...,u^(e-1)`:
reduce powers using `u^e=a`, and compare exponents modulo `e` for independence.
Thus `pi` is finite of degree `e`. Its determinant is `e u^(e-1)`, a unit
on `X`; in particular `F` is étale. Both target curves are smooth and meet
transversely at `p=(0,0)`.

The retained inverse curve is `{v=0,u!=0} ≅ C*`. Its map to `C_1 ≅ C` is
`u -> u^e`. Every nonzero `a` has `e` distinct preimages, while `a=0` has
none in `X`. There is no constant-sheeted cover of `C_1`. The smooth
projective completion is `P¹_u -> P¹_a`, `a=u^e`, ramified at `0` and
infinity with index `e`. The extra finite branch value `0` is not a
singularity of `C_1`; it lies on `C_1∩C_2`.

This calculation is germ-local: restricting to small bidiscs gives exactly
the smooth transverse missing-prime germ in the task. Adding any number `n`
of disjoint local identity sheets gives fibre counts `n+e` off `p` and `n`
at `p`. Thus retained points over `p` do not remove the problem.

There are two independent elementary checks. Algebraically the localized
fibre is `C[u,w]/(u^e-a,uw-1)`: at `a=0` the equations generate `1`, and at
`a=1` they give the reduced ring `C[u]/(u^e-1)` of dimension `e`.
Topologically, lifting `a(t)=epsilon exp(2 pi i t)` gives
`u_k(t)=epsilon^(1/e) exp(2 pi i(k+t)/e)`, so its monodromy is one `e`-cycle.
At infinity, writing `s=1/u,z=1/a` gives `z=s^e`, independently checking
both the ramification and the cycle length. The accompanying exact algebra
check specializes to `e=3`, with `e=1` as a mutation: disappearance still
occurs for `e=1`, although the completed map then has no ramification.
Thus even absence of finite branching would not by itself restore the cover.

The witness is a polynomial finite map, **not a Keller counterexample**.
Its open source is `C*×C`, not the original `A²`, and its polynomial
Jacobian on `Y` is nonconstant. Moreover `C_1` is a test curve, not a second
component of its complete nonproper set (which is `C_2`). Its role is the
local geometry of `C_1` at a crossing with the image of a missing prime over
`C_2`. It neither realizes the whole row-8c source nor satisfies all global
Keller conditions. No actual R6 or R7 cell is excluded or realized here.

## 2. Repaired covering statement

A general repair makes every exceptional value explicit. Let `pi:Y->A²`
be finite, `X⊂Y` open, and `pi|X` étale; let `C_1` be irreducible. Normalize
and smoothly complete the components of the closure of
`(pi|X)^{-1}(C_1^sm)` which dominate `C_1`. Their maps extend to a finite
map `f: Gbar -> Cbar`, where `Cbar` is the smooth projective normalization
of `C_1`. Let `S` include:

* points above `Sing(C_1)` and all target infinity points;
* all branch values of `f`;
* images of all points of `Gbar` absent from the retained inverse curve.

All these sets are finite: the dominant curve maps are finite, and a dense
open subset of a projective curve has finite complement. Over
`U=Cbar\S`, `f` is finite and unramified and every point is retained.
It is therefore a constant-degree topological covering. Directly, local
inverse discs exist at every point of a fibre; properness excludes additional
sheets entering a sufficiently small disc. This is the step missing from (B).

In the usual finite-normalizer setting with the cyclic local form over the
smooth locus of the **complete** nonproper divisor `D=union C_i`, one may
use the simpler safe puncture set

    S = nu_1^{-1}(Sing(D)) union {target infinity points}.

Here the cyclic-form premise means that over each disc in a smooth stratum
of `D` the inverse consists of germs `(u,v)->(u^m,v)`, with each divisor
`u=0` consistently marked retained or missing. Retained germs have `m=1`
by étaleness; missing germs contribute nothing on that stratum. Their
number is locally constant, proving the cover assertion there. This is
also the local dictionary used by the existing pi_1-covering packet and its
review. In particular `Sing(D)∩C_1` includes every cross-component
intersection, including those lying in `C_1^sm`. The abstract repair above
remains valid without this cyclic-form premise.

## 3. Monodromy factors and the surviving suffix

Suppose `Cbar=P¹` with a single infinity point. Choose one common basepoint,
a sheet labelling and nonintersecting access paths to the finite punctures
of `S`. Let `delta_p` be the resulting counterclockwise small loops and
`delta_large` the counterclockwise large circle, with their order chosen
so that `delta_large=delta_p1 ... delta_pm` in the punctured affine line.
For the repaired covering representation `sigma` this gives exactly

    sigma(delta_large) = sigma(delta_p1) ... sigma(delta_pm).

A positively oriented local loop about the infinity point is the inverse
of `delta_large`. This convention removes the usual infinity-sign ambiguity.
The finite factors include cusp/self-singularity factors **and** factors
at `C_1∩(union_{i!=1} C_i)`, as well as any additional exceptional values
in the general repair. At the transverse control of §1, the crossing loop
is a meridian of `C_2` in the local ambient complement after a small normal
push-off from `C_1`, and its action on the `e` retained nearby sheets is the
nontrivial `e`-cycle just computed. It cannot be omitted. Identifying
`sigma(delta_large)` with an ambient longitude restricted to retained sheets
still requires a compatible push-off, transport and peripheral marking;
this packet does not supply the separate row-8c identification `t=o`.

On a higher-genus completed base, the corresponding relation includes
handle commutators and all punctures. The rational-base product is therefore
a valid conditional suffix once the correct puncture set and common marking
are supplied. It does not force the product to be trivial.

For any finite map of smooth completed curves, fixed sheets of the local
monodromy at `p` correspond to **all** preimages with ramification index one.
Every retained preimage over a smooth point of `C_1` is such a point by
étaleness. The converse needs a marking hypothesis: a removed preimage can
also have index one, as the `e=1` mutation shows. Hence a formula asserting
“exactly the number of retained points” needs exclusion of unramified missing
points, as well as any separate treatment needed at singular target points.
The existing meridian dictionary already distinguishes retained fixed sheets
from unramified missing fixed sheets.

Consequently the claim that every nontrivial infinity cycle must come from
a missing point over a cusp does not follow: this control has a nontrivial
infinity cycle and no cusp. Even after punctures are corrected, a product
of several finite monodromies does not identify each cycle of the product
with one particular finite puncture without additional structure.

## 4. Scope and next obligation

The original carrier in (B) is the marked original plane inside its finite
normalizer. The control adds information beyond the existing complement-cover
statement: a crossing can remove sheets of the inverse **component curve**
at a point smooth on that component, producing a compulsory meridian factor.
The first meaningful checkpoint is the exact `e=3` crossing, now proved.
The falsified implication is the local/étale justification for omitting
cross-component punctures, not any theorem asserting their global
impossibility for Keller planes. No independent review is claimed.

The next producer must either exclude these missing crossing branches using
the actual original-plane hypotheses, or retain their factors and prove the
required marked product identity. The closest positive control is
`research/coord-20260922/bb2-r8c-B-cusp-monodromy/proof.md`, §2:
its polynomial test curve pulls back the ambient cover over the complement
of the **complete** divisor and retains every point of `nu^{-1}(D)`.
Its genus-zero product under hypothesis (H) is compatible with this packet;
our obstruction does not attack that statement or its orbit identity (O).
Its separate existence/marking hypotheses are not assessed here. The
plumbing proposal (A) and the identity `t=o` are also outside this packet. No unrestricted two-dimensional inversion argument is proposed, so
this control supplies no inference against the repository's three-dimensional
normalization example. Authoritative PLAN, graph, registry and ledger remain
untouched.
