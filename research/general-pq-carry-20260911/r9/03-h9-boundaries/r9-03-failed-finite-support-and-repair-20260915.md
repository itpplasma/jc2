# R9-03 failed inference and repair: root lifts need not have finite support

Status: **FAILED INFERENCE RECORDED AND REPAIRED** on the worker branch.

## Failed inference

`r9-03-boundary-termination-theorem-20260915.md` initially said that every transformed complete pair has finite support because a nonzero-root recentering gives finite binomial expansions.

That is false when retained Laurent modes have negative exponent. Under

```
delta=tau^(-a),
t=tau^b(gamma+z),
gamma!=0,
```

a factor `t^{-q}` becomes

```
tau^{-bq}(gamma+z)^{-q},
```

whose Taylor expansion in `z` is infinite. After another valuation substitution, a regular rational coefficient can likewise create an infinite lower Laurent tail. The mission explicitly forbids deleting these negative modes, so literal finite support cannot be used for termination.

This falsifies only the sentence invoking finite support; it does **not** falsify the boundary route.

## Correct state class

After exact recenterings, work in the same class as the reviewed complete source-face theorem:

```
F,G in C(z)((tau^-1))
```

locally at the selected coefficient root, with integer spectral exponents and a **finite upper spectral degree**. Coefficients are rational/formal functions regular at the selected root. Lower spectral degrees may be unbounded.

At a positive-defect exposed vertex `(W,E)`, every lower spectral row `j<W` has coefficient valuation

```
eta_j >= 0
```

when nonzero, because the coefficient is regular at the selected root. Its candidate slope obeys

```
(E-eta_j)/(W-j) <= E/(W-j).                     (1)
```

The same bound, after multiplication by `m` or `n`, holds for the two coordinates.

## Local finiteness above a positive threshold

Let `epsilon>0`. If a lower row can tie the exposed vertex at slope at least `epsilon`, then by (1)

```
W-j <= E/epsilon,
```

hence

```
j >= W-E/epsilon.                               (2)
```

There are only finitely many integer spectral indices in the bounded interval

```
W-E/epsilon <= j < W.
```

Therefore **only finitely many spectral rows can create a break at slope >= epsilon**, even though the exact lower Laurent tail is infinite.

For R9-03 take

```
epsilon=w_c=(L E-1)/(L W-p-1)>0.
```

Thus the set of candidate break slopes at or above the contact slope is finite and has a largest/first attained member. Every negative Laurent tail below the bound (2) is retained but cannot affect this first event.

This is exactly the amount of local finiteness needed in the contact-slope termination proof; literal finite support is unnecessary.

## Preservation under the exact root lift

The recentered map is handled without expanding away information. Each retained negative mode is a rational/formal coefficient regular at `z=0` because `gamma!=0`; its complete series remains part of the pair. The source-face theorem explicitly allows unbounded lower spectral degree. Original polynomial-descent marks are attached to the exact composite rational pullback rather than inferred from truncated Taylor support.

## Repair to the global proof

Replace every use of

> “the transformed pair has finite support, hence finitely many break slopes”

by:

> “the transformed pair has finite upper spectral degree and regular coefficient valuations; for the positive threshold `w_c`, inequality (2) leaves only finitely many rows capable of a break at or above `w_c`, hence the first such break is attained.”

The strict-successor decrease of `EW`, the source ODE, and the contact equality do not use literal finite support and are unchanged.

## Falsifier for the repair

The repair would fail if an exact recentering introduced a pole in the **coefficient variable at the selected nonzero root**, allowing negative coefficient valuation unbounded along lower spectral rows. But every denominator introduced by a retained negative mode is a power of a factor nonzero at the selected `gamma`, so it is a unit in the local coefficient ring. A future recentering is performed only after selecting another nonzero root and repeats the same unit argument.

## Persistence decision

**FOLLOW THROUGH.** The finite-support inference is retracted. Use local finiteness above `w_c` instead, and update the main termination theorem before delivery.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
