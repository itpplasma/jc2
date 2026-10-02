# Reusable delta: the all-odd one-cusp parity filter

2 October 2026. This is a scoped application of the independently reviewed
odd-orbit parity theorem OP to the ROW8C one-cusp carrier. It adds no source
admission theorem and does not promote the degree-seven classification.

## Exact source predicate and retained data

Let `F=(P,Q)` be an actual plane Keller map in the claimed carrier. Keep its
complete reduced nonproper divisor `D`, `U=A^2\D`, the original labelled
generic fibre `Omega=F^{-1}(b)`, and the single inherited G18 based frame. Do
not fill punctures or identify components, source primes, or sheet labels.
In particular, retain inactive punctures and vertical lassos, kernel winding
in `pi_1(U,b)`, shared image components and their distinct source-prime marks,
and residue degree `f` even when `f>1`.

At a selected target point, impose the exact local predicate required by OP:
the *full local ramified target divisor* is one isolated cusp with link
`T(2,n)`, where `n>=3` is odd. There is no additional active local branch
through that point. Let `O` be an actual connected orbit of the local cusp
group in `Omega`, transported using the inherited based frame, and suppose
`N=|O|` is odd. `N` is this local orbit degree, not the global field degree.
No `f=1` condition is added. No cycle-type condition is imposed on either
positive meridian or their product. The full set `Omega` and all its marks
remain present; `O` is only the actual local orbit on which the local theorem
is evaluated.

## Degree-independent implication

Write the local meridians as `a,b`, set `k=(n-1)/2`, `c=ab`,
`x=c^k a`, and `h=c^n=x^2`. On the central `h`-blocks of `O`, denote the
induced permutations by `a0,c0,x0`. The reviewed theorem gives

```text
Delta(O) := z(x0)+1-z(a0)-z(c0)
          = dim_F2 H1(M;F2)
          = 2g+r-1,
```

where `M` uses the actual meridian-power fillings, `g` is the filled
Seifert-base genus, and `r=|Fix(x0)|` is positive and odd. The actual
plane-Keller-normalizer link has finite cyclic homology, so its mod-two
dimension is at most one. Since `Delta(O)` is a nonnegative even integer,
every source orbit satisfying the predicate must have

```text
Delta(O)=0,       g=0,       r=1.
```

This is a genuine all-odd-degree source obstruction: any candidate local
action with `Delta(O)>0` is impossible for every odd `n` and odd local orbit
degree `N` in this exact carrier. It covers arbitrary meridian and product
cycle types; it uses source-link geometry and actual fillings, not a larger
permutation census.

## Boundary of the delta

The conclusion is only the necessary zero-defect condition. It does not rule
out `Delta(O)=0`, construct an actual source, or constrain even local orbit
degrees. It says nothing for a different cusp type, multiple cusps, or any
extra active local branch. If the intended one-cusp predicate allows such
types, this delta applies only to its isolated odd `T(2,n)` subfamily.

This argument leaves the global `D`, `Omega`, and G18 frame intact. The
central-block quotient is internal to OP's local homology calculation; it
does not kill a global monodromy-kernel element, identify a shared component,
or supply a full-complement word for a tube. The finite cyclic link condition
does not imply a tube class, source lift, marked braid, full-source
transitivity, or an independent upper bound on connector cost. In particular,
the reviewed seven-sheet `(3)(3)(1)` theorem remains confined to its exact
degree/type class and is not used to extend this delta.

## First producer still needed for ROW8C_TOPO_SCOPE

The first missing producer is the independently prescribed actual component
tube in the retained `U` and G18 frame: its endpoint-relative class (or a
verified endpoint-relative isotopy), its lift on every label required by the
consumer, and its complete marked-divisor braid/van-Kampen trace. That
producer must keep inactive punctures, vertical lassos, shared components,
prime-cycle marks, and kernel winding. After it exists, the full-`Omega`
consumer still needs source transitivity and an independent support/index
upper budget before L4 can yield an orbit-cost contradiction. The reviewed
L4 implication is conditional on those inputs and does not provide them.

The exact dependency is geometry-path.md §D: compactification and full
labelled source cover -> prescribed tube and relative isotopy -> complete
braid/groupoid inclusions -> `H0` and actual tube factors -> full-source
generation/transitivity plus independent index budget -> orbit-cost
contradiction.

## Reviewed inputs

- `research/connector-20260924/odd-cycle-cusp-obstruction/odd-orbit-parity.md`
  and `review-odd-orbit-luna-max/review.md` (independent pass with scope).
- `research/coord-20260924/row8c-connector-orbit-join/degree7-classification/`
  and `review-luna-max/review.md` (degree seven, type `(3)(3)(1)` only).
- `research/coord-20260924/queue/connector/tube-class/result.md` and
  `research/coord-20260924/queue/row8c/actual-tube-class-producer/review-luna/review.md`
  (actual tube class and full marked trace remain unspecified).
- `research/coord-20260926/proof-paths/geometry-path.md`, §D.
