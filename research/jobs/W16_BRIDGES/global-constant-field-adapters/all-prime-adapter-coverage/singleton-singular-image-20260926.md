# Singleton source: the missing image curve must be singular

26 September 2026. **AUTHOR SOURCE-GLOBAL NARROWING; independent review required.**
Consumer: `W16_SCOPE_ASSEMBLY`, singleton branch of
`W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage`.

## Statement

Let `P,Q in C[x,y]` have `J(P,Q)=kappa in C*`, let
`mu=[C(x,y):C(P,Q)]>1`, and let the actual finite normalization
`Y=Spec(A)` have exactly one missing prime `M=Y\X`, with
`X=Spec C[x,y]`. Write

```text
Gamma=pi(M),
e = normal ramification index of M over Gamma,
f = [C(M):C(Gamma)].
```

Then the affine plane curve `Gamma` is singular. Consequently, in every
polynomial target coordinate system its irreducible defining polynomial has
degree at least three.

This is independent of the W16 chart parameters `q,e_chart,beta`.

## Proof

Two already established source-global formulas are used on the **same**
unchanged source.

### 1. Retained-sheet deficit

For every target prime, the polynomial source contains at least one retained
prime over it. For the singleton target image this gives

```text
                       e*f <= mu-1.                       (1)
```

This is the exact strict deficit from
`boundary-prime-count/prime-count-from-extension-degree`.

### 2. Generic target-line Euler formula

For a generic affine target line `ell`, let

```text
C_ell = {(x,y) : a P(x,y)+b Q(x,y)=c}.
```

The global-budget audit gives, in the singleton case,

```text
             chi(C_ell) = mu-e*f*deg(Gamma).              (2)
```

For a nonautomorphic source with nonempty boundary it also proves

```text
                       chi(C_ell) <= 0.                    (3)
```

The equality case `chi(C_ell)=1` would make `C_ell=A1`; by
Abhyankar--Moh and the Keller condition the whole map would be an
automorphism, contradicting the nonempty boundary.

### 3. Smooth image contradiction

Assume `Gamma` is smooth. BGV gives `M~=A1`, and the finite map
`M->Gamma` shows that `Gamma` is a smooth rational affine curve with one
place at infinity; hence `Gamma~=A1`. More concretely, its normalization is
`A1`, and smoothness identifies the curve with its normalization.

By Abhyankar--Moh, a polynomial automorphism of the target straightens the
embedded smooth `A1` curve `Gamma` to an affine line. Replace `(P,Q)`
by this polynomial target automorphism composed with `(P,Q)`. The source,
field degree `mu`, singleton boundary, and the local integers `e,f` are
unchanged, while now

```text
                         deg(Gamma)=1.
```

Applying (2) in this lawful target frame and then (1),

```text
             chi(C_ell)=mu-e*f >= 1.
```

But (3) gives `chi(C_ell)<=0`. Contradiction. Therefore `Gamma` is
singular.

An irreducible affine plane curve of degree one or two over `C` is smooth:
the projective closure of an irreducible conic is nonsingular (a singular
conic is reducible or nonreduced). Hence every polynomial target coordinate
system has `deg(Gamma)>=3`. QED.

## Why this is useful

The difficult singleton branch is no longer supported on an arbitrary target
divisor. Its unique missing image is a **singular rational plane curve** whose
normalization is `A1`. This connects two previously separate high-value
frontiers:

* the singleton finite-free matrix factorization
  `MN=NM=h(P,Q) I_mu`, whose support is exactly `Gamma=(h=0)`;
* the global-budget need for a nontrivial semigroup/conductor lower bound.

When `f=1`, `A/p=C[t]` is the normalization of `C[Gamma]`, so the
matrix-factorization cokernel directly presents the normalization module of a
forced singular rational curve. For `f>1`, the map factors through the
normalization `A1->Gamma` followed by a finite polynomial map
`A1->A1` of degree `f`; the singular target normalization remains
available as an intermediate object.

## Next discriminator

Do not derive another Euler or degree balance. On the forced singular
`Gamma`, relate the conductor ideal of
`C[Gamma] subset C[s]` to either

1. the determinant/adjugate of the singleton matrix factorization, or
2. the BGV local chart at `M` and the generic Keller-pencil branch.

The target is a positive lower bound that survives the integer witness from
the global-budget no-go. A useful first split is `f=1` versus `f>1`:
for `f=1`, the matrix cokernel is the normalization module itself.

## Scope

The proof depends on the author-level generic-line Euler identity and the
retained-sheet theorem at their exact singleton scopes; a fresh independent
review must verify those inputs together before graph promotion. It does not
exclude the singleton branch by itself.
