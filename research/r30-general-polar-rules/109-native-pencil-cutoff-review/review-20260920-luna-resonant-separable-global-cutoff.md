# Independent Luna review — resonant separable germs and global cutoff

## Frozen input and verdict

Review frozen at `main@f1e7ccbd2e92132dc8afc06e181e60db82c5899d`.

Verdict: **PASS WITH SCOPE**. The separable formal criterion, the mixed and
residue controls, and the source-degree pole/dimension bound are correct under
their stated hypotheses. They do not prove a uniform nonvanishing theorem or
unrestricted JC2.

Frozen SHA256 values:

```text
resonant-separable-and-global-cutoff-20260919.md
  63fa8f2ac4c9dedac14da23718090b920efbe531b9ba580ae0365253b084c514
check_resonant_global_boundary.py
  7d22140cc42cb47f5e422db2eb7b3745129a30f12c53cd5c367daab1ab510361
check_resonant_obstruction_compiler.py
  1c1e227666423a79d7f99444d8d1045fde5701b21c405f84205d36826cbbd266
resonant-terminal-compiler-20260919.md
  57f5c6b560a4ecddd0d54d2a03c8c75dc4b9ba5f0ec1047a52d9953008e2ca4d
109-native-pencil-cutoff-review.md
  c59af017039e6fd2c201f266514d3976c09385671ffa031f51b96bb75ae7f607
```

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/check_resonant_global_boundary.py
```

Runtime: Python 3.14.6, SymPy 1.14.0. The checker returned `PASS exact
controls` with 5 separable-compatible truncations, 9 incompatible exact-row
controls, 1 mixed-term cancellation control, 1 `b=1` formal/polynomial
control, 1 formal-but-nonrational residue control, and 19 projective branch
controls. The checker explicitly limits its conclusion to finite controls.

## Mathematical audit

For `B=v^r+phi(t)`, character decomposition modulo `r` is valid: only the
`v`-character-one part can produce the invariant right side. Its recurrence is
exactly

```text
a_0=A/phi',
a_j=(r/(r*j+1))*(1/phi')*(d a_(j-1)/dt).
```

After the ramified coordinate `z=phi(t)`, this is repeated `d/dz`. Regularity
of every `a_j` forces every Puiseux exponent of `a_0` to be a nonnegative
integer, giving `A/phi' in C[[phi]]`; integration gives the equivalent
condition `S in C[[phi]]`. The monomial criterion `b | (h+1)` together with
`phi in C[[t^b]]` is correct. The mixed example is outside the separable
hypothesis and correctly demonstrates why the separable criterion cannot be
applied to compensating native terms.

The quartic example `B=v^2+t^2+t^4` has the displayed infinity branches and
nonzero residues of `dq`; hence formal local solvability does not imply a
rational primitive. The `B=t+t^2v` pair correctly exhibits rational primitives
whose poles differ by a function of `B`, so terminal regularity is not
polynomial descent.

For the global cutoff, the determinant-one linear change can choose a `y`
chart containing every point of the projective boundary. With

```text
f(sigma,X)=sigma^D*(P(X/sigma,1/sigma)-p), F=f_X,
```

the identities

```text
P_x=sigma^(-(D-1))*F,
eta=-sigma^(D-3)*d sigma/F,
ord_gamma(eta)=(D-2)*n_gamma-1-d_gamma,
E_gamma=max(d_gamma-(D-2)*n_gamma,0)
```

are correct on the normalization, including ramification. `F` is regular at
the selected boundary points, so `d_gamma>=0`; all conjugate branches and
residue-field degrees must be retained. Since `E_gamma<=d_gamma` for `D>=2`
and the degree-`D` curve and degree-`D-1` derivative have no common component,
normalization valuations plus projective Bezout give
`deg_K(E)<=D*(D-1)`. The principal-parts exact sequence then gives
`dim_K H^0(O(E))-1<=deg_K(E)`. The separate `D=1` bound `deg E=1` is also
correct.

The controls agree: coordinate sources have `E=1`, the two-end family has the
predicted `E=m-1` and `0`, and the hyperbola has `E=0` but nonzero simple
residues. Thus `E=0` is not an exactness certificate.

## First unsupported bridge and scope

The first unsupported bridge to JC2 is:

```text
bounded generic-fibre pole/principal-part space
  -> nonzero obstruction for every relevant noncoordinate/RNS source
  -> polynomial nonexistence or legal descent.
```

The note still requires actual normalization/basis and finite-fibre
residue/descent calculations for a given source. The generic smooth,
geometrically integral fibre hypothesis is separate from global submersion;
the no-affine-pole statement for `eta` is used only where that hypothesis is
available. The formal criterion does not classify mixed sources, and none of
these results covers unbounded parameter/source families by finite sampling.
No files other than this review record were edited; no PLAN, graph, ledger, or
frozen status was promoted.
