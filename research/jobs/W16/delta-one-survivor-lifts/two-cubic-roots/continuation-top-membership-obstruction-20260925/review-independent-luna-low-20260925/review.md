# Independent review: two-cubic top membership obstruction

**Disposition: PASS WITH SCOPE.** Both claimed highest literal membership rows fail uniformly in the stated characteristic-zero family with `A2=0`. This is an obstruction to that family and to the stated top-cap-compatible `A2=0` extension described below. It is not a result for arbitrary/nonzero `A2`, for `R_(D+2)`, or for the full coefficient array.

## Freeze and reproduction

- The frozen base `725ef601136afdfaea48d952acb33f8f2c8a91b4` resolves exactly.
- Every input and artifact hash in the target `freeze.json` matches. In particular, the source family result, source freeze, and its independent review match their recorded SHA-256 values.
- `candidate.patch` has the frozen worktree patch digest.
- Replayed `verify_top_membership.py`; it passes and returns the recorded sample coefficients `-28` and `-70`.

## Row reconstruction and degree criterion

From the frozen literal convention, put `j=p-2`. Only `ell=p-2,p-1,p` contribute. Their signs, binomial coefficients, and exponents give

```text
H^P_(p-2)(u) = u^(3p-6) A2(1/u)
                -(p-1)u^(3p-4) A1(1/u)
                +p(p-1)/2*u^(3p-2) A0(1/u).
```

The same substitution at `j=q-2` gives the displayed `Q` row with `B2,B1,B0` and `q` in place of `p`. Defining

```text
K_P=s^4*A2-(p-1)s^2*A1+p(p-1)/2*A0,
K_Q=s^4*B2-(q-1)s^2*B1+q(q-1)/2*B0,
```

indeed yields `H^P_(p-2)=u^(3p-2)K_P(1/u)` and its `Q` analogue. Since each `K` is an ordinary polynomial, it has no negative powers after this substitution exactly when `deg K_P<=3p-2` (respectively `deg K_Q<=3q-2`); this includes the zero polynomial. Thus the iff degree tests in the packet are correct.

## Leading terms for the family

Here `R=(s-a)^3(s-b)^3` is monic of degree 6, `p=4n`, and `q=10n`. The chosen `M` and monic `H` give `deg A1=2M+(12n-2-2M)=12n-2=3p-2` and `lc(A1)=p*alpha`; also `deg A0=12n=3p` and `lc(A0)=alpha`. With `A2=0`, the degree-`3p` coefficient in `K_P` is

```text
-(p-1)p*alpha + p(p-1)/2*alpha = -p(p-1)alpha/2,
```

which is nonzero for integer `n>=2` and `alpha!=0`.

For `Q`, the displayed formulas give `deg B1=18n+(12n-2)=30n-2=3q-2` and
`lc(B1)=(5/2)(beta/alpha)*p*alpha=q*beta`. They give `deg B2=6n+2(12n-2)=30n-4=3q-4`, and, using `lambda*alpha^5=beta^2`,

```text
lc(B2)=(15/8)(lambda*alpha^3/beta)*(p*alpha)^2=30*n^2*beta.
```

Since `B0=beta*R^(5n)`, it has degree `3q` and leading coefficient `beta`. Therefore the degree-`3q` coefficient of `K_Q` is

```text
30*n^2*beta -(q-1)q*beta + q(q-1)/2*beta
= -5*n*(4*n-1)*beta,
```

also nonzero. Each `K` has degree exactly the forbidden cap plus two. Equivalently, these are the nonzero `u^(-2)` coefficients in the two rows. No lower coefficients, root locations, or `H(a)H(b)` affect this calculation; those assumptions remain compatible with the stated family and are not needed for this obstruction.

The packet’s broader sentence is also valid under its explicit qualification: for any top-cap-compatible first layer with this `A0`, `A2=0`, the `R1`-determined `B1`, and the displayed `R2`-compatible `B2` formula, the cap forces `deg A1=3p-2` and `lc A1=p*alpha`. The displayed formulas then force the same `B1,B2` leading coefficients, so the same two obstructions follow independently of the lower coefficients of `A1`.

## Scope boundary

A nonzero `A2` contributes `s^4 A2` to `K_P` and can change its top coefficient; this review makes no obstruction claim for such coupled choices. The calculation tests only `H^P_(p-2)` and `H^Q_(q-2)` on the stated array. It does not test `R_(D+2)`, any later membership or power/Jacobian rows, chart admission, source transfer, or full-array survival, and implies no W16 or JC2 conclusion.
