# Fresh Luna audit of the uniform CI-04d tail-rank packet

22 September 2026. This is an independent proof audit only. It changes no
author file, `PLAN.md`, graph, ledger, or earlier review, and makes no
promotion, commit, push, gate, or Lean claim.

## Frozen input

The requested base is
`ba8be04fe02046117b5ac98f8463cfd2102e8ee7`. The author continuation was
reviewed at the supplied file hashes:

```text
02-result.md          4c5dee7fbd2a8c7299adda59146fd82e4daf28414e819b9bca89211663987b8e
check_cohomology.py  a87ce87c036064bf142bfdc74ef6725b42572c0f1d5310a26422fd8ce693aa19
addition patch        6e62c06442b946e35d5d53f05440d47a0d8c3d87776e82db8ba24427b07f22f5
```

The proof hash matches the supplied input. The shared checkout's untracked
checker was subsequently changed by concurrent work, so I treat the supplied
hash and handoff receipt—not its later bytes—as the frozen checker input. The
recorded frozen run ended with `FAILS 0 []`; the proof audit below does not
depend on that author checker as a mathematical oracle.

## Verdict

```text
VERDICT: PASS
```

This is a pass at the packet's stated marked-cluster scope. The continuation
proves the uniform rank dichotomy and the existence of simultaneous
degree-99 polynomial pencils for every admissible common cluster. It does not
prove a constant Jacobian, a Keller pair, or any unrestricted JC2 statement.

## Reviewed scope

I reconstructed the following dependency chain:

1. the forced-component and `H^1`-vanishing certificates for `T`, `T-A`,
   `T-2A`, `T-C`, `T-a_i`, and `U-C`;
2. the exact section dimensions and the restriction maps to `C` and the
   `a_i`;
3. the affine first-tail locus and the actual infinitely-near jet equation;
4. the rank-three normal-derivative image and the one/two-dimensional final
   kernels;
5. avoidance of all positive polar components;
6. simultaneous P/Q choices, restoration of pullback-only blowups, descent,
   and the degree-16 product-map conclusion.

## Evidence and reconstruction

### Cohomology and fixed components

The two elementary operations used by the packet are valid on this rational
blowup surface. If `D.E<0` for an irreducible boundary component, every
effective representative of `D` contains `E`, so removing `E` preserves
`H^0`. For an addition sequence from zero, the restriction degree
`(D+E).E>=-1` gives `H^1(E,O_E(D+E))=0`; the long exact sequence therefore
propagates `H^1=0`. All displayed components are smooth rational curves, and
the residual divisors are effective, so `H^2=0` follows from
`H^0(K-D)=0` on the rational surface.

The finite certificates therefore give, independently of smooth-center
positions,

```text
h0(T)=11, h0(T-A)=4, h0(T-2A)=1,
h0(T-C)=10, h0(T-a_i)=9, h0(U)=4, h0(U-C)=1.
```

The notation `H0(T-A)` is naturally read as its image in `H0(T)` after
multiplication by the canonical section of `A`. The fixed-part certificate
for `T-A` says, in that embedded sense,

```text
K1 = H0(T-A) = s_(T-U) H0(U).
```

Indeed the fixed divisor for the abstract class `T-A` is
`(T-A)-U`; after embedding in `H0(T)` the extra `A` gives `T-U`. This
resolves the only potentially misleading shorthand in the packet.

### Restriction and first tails

Since `T.C=0`, `h0(T)-h0(T-C)=1` makes restriction to
`O_C(T) ~= O_{P1}` surjective. After choosing one nonzero frame on `C`, it
is the scalar `alpha`. The restriction to each `a_i` has degree one. Frames
on the `a_i` may be scaled to agree with the frame at their node on `C`, and
an affine coordinate with that node at infinity then gives

```text
s|a_i = alpha(s) z_i + beta_i(s).
```

There is no hidden gluing obstruction here: the relevant incidence is a
tree (in fact the `a_i` form a star over `C`), so these local frame choices
are independent. The map to `(alpha,beta_0,...,beta_7)` has kernel exactly
`H0(T-A)`: zero restrictions on all `a_i` force the degree-zero restriction
on `C` to vanish at an attachment, hence to vanish identically. Its image
has dimension `11-4=7`, and `alpha` is onto. Consequently

```text
L1 = {t in C^8 : (1,-t_0,...,-t_7) lies in the image}
```

is a nonempty affine six-space. Outside `L1` the first-condition kernel is
`K1` (dimension four); on `L1` it is `K1 + C s_t` (dimension five).
The rank-two restriction to every `a_i`, from
`h0(T)-h0(T-a_i)=2`, also proves that no `t_i` is constant on `L1`.

### Genuine infinitely-near condition and rank three

At a first tail point, the chart `z_i-t_i=u_i w_i` is the actual blowup
chart. The old node is `w_i=infinity`; hence a legal second center is exactly
a finite `c_i`. Dividing the pullback by the first exceptional factor gives
the weak-transform condition

```text
J_i(s)=partial_u_i s(0,t_i)+c_i partial_z_i s(0,t_i)=0.
```

This is not interchangeable with a second ordinary point condition.

For `k=s_(T-U)h` in `K1`, the factor after removing the single `a_i`
component is nonzero at every finite point of `a_i`; its only zero on
`a_i` is at the old node. Since `U.a_i=0`, `h|a_i` is constant and its
value is the value of `h|C` at `r_i`. The eight `r_i` are distinct. The
restriction map

```text
H0(U) -> H0(C,O_C(2))
```

is onto because its source has dimension four and the kernel `H0(U-C)` has
dimension one. Evaluation of quadratics at eight distinct points has rank
three. The nonzero local normal factors only rescale rows, so
`J(K1)` has rank three and is independent of the slopes `c_i`. Its kernel
is one-dimensional. Equivalently, it is contained in `H0(T-2A)`, whose
dimension is one, and contains the boundary section; hence it is precisely
the canonical `s_infinity` line. (The direct kernel calculation also uses
`h0(U-C)=1`.)

If `t` is outside `L1`, this leaves only `s_infinity`. If `t` is in `L1`,
the restriction on each `a_i` is a nonzero degree-one section with its
simple zero at `t_i`; therefore the coefficient of `c_i` in `J_i(s_t)` is
nonzero. The slope map has invertible diagonal linear part. The condition
`J(s_t) in J(K1)` is consequently a nonempty affine three-space in `C^8`,
independent of the choice of `s_t` modulo `J(K1)`. Thus the final `H^0`
dimension is exactly two on this locus and exactly one elsewhere.

### Polar-component avoidance

The reviewed CI-04c rows give `F_P.E=0` for every component with positive
`F_P` coefficient; the exceptional nonzero rows occur on zero-coefficient
P-section/D components. The positive support is connected and contains
`C`. On the good locus the independent section has `alpha=1`, hence is
nonzero on `C`. A nonzero section of a degree-zero line bundle on a smooth
`P1` is nowhere zero, so its nonzero node value propagates along the whole
positive-support tree. It shares no polar component with `F_P`.

The square-zero argument is then valid: `s_infinity` has divisor `F_P`, and
an independent section with no common component has intersection number
`F_P^2=0` with it. Every local intersection is nonnegative, so the divisors
are disjoint. The pencil is base-point free and its ratio to the boundary
section is a polynomial. The Q argument is identical.

### Center admissibility, simultaneous choices, and descent

The common-center hypotheses used are exactly the ledger's allowed ones:
the eight `a_i` attachment points are distinct, and the tail centers are
away from the old node. Finite `t_i` are precisely the first-center
condition; finite `c_i` are precisely the second-center condition. For two
systems, each coordinate `t_i` is nonconstant on `L1`, so each equation
`t_i^P=t_i^Q` is a proper hyperplane in `L1 x L1`. A finite union of such
hyperplanes cannot cover it. The P/Q first centers can therefore be made
distinct, after which the second centers lie on disjoint exceptional curves
and are automatically distinct and smooth.

The 88 omitted operations have zero plane multiplicity and no essential
point is their descendant. Restoring them is pullback on the two line
bundles; `H0` and the ratios are preserved. The reviewed two contractions
are orthogonal to the degree-99 classes, so the sections descend. This is
conditional only on the CI-04d ledger's stated noncollision/admissibility
contract, which is exactly the source scope of the packet; it is not a claim
for degenerate center choices outside that contract.

The original infinity coefficient is 99, so the descended ratios are degree-
99 polynomials on the retained affine plane. With both pencils base-point
free, `F_P.F_Q=16>0` rules out one-dimensional image and gives generic
product-map degree 16. This is the standard fibre-intersection argument.

## First bad bridge

None occurs in the claimed continuation. The first unresolved source bridge
is intentionally outside it:

```text
simultaneous degree-99 polynomial pencils
    => constant nonzero Jacobian / Keller source.
```

The boundary classes and the constructed pencils do not imply
`P_x Q_y-P_y Q_x in C*`; interior critical curves remain possible.

## Conditional suffix that survives

The complete section-rank theorem, simultaneous polynomial-pencil existence,
and the generic degree-16 product map survive at the stated admissible marked
cluster scope. The constant-Jacobian/coframe calculation remains the next
separate problem.

## Unnecessary dependencies

No generic-fat-point theorem, virtual-dimension argument, abstract lattice
cutoff, or source/Keller hypothesis is needed for this continuation. The
only imported mathematical data are the reviewed CI-04d boundary ledger and
its section-to-polynomial equivalence, plus the CI-04c fibre rows used in the
polar-support propagation.

## Non-claims

This review does not promote the theorem or construct a Keller pair. It does
not establish that every weighted-tree completion is source-realizable, nor
that arbitrary degenerate center choices are admissible. The author jet
model is a linear-algebra control, not an independent numerical realization
of the degree-99 forms.

## Reopening condition

Reopen only if the source ledger permits a collision/infinitely-near choice
not covered by the finite-coordinate contract, if a non-tree gluing cycle is
introduced, or if an actual source application requires more than the
simultaneous polynomial pencils proved here. The immediate next audit is the
Jacobian equation on this pencil family.

```text
REVIEWED SCOPE: uniform cohomology, restriction/jet rank, marked-center
                admissibility, polar avoidance, simultaneous pencils,
                restoration/descent and degree-16 product map
FIRST BAD BRIDGE: none in scope; pencil => Keller/Jacobian remains open
REPLACEMENT ARGUMENT: none
```
