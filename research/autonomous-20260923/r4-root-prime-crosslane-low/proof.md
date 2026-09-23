# R4: a total toric-root budget, not a three-root producer

23 September 2026. AUTHOR-PROOF of a scoped corollary; no R4 exclusion.
Owner: astra_root_prime_r4_consumer. Base: d23f3842787691667a51614eedc15eee6fb96887.

## Carrier and exact result

Let F=(P,Q) be an actual original-plane Keller pair on X=Spec C[x,y].
Let Y be its same-field finite normalization, with exactly n missing prime
components. Fix these source polynomial coordinates. For each integer m>=1
put t=xy, B_m=x^(m+1)y^m. For each output that has positive pole on the
associated toric divisor D_m, take the distinct nonzero roots of its leading
coefficient. Let R_m be the union of these root sets for P and Q.

**Corollary.** The disjoint union of the sets {(m,d): d in R_m}, over all
m>=1, has cardinality at most n. In particular, on the reviewed R4
mu=11, f=2, r=4 carrier this total cardinality is at most two.

This is stronger than a separate bound of two in each chart. It is a
necessary condition, not a contradiction. It applies in any fixed original
polynomial coordinate system; budgets from different coordinate systems
must NOT be added.

## Proof

For each (m,d), reviewed Theorem R produces an actual missing prime Z whose
valuation v has center t=0, B_m=d. Hence a=v(t)>0, v(B_m)=0, and

    v(x)=-ma,       v(y)=(m+1)a.

For a fixed m, distinct roots give distinct centers and hence distinct
primes, as in Theorem R. For different m, a prime could not serve twice:
its ratio v(x)/v(y) would equal both -m/(m+1) and -m'/(m'+1).
Cross multiplication gives m=m'. Every produced prime therefore belongs
to at most one pair (m,d). Choosing one prime for each pair injects this
set into the n actual missing primes. Equivalently any n+1 pairs would
produce n+1 distinct primes, proving the bound without an infinite choice.
Taking a union over the outputs does not double count their common roots.
Theorem R applies to either polar output, and the center (m,d) is the
same datum in both applications. This proves the corollary.

The exact R4 carrier has precisely E(3,2), E'(2,1), so n=2. If two
pairs occur, their produced primes exhaust E,E' and their actual indices
are respectively three and two, in some order; they cannot be freely
assigned larger indices. No third prime is available.

## What the R4 results do and do not supply

The reviewed R4 reduction gives a rational generic fibre of the target
coordinate u with three poles of its mate v and eight finite omissions.
It also gives original polynomials A,B,W=B-A with a unit-ideal triad,
Jacobian-residue identity, and C(u,B/W)=C(x,y).

The separately authored five-horizontal adapter describes a ruled model
with three polar sections and two degree-four horizontal missing curves.
That adapter is not needed for the corollary above. Even if accepted in
full, its variable B/W is a rational parameter over C(u), not the source
monomial B_m; u is not asserted to be a source coordinate. Its three
polar sections are poles of v on the generic u-fibre. Theorem R instead
counts base points at nonzero roots on a fixed toric predecessor D_m.
No map in either packet identifies these three sections with three
such base points. A polynomial birational pair is not a polynomial
coordinate pair; a function-field identity cannot license this change
of carrier.

Thus the reviewed conclusions presently yield a necessary total root
budget <=2. I have not proved that their complete hypotheses fail to
force a third root by some additional argument. Such a nonimplication
would require a genuine control satisfying the full proposed weaker
contract, and no such control is supplied here. In particular this is
not a no-go theorem for the cross-lane route.

## Positive consumer and first checkpoint

The exact consumer is: on the actual R4 carrier, produce three distinct
pairs (m,d) in one original polynomial coordinate system. This would
contradict the two-prime budget and exclude r=4 (or any other R4 sector
with the same complete two-prime contract). One need not put all three
roots in a single chart. A still cheaper consumer is a single produced
root with proven index outside {2,3}, or a proof that its prime differs
from both E and E'. None is established here.

Before an attempted three-root proof, the cheapest decisive falsifier
of its adapter is to check whether the asserted coordinates generate
C[x,y], and whether the stated polynomial actually has a positive D_m
pole and three distinct nonzero leading roots. Counting the three
mate-polar ends does not perform either check. The exact unfilled step
is a source-coordinate Newton-face producer from the marked R4 triad.

Full J enters through Theorem R's unit two-form and genuine base-point
argument. It forces a finite-target exceptional curve in the same
normalization; the reviewed non-Keller GI1/GI2 control lacks this unit
form and defeats a root-to-prime inference without it. The new counting
step uses actual divisorial valuations, not an abstract cover. The
surface-specific step is inherited from Theorem R, whose infinity
curve argument fails in dimension three. No CAS experiment or finite
search is being promoted to a proof.
