# E/C0 continuation 01: all-order polynomial-trace separation

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
The user redirected this session to completing lane E. Files remain inside the
session's original C0 write scope; the concurrently active E directories are
not overwritten. No CAS, gate, Lean, or independent-review execution is
claimed here.

Initial continuation head: `960c4d094956e18c360c61300573358e44c906f0`.
Subsequent dependency reads: `1e2a15c0f8b51256f338edbd00ea5847c38d41d3`,
`59d34294525e6227eb14ff95422c38a0f28646d1`.
Pre-write main: `7c9784348d2e6022389932e4713b7ac8166f42dd`.
The last comparison added A0/D0 work and revised model-routing instructions;
it did not change the C0 trace theorem or E-GENERIC 01--03. The current
AGENTS was reread. E-SPECIAL 06's finite-symmetry consumer was read and is
not used as a symmetry-existence premise.

## 1. Claim, source, and dependency status

Fix ONE actual polynomial Keller map

    F=(P,Q): U=Spec S=A^2_C -> Y=Spec R=A^2_C,
    S=C[x,y], R=C[P,Q], J(P,Q)=kappa in C*,
    L=Frac S, K=Frac R, mu=[L:K].

Let A be the integral closure of R in L, X=Spec A, and retain the original
open immersion U->X. Let D be the exact reduced image of X minus U and
let d be its reduced equation. Set d=1 if D is empty. Define the ADDITIVE
trace image

    T=Tr_(L/K)(S) subset R[1/d].

The application to this source consumes the AUTHOR-PROOF theorem in
`../02-universal-trace-sections-and-kernel-classes.md`, frozen at commit
`a9a62c0438e5736c318b19b1ee633c160c79ae9a`, blob
`444113d39f2a532242f9415acef31b7a68aa64b0`:

    T/R = L(D,Y), the minimal intersection-homology D-module.

It is not being promoted by reuse here. The algebra below is also a theorem
for any R-submodule T with the specified local branch-localization property.
This makes the dependency detachable if that source theorem needs repair.

For each integer k>=1 define the TARGET numerator ideal

    a_k = {a in R : a/d^k belongs to T}.                    (1)

This is not the retained ideal J_k=A intersect d^k S in the NORMALIZER.
Conflating those two ideals is forbidden. Since T is an R-module, a_k is an
ideal of R; since R is Noetherian it is finitely generated.

For a finite point p of D write, in its analytic regular local ring O_p,

    d = unit * f_1 ... f_r,

with ALL distinct irreducible analytic branch equations. Define

    iota_p(D)=sum_(i<j) length O_p/(f_i,f_j),
    iota(D)=sum_(p finite) iota_p(D).

The sum includes intersections of branches of the same global irreducible
component, tangencies, and intersections involving singular branches. It
does not count an intrinsic singularity of an isolated unibranch component
as a branch-separation defect.

**Theorem TS.** For every k>=1,

    (a_k)_p O_p = ( product_(j!=i) f_j^k : 1<=i<=r ),    (2)

with the unit ideal when r=1 or p is outside D, and

    length_R(R/a_k) = k^2 iota(D).                       (3)

Equation (2) gives an exact necessary AND sufficient condition for the
existence of a polynomial b in the original S with

    Tr(b)=a/d^k.

Thus the result is an all-order section-existence criterion, not a necessary
valuation inequality and not a bounded power experiment.

## 2. The local differential-module input

The source theorem identifies T/R with the intersection-complex module.
Locally that module is the direct sum of the modules of its individual
analytic irreducible curve branches. For one plane branch f_i=0 its real
link is a circle; it is therefore a rational homology sphere. The classical
intersection-module characterization then identifies its module with
O_p[1/f_i]/O_p. Consequently the exact local preimage is

    T tensor_R O_p = sum_i O_p[1/f_i]                    (4)

inside O_p[1/d]. This is a SUM OF MODULES, not a ring. In particular (4)
does not permit multiplication of two different branch summands.

Primary input checked in this continuation: Tristan Torrelli,
*Intersection homology D-Module and Bernstein polynomials associated with a
complete intersection*, arXiv:0709.1578v2, 25 May 2008, Introduction and
Theorem 1.1. The primary HTML states the minimality characterization, the
real-link criterion, and the derivative generators. Its applicability here
is to reduced analytic curve germs in a smooth complex surface. No
Bernstein-root computation, global quasihomogeneity, or Keller conclusion
is imported from that paper.

https://arxiv.org/html/0709.1578

The formal version follows by flat completion. The algebraic-to-analytic
source adapter remains an inherited review obligation of C0 packet 02.
For the new ideal (1), flat base change is harmless: it is the kernel of

    R -> R[1/d]/T,  a |-> class(a/d^k).

Tensoring that exact sequence with the flat analytic local ring identifies
its kernel with the same fraction-membership condition after base change.
No infinite intersection is interchanged with completion.

## 3. Exact denominator separation

Work in a regular local surface ring O with pairwise nonassociate irreducible
f_1,...,f_r and put f=product f_i. Suppose

    a/f^k = sum_i h_i/f_i^(n_i),    h_i in O, n_i>=0.     (5)

Localize at the height-one prime (f_i). Every summand with index different
from i is regular there. The left side has pole order at most k. Therefore
the i-th summand also has pole order at most k. If n_i>k, then h_i is
divisible by f_i^(n_i-k) in O; regular local factoriality justifies this
statement in the original local ring. If n_i<=k, multiply the numerator by
the missing power of f_i. We can consequently rewrite (5) as

    a/f^k = sum_i H_i/f_i^k,    H_i in O.

Multiplication by f^k proves membership in the ideal on the right of (2).
Conversely each of its displayed generators divided by f^k is 1/f_i^k,
which belongs to (4). This proves (2). A unit multiplying d changes none of
the ideals or lengths.

This proof retains cancellations correctly: terms on distinct branches
cannot cancel a pole at the generic point of one branch. It makes no such
claim about two terms on the SAME branch or about coordinate moments of a
field trace.

## 4. Length formula with all intersections and multiplicities

Set

    I_r=( product_(j!=i) f_j^k : 1<=i<=r ).

For r=1 this is O and the quotient length is zero. For r>=2 put

    g=f_1...f_(r-1),  I_prev=I_(r-1).

Then

    I_r=f_r^k I_prev+(g^k),
    (I_r:f_r^k)=I_prev.                                 (6)

To check the colon equality, write f_r^k h=f_r^k a+b g^k with a in I_prev.
Coprimality of f_r and g implies f_r^k divides b. Hence h-a is a multiple
of g^k, and g^k already lies in I_prev. The reverse inclusion is immediate.
It follows that multiplication by f_r^k gives the exact sequence

    0 -> O/I_prev -> O/I_r -> O/(f_r^k,g^k) -> 0.         (7)

The two coprime elements f_r,g are a regular sequence. Filtering successively
by their powers gives

    length O/(f_r^k,g^k)
       =k^2 length O/(f_r,g)
       =k^2 sum_(i<r) length O/(f_r,f_i).                (8)

The last equality can be checked on the normalization of the branch f_r:
intersection order of a product is the sum of its orders, including the
usual finite normalization multiplicities. Equivalently it follows from
the elementary intersection additivity for coprime plane-curve equations.
Induction using (7)--(8) yields

    length O/I_r = k^2 sum_(i<j) I_p(f_i,f_j).

All these quotients have finite length. The only global support of R/a_k is
the finite multibranch set. Flat analytic base change preserves each residue
field and finite length. Summing the local lengths proves (3).

## 5. Exact controls and distinctions

These are written algebraic controls, not claimed CAS runs.

**Ordinary node:** f_1=u, f_2=v. Then a_k=(u^k,v^k), length k^2. The mixed
fraction 1/(uv) is excluded although 1/u and 1/v are permitted.

**Tangency of arbitrary order m:** f_1=q, f_2=q-t^m, m>=1. Then

    a_k=(q^k,(q-t^m)^k), length=m k^2.

At k=1 it is exactly (q,t^m). Replacing this tangency by one transverse
intersection loses the factor m and gives the wrong base-parameter condition.

**Intrinsic cusp alone:** f=q^2-t^3. There is one analytic branch, so a_k=O
and its separation length is zero. The cusp has nontrivial intrinsic
singularity data; it simply does not create a MULTIBRANCH trace cokernel.

**Cusp meeting a second branch:** f_1=q^2-t^3, f_2=q. Now the intersection
multiplicity is three. At k=1 the ideal is (q,t^3), and at every k its
length is 3k^2. This does not assume either branch is smooth.

**Ordinary triple point:** f_1=u, f_2=v, f_3=u+v. At k=1 the ideal is
(u^2,uv,v^2), of length three. At order k the length is 3k^2. The number
r-1=2 of point-D-module summands is NOT this bounded-pole colength. Confusing
these two quantities would already fail this control.

**Automorphism:** D is empty, d=1, T=R, and a_k=R, so both sides of (3)
vanish. An arbitrarily chosen target curve cannot be substituted for the
exact nonproper divisor of an automorphism.

The localized and Kulikov controls from C0 are not asserted to satisfy the
source theorem used in Section 1. The local algebra (5)--(8) is independent
of source identification, but the equality with Tr(C[x,y]) is not.

## 6. E consumer and first remaining gap

E-GENERIC 03 constructs, after clearing parameter denominators, polynomials
with traces s(t)q^ell/Delta(t,q), for 0<=ell<=d-3. When Delta is the exact
monic equation of D, (2) now says precisely which target numerators can be
traces of original source polynomials. In particular a common scalar
multiplier must lie in

    a_1 intersect C[t].                                (9)

For a node over t=c this forces a zero at c; a tangent collision can force
higher order. These factors are actual section conditions, not removable
by merely renaming an abstract Riemann--Roch basis.

This theorem does not say that every unrestricted polynomial trace preimage
satisfies E's stronger finite-boundary and infinity pole bounds. That is a
second, distinct lifting problem. It also does not prove that the
velocity-weighted E residue functional vanishes. The next packet computes
the finite-parameter trace lattice inside E's low-q-degree numerator space.

Red parent `R30_E_GENERIC_KELLER_COMPATIBILITY` is not removed. The specified
missing implication narrowed here is the original-polynomial trace section
condition, now an explicit all-order branch ideal instead of an unspecified
denominator-clearing operation.

## 7. Finite Luna obligations

1. Recheck the inherited C0 trace-image theorem and its analytic adapter,
   rather than treating this packet as its independent review.
2. Check (4) for an irreducible cusp and for a reducible singular germ, with
   the link criterion at its actual reduced curve scope.
3. Rebuild the height-one denominator argument and the flat kernel adapter.
4. Check the colon identity, exact sequence, and power-length calculation for
   arbitrary k and r, including singular branches and higher tangencies.
5. Replay the five local controls above; mutate m to 1 in the tangency and
   replace triple-point length three by r-1 to verify rejection.
6. Keep target a_k, normalizer retained J_k, and E's pole-bounded source
   subspace distinct in every downstream use.

Shared graphs, instructions, literature ledgers and frozen registries are
untouched. Bibliographic and graph integration is proposed only in the final
handoff of this continuation.