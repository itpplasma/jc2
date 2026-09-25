# Independent Luna Low review: R2/E2/E3 root cut

**Disposition: PASS, within the stated scope.** For the selected resonant
simple-root profile `q_chart=1,n=3,beta=s`, `h=2,k=3`, even `d=2m>=6`,
marked root `a`, and the same polynomial arrays satisfying the frozen exact
rows, the argument proves

```text
ord_a(A1) >= m+1 or A1=0, and A2(a)=0.
```

This is a necessary condition from `R2,E2,E3`; it is not a full-array
obstruction. I found no omitted valuation case: the prior exact `E2` result
leaves `v>=m` or `A1=0`, and the continuation excludes precisely `v=m`.

## Independent coefficient check

From the frozen parent, the exact rows needed are

```text
R2: 2*B0*B2 + B1^2 - lambda*(3*A0^2*A2 + 3*A0*A1^2) = 0
E2: (w-2)A0'G2-pA0G2' +(w-1)A1'G1-(p-1)A1G1'
     +wA2'G0-(p-2)A2G0' = 2*kappa*B1
E3: sum_(i+j=3)((w-j)Ai'Gj-(p-i)AiGj') = 2*kappa*B2.
```

Using `lambda*A0^3=B0^2`, division of `R2` by `2B0` gives

```text
B2 = (3/2)(B0/A0)A2 + (3/8)(B0/A0^2)A1^2.
```

Both lambda factors cancel exactly. Since `v>=m`, the two summands have
orders at least `m` (the second has order `-m+2v>=m`), so `B2=O(x^m)`.

The frozen first-row formulas give

```text
B1=(3/2)B0*A1/A0,
G1=G0*((m+1)/(2m))*A1/A0 + (eta/sigma)*G0.
```

At `v=m`, write `A1=c1*x^m+...`. Then `G1=g1*x+...`, with
`g1=gamma*(m+1)*c1/(2m*alpha) != 0`, and `ord(B1)=2m`. In `E2`, the
`A0,G2` terms have order at least `2m-1>m`, `A2'G0` has order at least
`m+1`, and the right side has order `2m`. The coefficient of `x^m` is
therefore

```text
((w-1)m-(p-1))*c1*g1 -(p-2)(m+1)*gamma*A2(a)=0.
```

Substituting `p=4m,w=2m+2` makes the first factor
`(2m-1)(m-1)`, and yields
`A2(a)=(m-1)c1^2/(4m*alpha)`, which is nonzero for `m>=3`.

In `E3` at `x=0`, every term vanishes except
`-(p-2)A2(a)G1'(a)`: the `A2'G1` term vanishes because `G1(a)=0`, the
`A1,G2` terms have order at least `m-1>=2`, and the `A0,G3` and `A3,G0`
terms vanish to positive order. Its right side `2*kappa*B2` also vanishes
at `a`, since `B2=O(x^m)`. This contradicts `A2(a)g1 != 0`, excluding
`v=m`.

For `v>=m+1`, the displayed formula gives `ord(G1)>=2`; when `A1=0`, it
gives `G1=(eta/sigma)G0`, again order `m+1>=4`. In `E2`, the terms
involving `A1,G1`, the right side involving `B1`, and the `A0,G2` terms all
have order greater than `m`. The `x^m` coefficient reduces to
`-(p-2)(m+1)gamma*A2(a)=0`, so `A2(a)=0`. These cases cover the full
survivor set.

All estimates use polynomiality only for the nonnegative orders of `A2`,
`G2`, `A3`, and `G3` and their derivatives. The marked coordinate `s`
remains the coordinate in the membership rows; no membership claim is
needed for this local necessary consequence. No verifier is included, and
none is needed to establish this coefficient argument.

## Frozen inputs and provenance

Reviewed only the target result/freeze and its exact frozen parent and prior
E2 source equations/result. The target freeze records base commit
`c8d7a6242c18bb60aed82d528b612e6ab1519f2f`. At review time the checkout
HEAD was `ac1310b2e2f6d70076f243f27e240c25f786c227`; the worktree contained
unrelated changes, so this review is tied to the content hashes below, not
claimed as a clean-tree commit review.
