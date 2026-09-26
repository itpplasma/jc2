# W16 global-source literature audit: low multiplicity and Orevkov-at-infinity scope

26 September 2026. **AUTHOR LITERATURE AUDIT; fresh independent review required before graph promotion.**
Consumer: `W16_SCOPE_ASSEMBLY`.
The repository literature search for `Domrina`, `Orevkov three-sheeted`, and
`four-sheeted polynomial` returned no indexed local hit, so the primary published sources
were checked externally. No PDF is added here to avoid duplicating an unverified local copy.

## 1. A source-global theorem the W16 graph should consume

For a polynomial Keller pair
[
F=(P,Q):mathbf C^2	omathbf C^2,qquad J(P,Q)inmathbf C^*,
]
the generic number of preimages equals the field degree
[
mu=[mathbf C(x,y):mathbf C(P,Q)].
]

Two classical primary results apply directly to this same (mu).

* S. Yu. Orevkov, *On three-sheeted polynomial mappings of C^2*,
  Math. USSR-Izvestiya 29 (1987), 587--596, Theorem 1.1:
  the Jacobian of a two-sheeted or three-sheeted polynomial mapping
  (mathbf C^2	omathbf C^2) cannot be a nonzero constant.
  Primary English PDF: https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf .
* A. V. Domrina, *On four-sheeted polynomial mappings of C^2. II. The general case*,
  Izvestiya: Mathematics 64 (2000), 1--33:
  there are no four-sheeted polynomial mappings (mathbf C^2	omathbf C^2)
  whose Jacobian is a nonzero constant.
  Primary bibliographic/English-version record:
  https://www.mathnet.ru/eng/im273 , DOI 10.1070/IM2000v064n01ABEH000273.

Orevkov's 2001 paper also explicitly summarizes that the restrictions developed
at infinity are sufficient, together with the cited three- and four-sheeted papers,
to exclude polynomial-Jacobian counterexamples of topological degree (Nle4).

Therefore every hypothetical nonautomorphic W16 source satisfies the exact global filter
[
oxed{muge5}.                                                   	ag{L}
]

This is independent of chart choice, missing-prime count, (q_i,e_i,eta_i),
normalizer singularities, or the common-leading-form reductions. It should be
applied before any singleton or multiprime arithmetic branch with fixed (mu).

For (mu=1), the existing W16/UFC terminal degree-one consumer is the relevant
inverse suffix; the literature result above is only needed for (mu=2,3,4).

## 2. What Orevkov 2001 does NOT supply universally

The current global-budget frontier needs a lower bound for the conductor
(c_p) at a missing-boundary place of a generic Keller pencil. It is tempting
to import the splice equations from S. Yu. Orevkov,
*Counter-examples to the "Jacobian Conjecture at Infinity"*,
Proc. Steklov Inst. Math. 235 (2001), 173--201.

That transfer is not valid without a new source selector.

Section 2.4 begins with the explicit hypotheses:

1. one single dicritical component;
2. its image branching curve has exactly two characteristic pairs at infinity;
3. the additional condition (*) that some irreducible component of the boundary
   has a preimage with only one irreducible component not contracted to a point.

Only **under these assumptions** does Orevkov specialize the splice diagrams and
derive equations (8)--(15). In particular equation (15), relating a Jacobian
order to splice data, belongs to this restricted carrier. The subsequent finite
Diophantine search is likewise for that specialized graph.

Thus Orevkov 2001 does **not** presently give the missing universal inequality
[
c_pge 	ext{(source-derived lower bound)}
]
for an arbitrary actual W16 missing prime. Using those equations globally would
silently assume exactly the sort of source-wide boundary selector still missing
from W16.

The same paper states that its nonflat Jacobian-at-infinity example cannot come
from polynomials, but the proof in Section 4 uses coefficient analysis of that
specific graph; it is not a theorem assigning the required conductor bound to
every Keller source.

## 3. The useful literature-shaped target

The global-budget packet already proves that Euler characteristic,
Riemann--Hurwitz, adjunction, and degree/norm counts alone are insufficient.
The literature audit sharpens the only credible topology-at-infinity route:

> derive, from the **actual BGV source chart and unchanged Keller pair**, enough
> splice/semigroup structure at an (M_i)-place to verify a hypothesis under
> which a Neumann--Orevkov/Domrina inequality gives a strict conductor lower
> bound.

The theorem must start from data already universal in W16:
[
M_isimeqmathbf A^1,quad
x=u^{-q_i},quad
y=u^{q_i+e_i}(c-eta_i(1/u)),quad
J_{u,c}(A_i,B_i)=-q_ikappa u^{e_i-1},
]
plus the generic pencil member (aP+bQ=c_0).
It may then derive characteristic-pair or splice data; those data cannot be assumed.

A particularly valuable first discriminator is to prove that in the singleton
case the generic pencil branch at the sole missing prime has either

* at least two characteristic pairs with a quantitative semigroup conductor bound, or
* one of the low-complexity configurations already excluded by the classical
  (mule4) results or by a reviewed W16 chart theorem.

This would interact directly with the global budget identity
[
a_i-1=(d-3)q_i-c_p
]
rather than generating another equivalent scalar count.

## 4. Immediate consequences for scheduling

1. Add (muge5) as a source-global prefilter after independent review.
   Any (mu=2,3,4) singleton/multiprime queue branch is obsolete.
2. Do **not** spend workers deriving another Euler/RH/adjunction identity; the
   current packet has an explicit integer witness showing that family is exhausted.
3. Do **not** import Orevkov §2.4 equations (8)--(15) unless the actual W16
   source is first proved to satisfy its one-dicritical/two-characteristic-pair/(*) hypotheses.
4. Highest-value new theorem target: an actual-source (M)-place
   semigroup/conductor lemma, preferably expressed in the singleton finite-free
   matrix-factorization carrier so that exact-J derivations and boundary data
   remain on one source.

## 5. Primary-source read depth

* Orevkov 1987: theorem/abstract statement identifying multiplicity (2,3)
  exclusion.
* Domrina 2000: general-case theorem/abstract statement excluding multiplicity 4.
* Orevkov 2001: Introduction; Section 2.3--2.4, especially the hypotheses at
  the start of §2.4 and equations (8)--(15); reference list identifying the
  two four-sheeted papers. The browser screenshot endpoint was attempted for
  the PDF but returned a cache-miss error; the parsed primary PDF text was
  available and the scope statements above were checked there.

No claim is made that the desired universal conductor theorem is already in
these sources.
