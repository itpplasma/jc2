# Source-global length comparison: precise block

26 September 2026. Consumer `W16_SCOPE_ASSEMBLY`; scoped continuation of the
principal-cover/gluing capsule. No parent status is promoted.

For the unchanged hypothetical Keller pair, keep
`R=C[P,Q] subset A subset S=C[x,y]`, `J(P,Q)=kappa != 0`, and
`C=Hom_R(A,R)`. Let

```text
delta_P = J(-,Q)/kappa,  delta_Q = J(P,-)/kappa,
J_delta = A delta_P(A) + A delta_Q(A),  T = C/J_delta.
```

The reviewed trace-dual/localization packet places `A subset J_delta subset
C subset S` and makes `T` finite length. The source-global relative complex in
`astra-xhigh-20260926T013522Z/pivot-global-trace-defect/result.md` is a valid
construction from the source inclusion. Its exact sequence is

```text
0 -> J_delta/V -> H^1(Q^bullet) -> T -> 0,
V = delta_P(A) + delta_Q(A)  (C-vector-space sum).
```

It is a surjection onto `T`, not a length identity: `H^1(Q^bullet)` and
`J_delta/V` need not be finite dimensional. The proof uses polynomial
primitives in `S`; it does not produce primitives in `A`, nor an
Euler-characteristic comparison for the finite normalization. In particular
the fact `H^i_dR(S)=0` supplies the displayed construction but no upper bound
or vanishing for `T`.

The specified exact-J controls reject the tempting local vanishing inference.
The invariant finite germ
`F=c^4+4uc`, `G=c^6+6uc^3+6u^2` has `J(F,G)=-48u^2` and local defect length
`1`; the smooth finite germ `(u^3,c)` has defect zero despite ramification.
For the separate source-complex control, the global finite normalization
example has defect length `1`, while its Laurent-cylinder etale open has
volume `1`, regular commuting derivations, and `H^2=0`. Its checker passes
exactly these identities, but the control is not a polynomial-plane Keller
source. Thus these examples falsify local exact-J vanishing and a global
argument using only the listed weaker differential properties; they do not
decide whether the actual source inclusion constrains total `length(T)`.

**Precise block / next falsifier.** Define a coherent complex on the actual
finite normalization whose point-supported cohomology is this particular
`T`, then prove a support-preserving comparison after `A -> S` (with the
needed flatness/base-change hypotheses, or an explicit finite
Euler-characteristic formula). Its resulting length/index equality must
include smooth and quotient points, every actual missing prime, and be
tested on the finite local exact-J control above. Until such an adapter is
proved, do not sum local lower bounds into a global upper bound or transfer
affine-source vanishing to `Y`. This leaves the source-to-normalization
length question open; it asserts no freedom of `T` for the actual Keller
source.
