# Original-plane polar floor and a width obstruction to negative split primes

2026-09-24. AUTHOR-PROOF; fresh independent review required.
Owner: row8c_actual_adapter. No unrestricted row-8c exclusion.

## 1. Theorems and exact consumer

Let (P,Q) be an actual polynomial Keller pair on the WHOLE X=A2_(x,y),
Y its finite normalization, mu=[C(x,y):C(P,Q)], and Z_i all missing
prime curves of Y\X. Let e_i be their generic normal indices and
f_i their residue degrees. Set t=xy, a_i=v_(Z_i)(t), and

    delta_P(Z_i)=f_i n_P(image Z_i),
    N_P=sum_(a_i<0) (-a_i) delta_P(Z_i).

Keep the reviewed Laurent width W(P), axis contribution A(P), positive
capacity C(P)=W(P)-A(P), and output-polar total R_P from the signed ledger.
Use analogous notation with P and Q interchanged.

**Polar floor.** R_P>=mu and R_Q>=mu. More precisely, on any common
resolved original source,

    R_P = mu + sum_(C in H_P) (-v_C(t)-q_C) d_P(C),        (PF)

where H_P consists of P-horizontal, Q-polar boundary components,
q_C=-v_C(Q)>0, d_P(C)=degree(P|C), and every displayed summand is
nonnegative. Thus the exact signed ledger implies

    W(P)>=mu+N_P,      W(Q)>=mu+N_Q.                     (1)

**Original-plane consequence.** Combining (1) with the separately reviewed
source Euler budget, reconstructed in Section 4, gives

    W(P)>=1+sum_i e_i+N_P.                              (2)

The sum here is over ALL missing primes, including index-one omissions.
It is sum e_i, not sum e_i f_i. Residue degrees remain in N_P. The stronger
ef budget in docs/normalization-boundary-budget.md is NOT an input.

**Split negative-sector exclusion.** Assume the literal reviewed split
first-free source with its two actual primes M0,M1, each having
(a,e,f,n_P)=(1,3,1,2), and the complete same-coordinate active hypothesis
n_P(W)>=2. If the ENTIRE actual polynomial P satisfies

    W(P)<=11 and C(P)>4,                                (3)

then no ramified missing prime has v_Z(xy)<0.

This is a theorem for actual original polynomial sources under an exact
finite-support hypothesis, not a conclusion from a fixed boundary jet.
It also applies when the two split primes have coincident target images.

## 2. Pole-order inequality, including every cancellation

Resolve P,Q,t on a smooth projective surface obtained by boundary blowups
of the original P2, leaving X unchanged. At a general point of C in H_P,
choose a normal parameter z and tangential parameter w, and write

    P=p_0(w)+O(z), Q=z^(-q) H(z,w), H(0,w)!=0,
    t=z^a U, B=x^3y^2=z^b V,

with U,V units and a,b arbitrary integers. Since P|C is nonconstant,
p_0' is nonzero in the characteristic-zero function field. Consequently

    ord_C(dP wedge dQ)=-q-1.                            (4)

The coefficient from dP tangential and dQ normal is nonzero; the other
wedge term has strictly larger order. This remains true when p_0' has
special zeros, because the order is taken at the generic point of C.

Independently, the original coordinate identity

    dx wedge dy = -dt wedge dB/B

gives

    ord_C(dx wedge dy)>=a-1.                            (5)

Expand dB/B=b dz/z+dV/V and dt=a z^(a-1)U dz+z^a dU.
Every surviving term has order at least a-1. Leading cancellation can
only raise that order; (5) holds for a<0, a=0 and a>0 alike.
The full Jacobian identity makes (4) and (5) compatible only if

    -a>=q.                                             (6)

In particular every C in H_P has a<0, and -a-q is a nonnegative integer.
The same argument works for H_Q without changing source coordinates.

## 3. Why the sum of mate-pole degrees is mu

Choose a generic P value lambda. Its smooth projective fibre completion
may be treated as a disjoint union if necessary. For a further generic Q
value, the common level (P,Q)=(lambda,eta) has exactly mu points: F is
generically finite of field degree mu and etale. Therefore the SUM of the
degrees of Q on all completed fibre components is mu. No connected-fibre
or Kaliman-coordinate substitution is used.

Every affine point of the original P fibre has finite Q, because Q is a
polynomial on the WHOLE A2. Choose lambda away from the finitely many
constant values on boundary components, boundary crossings, and critical
values of the nonconstant boundary restrictions. Then all Q poles on the
completed fibre occur at transverse intersections with H_P. A component C
contributes d_P(C) intersection points, each of pole order q_C. Hence

    sum_(C in H_P) q_C d_P(C)=mu.                       (7)

The degree d_P(C) includes the full residue multiplicity over the P-line.
Boundary components with P constant or P infinite miss this generic finite
fibre. Horizontal components with Q finite supply finite-target missing
points, not poles. There are no retained boundary divisors: the resolved
surface dominates the original P2 by blowups outside X. This lists all
boundary types without discarding any zero or negative t contribution.
Equations (6),(7) prove PF.

The reviewed pole ledger counts every pole of t on the same generic fibre:
W(P)=N_P+R_P. Its finite-Q horizontal divisors are the actual missing primes
of the SAME Y, with all residue factors. Substitution proves (1).

## 4. Exact scope of the reviewed source Euler budget

We consume Theorem A/B of
research/coord-20260922/genus-drop-attack/proof.md, with BOTH independent
reviews listed below. The review of B was conditional on A; the separate
review of A establishes it for the actual irreducible finite normalizer.
Its density caveat is automatic here. No assertion about irreducible
fibres in that packet's other theorems is needed for A or this Euler step.

The reviewed A gives that the missing curves are disjoint, unibranch,
with A1 normalizations. Thus chi(Z_i)=1 and chi(Y)=1+s, s their number.
The finite map pi:Y->A2 has local degree d_p at p. Over a generic point of
Z_i this LOCAL degree is e_i, not e_i f_i. Global residue degree f_i counts
how many points of Z_i occur over a generic IMAGE point; it is not the
local degree at any one of those source points. Finiteness and conservation
of local degree give d_p>=e_i at every p of Z_i, with equality outside a
finite set. The finite map is etale on the whole original X.

Integrating the degree over target fibres gives

    mu = chi(Y)+integral_Y(d_p-1) dchi
       = 1+s+sum_i[(e_i-1)+sum_(p in Z_i)(d_p-e_i)]
       = 1+sum_i e_i+sum_i sum_(p in Z_i)(d_p-e_i).         (8)

All last summands are nonnegative. This is the reviewed e-only budget and
proves mu>=1+sum_i e_i, including unramified missing curves with e_i=1.
It has no target-coordinate restriction. No unreviewed ef strengthening
is used. Combining it with the signed ledger gives (2).

This is information absent from the rational negative-sector control:
its source is a torus rather than A2, and its two omitted curves intersect.
For e=3 that control has mu=6 and generic omitted indices 3,6, contradicting
1+sum e=10 precisely because the original-plane hypotheses of (8) fail.
The rational full-J identity alone cannot recover (8).

## 5. Proof of the split exclusion and a sharper selected-prime bound

The two split primes contribute exactly four to C(P). If C(P)>4, reviewed
CAP supplies at least one additional missing prime U with a_U>0 and
positive delta_P(U). It is distinct from M0,M1. It may be unramified;
we use only e_U>=1 and do not omit it.

Suppose a ramified missing prime V has a_V<0. It is distinct from all
three positive-a primes. Since its image is active, the complete projection
hypothesis gives n_P(image V)>=2. Thus

    e_V>=2, (-a_V) f_V n_P(image V)>=2.

Equation (2), retaining just these four distinct primes, gives

    W(P)>=1+3+3+e_U+e_V+(-a_V)f_V n_P(image V)>=12.

This contradicts (3). More precisely any such V forces

    W(P)>=8+e_V+(-a_V) f_V n_P(image V).                  (9)

For a negative index-three, residue-one prime of P-degree two and a=-1,
(9) gives W(P)>=13. Additional missing primes and local degree excess only
raise this lower bound. No assumption on the target images being distinct
was used, only that the indicated prime divisors are distinct.

The earlier compatible INTEGER ledger had indices 3,3,2,3, mu unassigned,
N_P=2 and R_P=9. Original-plane (8) forces mu>=12, whereas PF forces
mu<=R_P=9. Equivalently (2) would require W(P)>=14, not its specified 11.
Thus it is incompatible with these additional actual-source constraints.
It remains a control for the weaker capacity equations alone.

## 6. Exact GI10 consumer and the cheapest polynomial falsifier

The finite GI10 representative has W(P)=11,C(P)=8. IF an actual polynomial
completion retains W(P)<=11 and C(P)>4, the theorem excludes negative-t
ramified missing primes for that completion. If it also retains rootless
extreme diagonal coefficients, the reviewed finite-level capacity theorem
excludes valuation-zero ramified primes. Then every additional active
component must have ramified primes in the positive-t sector; with the
full D0-leading hypothesis, those outside M0,M1 have v_Z(B)!=0.
This is a restricted placement conclusion, not a contradiction: capacity
eight still leaves four units beyond the split contribution.

No finite GI agreement proves these ENTIRE-support conditions. Allowed
higher layers may change W,C or their extreme diagonals. Nothing here
bounds those changes or excludes the surviving positive-t sector.

The first completed-polynomial falsifier for an OVERSTRONG polar claim is

    P=x+y^d, Q=y, d>=2.

It is a global polynomial automorphism, with inverse x=P-Q^d,y=Q and mu=1.
On P=lambda, t=lambda Q-Q^(d+1) has its sole pole of order d+1, while Q
has pole one: R_P=d+1. On Q=lambda, t=lambda P-lambda^(d+1) gives R_Q=1.
Thus PF is sharp in one direction but there is no upper bound on R_P in
terms of mu alone, even for whole-plane polynomial full-J maps. This
example has no missing primes and does not realize the split hypotheses.
It tests the precise polar inequality without inventing a hypothetical
noninvertible polynomial mate.

## Provenance and validation

Pinned inputs:
- research/coord-20260924/row8c-capacity-next/proof.md and
  review-luna-low.md (exact signed pole ledger).
- research/coord-20260924/row8c-global-active-support/proof.md and
  review-luna-low/review.md (CAP and finite GI10 support calculation).
- research/coord-20260922/genus-drop-attack/proof.md, Section 2/Theorem A
  and Section 3/Theorem B; review-sonnet/review.md AND
  review-theoremA-sonnet/review.md.
- research/coord-20260924/row8c-negative-sector/proof.md (closest rational
  full-J control and its complete omitted-prime audit).

No new literature, bounded counterexample search or finite-jet inference
is used. A short exact checker calibrates the polar inequality on the
completed polynomial automorphisms and verifies the two numerical consumers.
The checker ran under timeout 120, exit zero; its exact output is retained
in check-results.json. The source-plane topology and curve-fibre pole
degree are essential; no
higher-dimensional inversion conclusion is inferred. Base and hashes are
frozen in this directory. No authoritative files are changed.
