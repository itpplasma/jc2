# C0: exact nodal trace image and the codimension-two defect

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. No CAS, gate, Lean, or independent-review execution is claimed.

Initial live main: `f18ef30dd71a1b213d1c99669025e546682a2992`.
Dependency refresh: `1cf68a48dfe6f7d2c3a504630993811192ee238e`.
Pre-write main, resolved twice: `72c138c322007c263042350196efa5e2219c4039`.
The latter comparison added other frontier-lane packets, not changes to the node, boundary, or retained-prime inputs used below. This file is confined to the authorized C0 scope.

## 1. Quantified theorem and immutable objects

Let F=(P,Q):U=Spec(S)->Y=Spec(R) be a polynomial Keller map over C, where

    S=C[x,y], R=C[P,Q]=C[U_target,V_target],
    K=Frac(R), L=Frac(S), mu=[L:K].

Let A be the integral closure of R in L and X=Spec(A). Use the ACTUAL factorization U open in X -> Y, the complete reduced missing boundary E=X minus U, and its exact reduced image D. Write d for a reduced equation of D. Do not substitute the ramification locus for E; an unramified missing prime is allowed.

Define the R-submodule

    T = Tr_(L/K)(S) subset R[1/d].                         (1.1)

It is an additive image, NOT an asserted subring. It contains R, since Tr(r/mu)=r. It is stable under the target derivations: the inverse Jacobian gives polynomial lifts D_U,D_V on S, and separable field trace commutes with these derivations.

**Theorem N1 (one actual ordinary node).** Let p be an ordinary node of the COMPLETE curve D, with exactly two smooth transverse analytic branches. Set Rhat=completed O_(Y,p)=C[[u,v]], where d is a unit times uv. Then

    T tensor_R Rhat = Rhat[1/u] + Rhat[1/v]
                    subset Rhat[1/(uv)].                 (N1)

Consequently

    Rhat[1/(uv)]/(T tensor_R Rhat)
       = H^2_(u,v)(Rhat),                                (N2)

and the class of 1/(uv) is nonzero. More generally, the classes u^(-a)v^(-b), a,b>=1, form a C-basis of this quotient (each element is a FINITE linear combination).

**Theorem N2 (global all-nodal section theorem).** Suppose every finite singular point of D is an ordinary node. For k>=1 put

    I_k = {a in R : a/d^k belongs to T}.

This is an ideal of R. At a node p its completed ideal is

    (I_k)hat_p = (u^k,v^k) in C[[u,v]],                  (N3)

and away from the nodes its local ideal is the unit ideal. In particular, if n is the number of finite nodes,

    dim_C(R/I_k)=n*k^2,
    T = union_(k>=0) d^(-k) I_k.                         (N4)

Every numerator satisfying these simultaneous node conditions IS the trace of a polynomial in the ORIGINAL S. This last assertion is global existence, not an assembly of unrelated local covers. No bound for the degree of a preimage polynomial is asserted.

For general D, (N1)--(N3) still apply at its ordinary nodes. No claim about other singularities follows from the elementary proof in this file.

## 2. Exact source adapters

The following are consumed only at their recorded scopes.

* `docs/normalization-boundary-budget.md`, Theorem BUDGET and Sections 2--3: one finite normalizer; U is its original open plane; E is pure of dimension one; its components are pairwise disjoint, with finite bijective A1 normalizations. Neither X nor E is assumed smooth globally.
* `research/r30-general-polar-rules/frontier-survivor-gluing-20260919/02-node-normal-form-and-cusp-obstruction-boundary.md`, with independent review `research/r30-general-polar-rules/133-node-cusp-review/133-node-cusp-review.md`: at an ordinary node, every actual local normal factor is u=s^e,v=t or u=s,v=t^e. The retained-sheet theorem is the source input to this classification.
* At e=1 the classification does NOT identify the missing labels. The complete actual boundary is used: there may be no missing axis or exactly one, but not both. At e>1 the ramified axis is missing and the other axis is retained.

The proof below does not consume the retained ideal's smooth principalization. In particular, it does not infer a global ideal from the cyclic chart alone. It consumes the actual open immersion and its actual missing set, then performs flat base change on that open immersion.

## 3. Proof of the local trace formula

### 3.1 The completion is taken on the same finite map

Because A is finite over R, base change to Rhat splits A tensor_R Rhat into the product of its complete local factors indexed by ALL points q in pi^(-1)(p). The reviewed node theorem identifies each factor, as an Rhat-algebra, with a cyclic normal chart

    C[[s,t]], u=s^e, v=t,

or its transpose. This also proves smoothness over this node; it is not a global smoothness assumption.

Base change the ORIGINAL open immersion Spec(S)->Spec(A). The resulting open scheme is affine with coordinate ring S tensor_R Rhat. On a factor containing a missing u-axis it is exactly

    C[[s,t]][1/s], u=s^e, v=t;                           (3.1)

on a factor containing a missing v-axis it is the transposed localization. A wholly retained factor remains its unlocalized ring. Purity of E and the complete retained/missing labels are essential here. An isolated omitted point or an unrecorded second missing divisor would invalidate this description.

### 3.2 Trace on every factor

In (3.1), the trace image is exactly Rhat[1/u]. Inclusion follows because (3.1) is finite free over Rhat[1/u]. Conversely, for every h in Rhat[1/u], the element h/e belongs to (3.1) and its trace is h. This includes e=1 when that unramified axis is ACTUALLY missing.

The transposed factors have trace image Rhat[1/v]. A retained unramified factor has trace image Rhat. Trace on the product is the sum of these maps. Both sorts of missing factor occur: each of the two branches belongs to the exact image D, and the finite map from the missing boundary is proper and surjective onto that image branch near p. Its limiting point belongs to E. The node classification then assigns it to the appropriate factor.

It follows that the completed trace image is Rhat[1/u]+Rhat[1/v]. Flatness of Rhat over R identifies this image with T tensor_R Rhat. More explicitly, tensor the exact sequence

    ker(Tr:S->R[1/d]) -> S -> T -> 0

with Rhat; the base-changed trace is precisely the product trace just computed. No assertion that the original S is finite over R is used.

This proves (N1).

### 3.3 The missing mixed principal parts

The two-variable Cech description gives

    H^2_(u,v)(Rhat)
      = Rhat[1/(uv)] / (Rhat[1/u]+Rhat[1/v]).

A representative has exponents bounded below in each variable. Terms with a nonnegative u-exponent belong to Rhat[1/v]; terms with a nonnegative v-exponent belong to Rhat[1/u]. The remaining terms have negative exponents in BOTH variables and form a finite rectangle. No nonzero combination of these mixed terms lies in the sum of the two one-axis localizations. This proves (N2), including the nonvanishing assertion.

At pole order k, the image of a/(u^k v^k) vanishes in this quotient exactly when

    a in (u^k,v^k).

Multiplication of the denominator by a unit does not change this ideal. This proves the local part of (N3).

## 4. Proof of the global section assertion

First consider a smooth finite point p of D. The same finite-cover argument has punctured local target Delta* times Delta and fundamental group Z. Every connected finite normal factor is u=s^e,v=t. Every missing factor is localized in s, so its trace image is Rhat[1/u]. There is at least one such factor because D is the exact missing image. Therefore the local completed trace image is the entire target localization. Away from D the map is finite etale and normalized trace is onto the target ring.

Now form the R-linear map

    R -> R[1/d]/T, a |-> class(a/d^k).

Its kernel is I_k. Flat completion preserves this kernel. The preceding local calculations show that its completed kernel is (u^k,v^k) at every node and the unit ideal elsewhere. Thus R/I_k is supported at the finite node set and has length k^2 at each node. The total length is n*k^2.

There is no globalization obstruction hidden here. For a FIXED a/d^k, membership in the single R-module T is local on Spec(R): its class in the quotient R[1/d]/T is zero if and only if it is zero in every local ring. Faithfully flat completion detects that vanishing. Hence the simultaneous node conditions are sufficient for a/d^k to belong to T, which BY DEFINITION supplies some b in the one original polynomial ring S with Tr(b)=a/d^k.

Finally every trace is in R[1/d], and every element of that localization has some denominator d^k. The union in (N4) follows. This proof neither changes the source nor assumes a principal global retained ideal.

## 5. What this does to the proposed trace-period mechanism

The tempting inference

    missing sheets on both node branches
       => a source section whose scalar trace is 1/(uv)

is false. The exact conclusion is the opposite: the mixed class is the trace COKERNEL, not a trace image.

This is stronger than observing that a particular residue vanishes. It specifies every pole order and, in the all-nodal case, the exact simultaneous global numerator conditions and their colength. Generic height-one trace surjectivity does not remove this codimension-two defect. Nor may one multiply two traces and infer that the product is a trace: the module in (N1) is not a ring, since it contains 1/u and 1/v but not 1/(uv).

The first failed mechanism was to manufacture a target node period by freely combining the two local trace pole spaces. Its precise defect is failure of multiplicative closure / a nonzero local-cohomology cokernel. Continuing that same scalar argument cannot close C0.

The materially different continuation is to retain the polynomial source algebra itself (for example its tensor-square diagonal separator), or to analyze the full boundary trace module at higher singularities. Such a continuation must not treat the additive trace image as an algebra.

## 6. Controls and remaining boundary

1. For a polynomial automorphism D is empty and T=R; I_k=R. No puncture or node defect is manufactured.
2. The two opposite cyclic factors give (N1) for every positive pair of indices, including actual e=1 missing labels. This is an exact local algebra control, NOT a global Keller example.
3. A cover whose same local factor deletes BOTH axes has trace image Rhat[1/(uv)] instead. It fails the actual retained-sheet/boundary hypothesis. This mutation explains why anonymous covers cannot replace the source adapter.
4. The localized cusp and localized two-section examples are not refuted by this theorem: they are not polynomial-plane sources, and a cusp is not an ordinary node. The latter's two-section/volume identities do not repair the mixed-pole inference.
5. The Kulikov SC-3 classes come from the topology of its complete source boundary and punctures of the normalized target pole curve. This theorem does not identify that source with A2, nor remove its nonzero periods.
6. No based group presentation has been changed. The abstract S_(2e) control remains a control. The theorem neither kills the selected meridian nor claims the cyclic-kernel image is abelian.
7. Infinity is not set to zero. This theorem concerns regular sections on the fixed AFFINE source and finite target localizations. All-nodal finite membership conditions do not assert an extension across target infinity, or impose a relation in its fundamental group.

## 7. Finite Luna obligations and exact promotion boundary

N-L1: independently reconstruct the affine-open base change S tensor_R Rhat on every cyclic factor, especially e=1 labels and the exclusion of a second missing axis.
N-L2: prove trace image Rhat[1/u] in (3.1) for symbolic e, and reject the both-axes-deleted mutation.
N-L3: check the Cech mixed-term basis and length Rhat/(u^k,v^k)=k^2 for arbitrary k, without replacing the proof by a degree cap.
N-L4: check the kernel/flatness argument and the global membership assertion for a possibly non-finitely-generated T. I_k itself is an ideal in the Noetherian ring R.
N-L5: verify that the complete all-nodal hypothesis is necessary for the global characterization; no conclusion about cusps or infinity may be inferred from N2.
N-L6: compare with existing all-polynomial residue tests and literature before any novelty claim. The Cech module and flat base change are classical; novelty of this source-global packaging is unresolved.

Proposed graph effect, PENDING review: a scoped child of C0 gives the exact all-nodal source-section/trace adapter and rules out the proposed mixed-pole scalar producer. `R30_SOURCE_COHOMOLOGY_SC4_SOURCE_LABELLED_TRANSFER` (or its exact current identifier) is not closed: arbitrary closed-cycle/pullback-class transport is broader than scalar trace. `R25_SAME_MAP_INFINITY_BRAID_RELATION` and C0 remain OPEN.

No shared dashboard was edited. No JC2 proof or Keller counterexample is claimed.
