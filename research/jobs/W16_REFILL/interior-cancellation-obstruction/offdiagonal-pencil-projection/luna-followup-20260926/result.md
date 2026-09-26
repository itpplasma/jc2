# Actual-array checkpoint for the off-diagonal pencil

**Result:** source-valid narrowing and precise block; no promotion. 26 September 2026.
Consumer: `W16_SCOPE_ASSEMBLY`.

## Fixed source and coefficient constraints

Keep one unchanged pair `P,Q in C[c,y]` with
`P_c Q_y-P_y Q_c=kappa in C*`, and let `m=deg_y(P)>=1`,
`n=deg_y(Q)>=1`. Write

```
P=sum_(i=0)^m A_i(c)y^i,    Q=sum_(j=0)^n B_j(c)y^j,
 A_m=a, B_n=b.
```

The full, source-valid coefficient system is

```
sum_(i+j=k+1) (j A_i' B_j-i A_i B_j') = kappa*[k=0]
                                      for 0<=k<=m+n-1.
```

In particular its top row gives `n a'b-mab'=0`, hence
`a^n=lambda b^m`. With `d=gcd(m,n)`, `m=d m0`, `n=d n0`, this yields
`a=alpha r^m0`, `b=beta r^n0` for a polynomial `r` and nonzero constants.
Thus the *actual* exceptional set is `Sigma=V(r)`; if `r(c0)=0` has
multiplicity `e`, the leading coefficients vanish there to orders `m0 e`
and `n0 e`. The next row, which retains the actual subleading coefficients,
is

```
(n-1)a' B_(n-1) + n b A_(m-1)'
-m a B_(n-1)' -(m-1)b' A_(m-1) = 0.
```

This is an additional exact restriction on the actual arrays, but it does
not fix either subleading value at a root of `r` and does not determine the
saturated endpoint scheme there.

## What survives from the norm criterion

For the full ordered off-diagonal scheme
`D=V((P(c,s)-P(c,t))/(s-t),(Q(c,s)-Q(c,t))/(s-t))`, the exact Jacobian
makes `s-t` a unit, so diagonal saturation removes no source points.
Over `U=A1\Sigma`, retain every branch of the saturated projective closure:
any infinity branch has both `s,t` escaping with equal positive pole order,
their leading ratio lies in `mu_d\{1}`, and both target coordinates escape
to infinity. In particular all such branches are excluded on `U` if `d=1`.
At `Sigma`, this argument gives no license to discard any endpoint, including
`[1:0:0]`, `[0:1:0]`, `[1:1:0]` or branches where lower actual coefficients
cancel. The complete saturated closure over each root remains necessary.

When the pencil is proper over the whole `A1_c`, the established flatness
gives a finite free algebra `B` over `C[c]`. If nonempty, its rank is a
positive even integer, so every fibre is nonempty; its separation norm is
then a nonzero constant. Therefore properness and constant norm cannot
produce an empty fibre. The degree-drop control in the Astra result has
constant norm while failing properness exactly over `Sigma`; it correctly
rules out using a scalar constant-norm observation to skip those endpoints.
Even a proof of properness still needs an independent proof that `D` is
empty (or one genuinely empty fibre, which under properness forces rank
zero) before invoking the same-source injective-line consumer.

## Exact next falsifier and status

The immediate falsifier is a proposed implication from the top coefficient
identity, generic properness/norm, or finite collision search to `D=empty`.
None controls the saturated endpoints over `V(r)` or the positive-rank
proper case. Next, for the same actual pair, use the displayed full
coefficient system to constrain every endpoint over each root of `r`,
including simultaneous source/target-infinity escape and every
root-of-unity branch; then prove the generic separation determinant has
rank zero or produce a genuine empty fibre. Test any claimed shortcut
against the constant-norm degree-drop control. No alternate source,
covering field, or `q=1` to `q>1` transfer is used. The empty-fibre producer
remains blocked.
