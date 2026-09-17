# R25 literature pin: Keller field-intersection bridge

17 September 2026. **LITERATURE-PROVED INPUT / APPLICATION OPEN.**

This note supplies the exact literature prerequisite required by the R25 plan before using the so-called Wang intersection property.

## Primary-source statement actually checked

Masayoshi Miyanishi, Lorenzo Robbiano, and Stuart Sui-Sheng Wang,
**“A brief proof of Jacobian hypothesis implies flatness,”**
*Proceedings of the American Mathematical Society* **109** (1990), no. 2, 327–330,
DOI `10.1090/S0002-9939-1990-1021901-3`.

The paper sets

```text
S = k[x1,...,xn],
R = k[f1,...,fn],
```

under the Jacobian hypothesis. It explicitly records, in characteristic zero, among the consequences of the flatness theorem:

```text
S ∩ k(f1,...,fn) = R.                                (1)
```

The paper cites S. S. Wang, **“A Jacobian criterion for separability,”** *Journal of Algebra* **65** (1980), 453–494, DOI `10.1016/0021-8693(80)90233-1`, pp. 479–481, for this consequence. The 1990 paper itself was checked for the displayed intersection statement; this note does not claim an independent line-by-line reconstruction of the 1980 proof.

For a nonzero constant Jacobian rather than determinant exactly `1`, rescale one target coordinate by the inverse constant. This does not change either target polynomial ring or target function field up to the obvious scalar generator replacement.

Therefore for the JC2 setup

```text
S = C[x,y],
R = C[P,Q],
L = C(P,Q),
J(P,Q) in C*,
```

one may use

```text
C[x,y] ∩ C(P,Q) = C[P,Q].                            (2)
```

## Exact R25 consumer

R24 constructs, in the strongest primitive `(1,2)`, maximal-span squarefree, even-`u` sector, a specific polynomial approximate root

```text
H_+ in C[x,y].                                       (3)
```

Equation (2) converts the remaining algebraization problem into a pure **field-membership** problem:

```text
if H_+ in C(P,Q), then H_+ in C[P,Q].                (4)
```

This is the useful legal-descent bridge. It is stronger and cleaner than trying to prove target-ring membership directly by coefficient manipulation.

## What is not proved

Neither Wang nor the flatness paper implies that this particular `H_+` lies in `C(P,Q)`. Approximate-root status, integrality over `C[P,Q]`, original-plane polynomiality, and common Newton prefix data do not by themselves establish field membership.

Thus the new frontier is exactly

```text
prove or falsify H_+ in C(P,Q).                      (5)
```

For the finite extension `C(P,Q) subset C(x,y)`, (5) should be tested on generic conjugates/off-diagonal points of the generic fibre. If two generic source conjugates have the same `(P,Q)` but different `H_+`, then (5) fails and the resulting divided difference is concrete collision data for the conductor/companion lane. If `H_+` is invariant under every generic conjugate, one may descend it to the target function field and then invoke (2).

No claim is made here that generic-fibre invariance has already been established, nor that ring membership alone completes JC2. The point is to isolate the smallest literature-backed algebraization step needed to turn R24's global approximate root into a legal target-algebra object.