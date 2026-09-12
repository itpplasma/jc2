# Laurent-invariant literature transfer does not annihilate Kummer characters

## Scope

This audits the proposed transfer from Laurent invariants of mixed-leading-form
Jacobian pairs to the repository's source/Kummer descent problem. The result
is a precise mismatch, not a criticism of the source theorem and not a JC2
result.

Use the source-root action

```text
tau_epsilon(z,t)=(epsilon*z,epsilon^alpha*t),
epsilon^beta=1,
x=z^beta,  w=z^(beta-alpha)t.
```

For a hatted coefficient
`u-hat_j=z^((beta-alpha)j)u_j=sum_r c_(j,r)x^r`, the unscaled coefficient
has the source character `tau(u_j)=epsilon^(alpha*j)u_j`. Likewise

```text
tau(T_(n+k-1))=epsilon^(alpha*(k-1))T_(n+k-1).
```

Thus a Laurent invariant transferred through this normalization sees the
trivial source character (`j=0 mod beta`, or `k=1 mod beta`). This is exactly
the existing source-character ladder and finite-support constraint.

The Kummer action is different:

```text
sigma(Y)=omega*Y,  sigma(x,w)=x,w,
Pi_j(T)=1/N sum_(ell=0)^(N-1) omega^(-j*ell)sigma^ell(T).
```

The source action and Kummer action commute but act on different coordinates.
Therefore source invariance cannot imply `Pi_j(T)=0` for `j!=0`.

## Exact hostile separation

Take

```text
x=z^2,  w=z*t,  tau(z,t)=(-z,-t),
Y^2=x^2+1,  sigma(Y)=-Y,  T=w+Y.
```

Then `tau(T)=T` and `T` has finite Laurent support and affine regularity, but

```text
Pi_1(T)=Y != 0.
```

Hence `T` is not in `C(x,w)` despite source invariance. This is the same
separation recorded by the exact two-ended Kummer-projector replay; it is
retained here because it is the direct falsifier for the literature transfer.

## Boundary

The transfer can become useful only after proving that the literature action
is the same action on the same complete normalized function field and controls
every Kummer projector, including affine divisors and both endpoint fibres.
That identification and global pole control are precisely the remaining G1
premises. No source-character or finite-support theorem alone supplies them.
