# Exact top-row syzygy for finite Laurent brackets

26 September 2026. Reusable necessary condition in the native B2 chart.

For finite Laurent expansions `F=sum_(i<=m) q^i f_i(w)` and
`G=sum_(j<=n) q^j g_j(w)` with nonzero endpoint coefficients, the unique
coefficient at `q^(m+n+1)` is

```text
m*f_m*g'_n - n*f'_m*g_n.
```
If `m+n+1!=0`, a constant bracket forces this to vanish. When `m,n!=0`,
dividing in `C(w)` gives `(g_n^m/f_m^n)'=0`, hence
`g_n^m=C*f_m^n` for some `C in C*`. If `m=0,n!=0`, then `f_0` must be
constant; if `n=0,m!=0`, then `g_0` must be constant. The exception
`m+n+1=0` is the constant bracket row and equals the bracket constant
instead of zero. Native divisibility of every Laurent coefficient remains
a separate requirement.

This is an endpoint syzygy only. It does not exclude an unspecified family;
its next use is to impose the actual native divisibility/profile constraints
of a proposed candidate before analyzing interior rows.

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.
