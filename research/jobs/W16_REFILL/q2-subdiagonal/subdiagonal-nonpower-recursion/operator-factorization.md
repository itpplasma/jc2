# Operator factorization for the subdiagonal correction

This note records a consequence of the exact row in `result.md`. It keeps the
same conditional scope: pure `q=2,e=1,beta=w^2`, `0<R<d`, `gcd(d,R)>=3`,
and `Z=0`. It does not make an admission or JC2 claim.

Put `S=W-(h/k)T`, `lambda=rho'/rho`, and
`L(f)=d f'+2 lambda f`. The exact next Jacobian row is

```text
L(S) = -(k-h)/h * (d U U' + lambda U^2).
```

Since `L(U^2)=2(d U U'+lambda U^2)`, this factors as

```text
L(S + (k-h)/(2h) U^2)=0.
```

For nonzero rational `H`, the homogeneous equation `L(H)=0` has precisely
`H=c rho^(-2/d)`: indeed `(H^d rho^2)'=0`. Therefore every rational
correction pair must satisfy

```text
W-(h/k)T = -(k-h)/(2h) U^2 + c rho^(-2/d).
```

The homogeneous term is rational only if `d | 2 m_i` for every multiplicity
`m_i` in `rho`. Because `0<R<d`, if `d` is odd this is impossible. If `d`
is even, it forces every `m_i` to be `d/2`; the strict degree bound then
forces `R=d/2` and exactly one root, and this is compatible with
`gcd(d,R)>=3` precisely when `d/2>=3`. Thus outside this one multiplicity
stratum the constant `c` must be zero.

This is an exact reduction of the two-variable differential module to one
affine relation; it does not settle its intersection with the full weight
membership spaces. In particular, polynomial lift bounds on `W,T` and the
whole-weight conditions on `C,D` still have to be imposed simultaneously.
The remaining task is an algebraic membership problem for the displayed
right-hand side (with the stated exceptional homogeneous term), not another
independent differential equation. Neither existence nor emptiness for
nonzero `U` is established here.
