# Literal admission: invariant obstruction and a failed cyclic repair

Status: **AUTHOR NARROWING / SCOPED ADAPTER NO-GO; independent review required.**
Consumer: `COVERING_ROW8C_GATE`. Worker: literal-admission, lead 7.
Frozen base: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.
Missing historical files were read only at
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`; exact hashes are in
`source-manifest.json`. No shared state or Git index was changed.

## Frontier and result

The intended universal admission would place every required historical
central configuration into the literal split first-free original-plane
chart, on the same `R=C[P,Q] subset S=C[x,y]` and its normalization `A`.
That implication is not supplied. There is a source-invariant obstruction:
the chart requires two distinct ramified missing primes of index at least
three; with its complete projection hypothesis it requires two distinct
primes `(e,f)=(3,1)`. A one-long-cycle source cannot be put into this chart
by any coordinate or completion change preserving the actual finite map.
This is a conditional incompatibility of source predicates, not existence
of a Keller source satisfying the incompatible predicate.

The substantive repair tested here is cyclic base change of the marked
central cap. Its exact normalization gives an additional result:

> For `eta=u^k w^e`, pull back transversely by `eta=zeta^d` over the
> punctured `u`-line. Put `g=gcd(e,d)` and `h=gcd(e,d,k)`.
> Over `zeta=0` the normalized pullback has **h** generic primes,
> each with normal ramification `e/g` and residue degree `g/h`.

Thus base change must retain residue degree and all factors. It does not
generally turn `g` cycles into `g` distinct primes. No transverse cyclic
base change turns one `e=3` prime into two `(3,1)` primes. Some higher-index
caps do split into such primes, but this changes the source/target map and
does not provide admission of the original Keller source. The conditional
literal-chart theorems survive unchanged.

The graph's **full literal Row8c sector** is broader than the precise split
chart used by the existing algebraic packets. This note does not silently
define that whole sector to be the split chart, and does not prove a no-go
for every possible future full-sector theorem.

## 1. Exact recovered entrance contract

Read sources: index-placement `application.md` sections 1–4, its full proof
and independent review; `ROW8C-MULTICHART-GLUING/result.md` through its
common-frame images; G18 `result.md` through its complete meridian frame;
and `w9r3-jsj-missing-slope-chart/proof.md` sections 1–2 and stated scope.

The actual original pair must be polynomial with constant nonzero Jacobian.
In the unchanged source and output frame the common chart is

```
t=xy, B=x^3 y^2=1+ts,
x=(1+ts)t^-2, y=t^3/(1+ts),
dx wedge dy= -t/(1+ts) dt wedge ds.
P=t^-2 h(s)^2+t^-1 C(s)+F(s)+O(t),
Q=lambda t^-3 h(s)^3+t^-2 D(s)+t^-1 E(s)+G(s)+O(t),
h=s(s-1), lambda!=0.
```

All displayed coefficient functions are polynomial in `s`. The entire
original polynomial, rather than an arbitrary finite chart jet, is the
carrier. The source monomial identity
`x^i y^j=t^(3j-2i) B^(i-j)` gives the exact lattice cone
`k+3n>=0, k+2n>=0` for `t^k B^n`. Conversely each lattice point gives the
original monomial with exponents `(i,j)=(k+3n,k+2n)`. This is an exact
membership test, not a proof that a chart series satisfying several rows
comes from a finite polynomial.

For the two specific first blowups `s=r+tw`, `r=0,1`, regularity of both
outputs is equivalent to the following negative-row conditions:

```
C(r)=0; D(r)=D'(r)=E(r)=0, for r=0,1.
```

Indeed the only possible negative terms in the pullbacks are
`t^-1 C(r)` for P and `t^-2 D(r)+t^-1(D'(r)w+E(r))` for Q.
The fixed leading rows have root orders two and three. All higher rows
are regular there. This gives both necessity and sufficiency for these
two divisors to map to the finite target; it is not a sufficiency test for
the complete source, its Jacobian, or its chart admission.

The additional entrance hypothesis is **every active image component W**
has `n_P(W)>=2` in this same output P. It includes all active components,
excludes active vertical components, and is not a conclusion from a
two-cubic picture. The reviewed root multiplicity theorem gives, at each
root r, on the actual full normalizer,

```
(2,3)=sum_(Z centered at r) a_Z f_Z (n_P(W_Z),n_Q(W_Z)),
e_Z >= 2 a_Z+v_Z(s-r) >=3.
```

Without the projection premise this already gives two disjoint nonempty
sets of actual missing primes, each with `e>=3`. With the premise, the
P equality forces one prime, `a=f=1`, `n_P=2`, at each root. The full
Jacobian then forces the displayed negative-row conditions, and identifies
the actual prime with the first exceptional. Its form order is two, so
`e=3`; the restriction degrees are `(2,3)`, hence `f=1`.

These two primes need not exhaust the missing set. Their two images may
coincide. Their first-exceptional parameters have one infinity place each;
after completing the square the restrictions are
`P=v^2+beta`, `Q=L v^3+c v^2+d v+epsilon`, `L!=0`.
For `d!=0` the affine image has two distinct normalized branches at its
node; for `d=0` it is cuspidal. Their projective infinity is one smooth
branch. Branches, infinity places, other missing primes, retained primes,
inactive components, and intersections with every other component must all
remain in an admission record. The split image equations alone do not
identify any component-knot fibre with a full-link/JSJ fibre.

For the later G18 topology consumer one further keeps the actual connected
cover over the **full** reduced divisor complement and its common based
meridian frame. Inactive generators may act trivially; they are still in
the complement. Index-one missing primes are not relabelled retained merely
because they act trivially. Ordinary generation is required at the exact
common frame used to transport source sheet marks.

## 2. First failed variant: normalize the original source into the chart

Let `pi:Spec(A)->Spec(R)` be the finite normalization of this fixed F, with
its fixed open source `X=Spec(S)`. Under isomorphisms of this marked map,
the divisorial ramification/residue multiset, and whether each prime is
missing or retained, are invariant. This follows from the induced
isomorphisms of the generic DVR extensions and their residue fields.
Changing a boundary completion does not change `A` at all. Source or target
polynomial automorphisms similarly give isomorphic marked finite maps;
they may change projection degrees but cannot create a new missing prime.

Therefore any same-source coordinate normalization into the split chart
would already certify at least two actual `e>=3` missing primes. Under its
projection premise it would certify two distinct `(3,1)` primes. In a
sole-active source each missing prime contributes f cycles of length e
to the same generic meridian, including its genuine fixed/index-one
companions. A complete profile with at most one cycle of length >=3 is
incompatible. No coordinate change, conjugation of connectors, or boundary
blowup removes this contradiction. Likewise the recorded complete R4
profile `(3,2),(2,1)` has only one prime of index >=3, even though it has
two length-three cycles. Counting cycles instead of primes would miss this
obstruction.

This refutes the *proposed adapter on that predicate*. It is not a source
counterexample and does not close that residual family. The reviewed
split-face theorem already establishes the prime production; the new
admission conclusion is that all source-preserving coordinate/completion
repairs inherit its obstruction.

## 3. Second variant and substantive repair: change the cap by base change

The historical local cap has its own assumptions: smooth normalizer at the
specified corner, missing normalization A1, residue degree one, and the
actual coprime end orders `(r,s)`. Its tube is `eta=u^k w^e`, with
`k=eb+r+s-1`. On its e labels the negative u-loop with eta held fixed acts
by addition k modulo e. Thus `o=e/gcd(e,k)` is **orbit length**, and
`o=1` means pointwise triviality, not transitivity. For `(r,s)=(2,3), e=3`
it gives `k=3b+4` and `o=3`. This identification requires the actual marked
cap and fibre; the algebraic two-prime chart alone does not supply it.

A change of normal frame `w'=u^a w` changes k to `k-ea`, preserving o.
It therefore cannot force `e|k`. A ramified longitudinal pullback `u=v^d`
does replace k by dk and can make `o=1` (take d divisible by the old o).
But this is a degree-d map of boundary tori, not a marking-preserving
isomorphism. The original central loop has been replaced by its dth power.
Pointwise triviality of that power says nothing new about the original loop.

To repair the missing prime budget instead, consider a **transverse**
pullback `eta=zeta^d`, with d positive. The following assertion concerns
only this local Kummer generic chart over `C[u,u^-1]`; no global
normalization of an original Keller source is being described.

**Exact normalization lemma.** For arbitrary integer k and e,d positive,
write `g=gcd(e,d)`, `h=gcd(e,d,k)`. The normalization of

```
u^k w^e=zeta^d
```

has h generic primes above `zeta=0`, each with ramification `e/g` and
residue degree `g/h` over `C(u)`.

Proof: at a generic such prime the valuation relation gives
`v(w)/v(zeta)=d/e`. Put `E=e/g`, `D=d/g` (coprime), and
`theta=w^E/zeta^D`. Then `theta^g=u^-k`. Over `C(u)` this residue equation
has h irreducible factors, each of degree `g/h`:

```
theta^(g/h) - xi_h^j u^(-k/h),  j=0,...,h-1.
```

They are irreducible since `gcd(g/h,k/h)=1`; at the u valuation the
fractional valuation of a root has denominator `g/h`. Over each residue
field, `w^E=theta zeta^D` is a totally ramified extension of degree E:
the same valuation denominator argument uses `gcd(E,D)=1`. Characteristic
zero makes the unit lifting tame; a unit does not add further inertia.
This supplies one prime per residue factor, with exactly the asserted
indices. The degree sum is `h*(e/g)*(g/h)=e`, so no factors are omitted.
Equivalently, on the e-sheet set `Z/e`, the pulled-back longitudinal and
transverse loops act by +k and +d. Their joint orbits number h; transverse
orbits have length e/g, with g/h transverse orbits per joint orbit.

This last permutation calculation is also the independent finite oracle;
it distinguishes connected prime components from inertia cycles. The
normalization proof is uniform in all e,d,k, whereas the oracle is bounded.

Consequences (not Keller examples):

| e,k,d | generic primes | (normal index, residue degree) | meaning |
|---|---:|---|---|
| 3,3,2 | 1 | (3,1) | no new missing prime |
| 3,3,3 | 3 | (1,1) | splitting removes the index-three ramification |
| 3,4,3 | 1 | (1,3) | three fixed local cycles form one residue-three prime |
| 6,6,2 | 2 | (3,1) | both factors are necessary |
| 6,1,2 | 1 | (3,2) | two length-three cycles are one prime |

For example `u^6 w^6-zeta^2=(u^3 w^3-zeta)(u^3 w^3+zeta)` gives the
fourth row. The last row is irreducible, and its residue equation is
`theta^2=u^-1`; this is precisely why it cannot be called two primes.

One original e=3 cap can therefore never acquire two `(3,1)` primes under
this repair: g is either 1 (one index-three prime) or 3 (index one).
In general a single cap produces at least two `(3,1)` primes exactly when
`e=3g`, `g>=2`, `g|k`, and `gcd(e,d)=g`. Even then the repair has changed
the target and its pulled-back source. It has not provided `R subset S`,
original polynomial membership, the plane topology, the same missing marks,
the complete projection menu, or the original central fibre. Excluding
that altered chart cannot be transferred to the original source without
a separate descent theorem. No such theorem is asserted here.

## 4. Certificate, first gap, and next distinct test

`check.py` independently enumerates the joint permutation orbits and the
transverse cycles inside each orbit, and compares these observable counts
with the normalization lemma. It tests e=1..30, d=1..30, k=-30..30.
Positive and negative controls are the five table rows. A deliberate
mutant replacing h by g fails at `(6,1,2)`, and a mutant treating all fixed
cycles as separate primes fails at `(3,4,3)`. The computation does not
test existence of any original Keller source; hashes are provenance only.

FIRST GAP: a required historical central configuration must itself produce
the fixed original-plane split leading face and complete projection menu,
or be discharged by an independent argument. In one-long-cycle profiles
the prime inventory proves that this precise admission is impossible, so
repeated coordinate normalization is not a distinct next experiment.

SURVIVING CONDITIONAL SUFFIX: once the actual original source supplies the
literal chart, all factors, full support and marking adapters, the reviewed
two-prime production and subsequent common-frame coefficient identities
apply. Distinct-image m=7/m=9 and its complementary cases remain separate;
the literal chart alone does not establish a source-selected connector or
historical full-link fibre identification.

NON-CLAIMS: no existence of a source with the incompatible prime predicate,
no global base-change realization in `C[x,y]`, no exhaustive definition or
exclusion of full literal Row8c, no central o=1 theorem, no R6/R7 closure,
and no promotion of any project status. Non-coprime deeper R6 end orders
are outside the archived smooth coprime cap statement.

NEXT DISTINCT TEST: on one unchanged required source, inventory its complete
actual missing-prime `(e,f)` data before attempting this admission. For a
one-long-cycle source retain the direct-bypass branch; for a compatible
inventory, the next necessary producer is the original Laurent cone and
split leading face, together with the complete same-output projection
bound and an independently prescribed full-link fibre. Local cap base
change and coordinate renaming supply none of these.
