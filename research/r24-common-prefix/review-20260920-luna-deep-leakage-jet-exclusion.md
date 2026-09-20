# Luna Max review: deep multiple-root leakage jets

20 September 2026. **PASS WITH SCOPE.** Frozen against
`main@d9835b9596d4b8153b7c2268d9b465900b471323`.

## Frozen inputs

```text
packet 08 note       96cb29809fb57d7242030cc9abc2342b7d762073359f43cc6cb4a2081a186268
packet 08 checker    2066e5a314fa2314c61226dce5e5cb41909e9dcaebd5b0cd85f133e515081767
packet 07 dependency 75fe3dc64dab46198e0d1e1da2fc26379339963d1ffb1f986ba20ab98a5887aa
packet 03 dependency 3ef78a4b44be842cbc0ac28b74fdadb71d87df72a13c6deb2d2e60ff1433b4d7
```

Replay command and output:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r24-common-prefix/check_deep_leakage_jet_exclusion.py

PASS deep leakage jets: ell>=2 image obstruction; representative kernels; sharp zeroth-jet controls
```

## Passed reduced-local argument

For

```text
P0(W,t)=W^(e+1)+W^ell t^m,
0 <= ell < e,
```

the derivative gcd is a unit for `ell=0` and is `W^(ell-1)` for `ell>=1`.
If `P0=R(H)` with `deg R>=2`, then `R'(H)` divides this gcd. For `ell>=1`
this forces `R'(H)=c W^a`; differentiating in `t` gives
`R''(H) H_t=0`, hence `H_t=0`, contradicting the mixed term
`W^ell t^m`. Thus `P0` is indecomposable in the required polynomial sense.

Using the polynomial-centralizer lemma already consumed by packet 07 gives
`ker(D0)=C[P0]`. After legal lower-row target shears, the first nonzero
weighted equation has a pure `t` right side. For `ell>=2`, direct monomial
differentiation gives

```text
D0(C[W,t]) subset W^(ell-1) C[W,t],
```

so that equation has no polynomial solution. Therefore no first leakage jet
with `ell>=2` occurs in this reduced local model. The sharp zeroth-jet family,
its Jacobian identity, and the stated collision-budget equality also replay.

## First unsupported implication and nonclaims

The first unsupported bridge is still

```text
surviving ell=0/1 terminal passports
  => a literal native RNS missing-mode/cokernel obstruction.
```

This packet does not prove the native q3 chain, exclude the surviving
`ell=0,1` passports, address the immersed endpoint or odd-Delta endpoint
resonance, or prove JC2. The finite kernel checks are representative exact
corroboration, not a replacement for the displayed universal polynomial
argument. No polynomial Keller counterexample is constructed.
