# Coherent realization of the trace-generation defect and base-change block

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. This advances the assigned
test by constructing a coherent complex on the actual finite normalization and
checking its restriction to the reviewed actual source open. It uses the
premise of `W16_SOURCE_OPEN_IDEAL_COMMON_DENOMINATOR`: for this same
hypothetical Keller source with nonempty complete boundary,
`X=Spec(S)` is open in `Y=Spec(A)`. This open-immersion premise is an input,
not an inference from `A subset S`; see
`research/jobs/W16/normalization-exact-j-defect/source-open-ideal-20260925/result.md`.
All actual boundary primes and source membership conditions remain in force.

## A coherent complex on the actual normalization

Write `Y=Spec(A)`, `X=Spec(S) subset Y`, `R=C[P,Q]`, and
`C=Hom_R(A,R)`. The open embedding is the cited source-open premise. Keep
the same polynomial derivations `delta_P=J(-,Q)/kappa` and
`delta_Q=J(P,-)/kappa`, and put

```text
J_delta = A delta_P(A) + A delta_Q(A),     T=C/J_delta.
```

The reviewed trace-dual and localization results give coherent finite
`A`-modules `J_delta subset C`, with finite-length cokernel `T`. Thus the
two-term coherent complex on `Y`

```text
K^0 = ~J_delta  --inclusion-->  K^1 = ~C
```

has `H^0(K)=0`, `H^1(K)=~T`, and no other cohomology. This is an intrinsic
realization of the specific point-supported quotient, accounting for all
smooth and quotient points where its stalk is nonzero. On affine `Y`, its coherent
Euler-class identity is `[C]-[J_delta]=[T]` in `G_0(A)`; this identity alone
does not evaluate the finite length on the right.

## Restriction to the reviewed source open

The cited source-open result proves that `j:X=Spec(S) -> Y=Spec(A)` is an
open immersion for the actual carrier, with complete boundary `D=Y minus X` and
local identifications `A_(g_alpha)=S_(g_alpha)` on its finite principal
cover. Thus `A -> S` is flat. The reviewed trace-dual and localization results
place the finite-length support of `T` on `D`, so `T tensor_A S=0`. Flat base
change then gives

```text
H^i(K tensor_A S) = H^i(K) tensor_A S = 0     for every i.
```

This comparison is support-erasing and supplies no
length identity or upper bound for `T`. The class identity in `G_0(A)` also
has no numerical Euler characteristic here: `C` and `J_delta` are rank-one
modules, so their ordinary vector-space dimensions are not finite. The map
to `G_0(S)` sends `[T]` to zero and loses the boundary contribution.

## Local exact-J controls

At a smooth ramification point, use the finite germ `(p,q)=(u^e,c)` in
`B=C[[u,c]]`. Its Jacobian is `e u^(e-1)`. The trace dual (codifferent) is
`C_B=u^(-(e-1))B`; the inverse-J derivation
`delta_p(u)=1/(e u^(e-1))` places this generator in
`B delta_p(B)+B delta_q(B)`. Hence `J_delta=C_B` and the local defect is zero
for every `e>=1`, including the unramified case. This is consistent with the
complex: it has no point-supported cohomology at these smooth controls.

At the scalar quotient control

```text
B=C[[u,c]],  mu_2:(u,c)->(-u,-c),
p=c^4+4uc,   q=c^6+6uc^3+6u^2,
J_(u,c)(p,q)=-48u^2,
```

the common zero is isolated, so the germ is finite. Its invariant quotient
`A_0=B^(mu_2)` has trace dual represented by invariant two-forms. Brackets of
the invariant generators `a=u^2,b=uc,d=c^2` with `p,q` generate exactly
`(a,b,d)` in that canonical module, yielding
`T_0 ~= A_0/(a,b,d)` and `length(T_0)=1`. Thus the coherent complex has
nonzero point cohomology at this quotient point, while its restriction to the
punctured local smooth locus is exact. This is consistent with the source-open
comparison: the point is in the deleted boundary, so restriction removes its
class. Neither local germ is asserted to be an actual global polynomial
Keller source.

## Outcome

**Precise block.** The desired coherent complex and flat source-open
restriction are available under the cited actual-source premise. Restriction
kills all point-supported cohomology, so it is not support-preserving and
gives no finite numerical index. The quotient and smooth controls show the
local defect can be positive or zero under exact-J finiteness, so there is no
universal local length equality to insert. An additional source-global
adapter is still needed to relate `[T]` in `G_0(A)` to a finite numerical
index while retaining support at every actual boundary point. No conclusion
about the actual source's total `length(T)` is made.
