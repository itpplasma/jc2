# Endpoint overlap with the J2 fiber

This sharpens the termination block in `result.md`: the endpoint is not
separate from the second-layer variables in the minimal-degree stratum.

Use the unchanged arrays
`P=t^p sum A_i t^{-i}`, `Q=t^q sum B_i t^{-i}`, and
`W=t^w sum G_i t^{-i}`. In ordinary coefficients
`P=sum a_i t^i`, `Q=sum b_i t^i`, write the retained low Jacobian row as

```text
a0' b1 - a1 b0' = kappa.                         (E0)
```

If `p=2`, then `a0=A2=X` and `a1=A1`. In the `deg(r)=3d` stratum,
`p=2` forces `d=1,h=2`; since `m*=2`, `U2` in (6) is a nonzero constant,
and `deg(T)<=0`. Thus `X=Xstar+U2*T` with scalar `T`, and `X'=Xstar'`.
For every odd `k>=3`, (E0) therefore reads

```text
Xstar' * b1 - A1 * b0' = kappa,                 (E0-p2)
```

where `b1,b0` are the actual lower ordinary coefficients of the same full
`Q` array. This row must be coupled to its later-array termination and
membership constraints; it is not an equation wholly disjoint from layer two.

There is a sharper direct fiber test when `k=3`, hence `q=3` and `w=3`.
Now `b1=B2=Y`, `b0=B3`, and (6) specializes to

```text
X=Xstar+u*T,   Y=Ystar+(3/2)*(beta/alpha)*r*u*T,
u=U2 in C*,    T in C.
```

Substitution in (E0) gives the exact affine scalar discriminator

```text
Xstar' * Ystar - A1 * B3' - kappa
  + (3/2)*(beta/alpha)*u*T*Xstar'*r = 0           (E0-p2-q3)
```

as a polynomial identity in the marked source coordinate `s`. Here `B3=b0`
is itself a lower coefficient not fixed by the J2 parameterization, so this is
a coupled restriction on `T` and the remaining array; conditional on a fixed
completion `B3`, if `Xstar'*r` is nonzero it forces at most one value of `T`.
That value exists only if the quotient of the first line by
`-(3/2)*(beta/alpha)*u*Xstar'*r` is a constant. If `Xstar'=0`, the row
reduces to the parameter-independent test `-A1*B3'=kappa`. This is an exact
endpoint restriction on the J2 affine fiber coupled to a later coefficient,
though not an exclusion: the remaining full R/J/H rows still determine whether
the data extend to finite arrays. The other low endpoint remains
`G3=B3^2-lambda*X^3`, also a full-array termination condition.

For `k>3`, `b1=B_(k-1)` is not `Y=B2`, so the first endpoint row still
contains `X=a0` but does not directly involve the layer-two `Y`; it cannot be
discarded or replaced by the `q=3` specialization. No conclusion is drawn for
those strata. This overlap identifies the exact exceptional discriminator
that a subsequent full-array calculation must test; it does not establish a
polynomial pair, contradiction, or source/cover transfer.
