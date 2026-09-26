# Two-end coefficient matrix for the nonzero-c2 tail

26 September 2026. This is an exact same-array elimination in the selected
`[3,1]`, `delta=1`, `c2!=0`, even-`d>=4` carrier. The bottom recurrence and
the reversed top power rows meet on the same ordinary coefficients. Their
coefficient matrix has invariant factors `1, n*r'`; the resulting polynomial
divisibilities are exactly the already-known `B_n` recurrence. This calculation
does not produce a new obstruction or a full-array verdict.

## Same-array overlap

Use the source packet's unchanged arrays

```text
P=sum a_i(s)t^i, Q=sum b_i(s)t^i, W=Q^h-P^k=sum_(i=0)^w g_i(s)t^i,
p=dh, q=dk, w=d(hk-h-k)+2, D=p+q-2,
A(s,z)=sum a_(p-i)z^i, B(s,z)=sum b_(q-i)z^i,
G(s,z)=sum g_(w-i)z^i.
```

The exact reversed identity is `B^h-A^k=z^D G`, where `D+w=dhk`.
For an ordinary coefficient index `n`, its reversed index is
`m=dhk-n`. Thus, for every `w<n<=dhk`, `0<=m<D` and the top row
`[z^m](B^h-A^k)=0` is precisely the ordinary same-pair row
`[t^n](Q^h-P^k)=0`, i.e. `g_n=0`. This identifies the overlap without
combining coefficients from separate controls. The subsequent elimination
uses that row together with the Jacobian row of this same pair.

For `n>=1`, let `ell_n,j_n,tau_n,R_n` be as in the c2 source packet. The
ordinary power/Jacobian rows on the common variables `(a_n,b_n)` are the
polynomial linear system

```text
M_n * (a_n,b_n)^T = (R_n,tau_n)^T,

M_n = [ -k*a_0^(k-1)       h*b_0^(h-1) ]
      [ -n*b_0'            n*a_0'       ],
R_n = g_n-ell_n,
tau_n = kappa*[n=1]-j_n.
```

In the reversed-tail overlap `n>w`, `g_n=0`, so `R_n=-ell_n`.
The determinant is exactly

```text
det(M_n)=n*(h*b_0^(h-1)*b_0' - k*a_0^(k-1)*a_0')=n*r'.
```

The first Jacobian row gives `kappa=a_0'*b_1-a_1*b_0'` with
`kappa!=0`; hence `gcd(a_0',b_0')=1` in `C[s]`. Since `n` is a nonzero
scalar, the gcd of the four entries of `M_n` is 1. Over the PID `C[s]` the
Smith invariant factors are therefore exactly `1,n*r'`. No leading
coefficient of `a_0` or `b_0` was divided out. In the active branch `r'!=0`
as a polynomial (source packet), so the system has full rank over `C(s)`.
Polynomial solutions still require the Cramer numerators to be divisible by
`r'`; full rank over `C(s)` alone is not enough.

For `n>w` the Cramer conditions are

```text
r'*a_n = -a_0'*ell_n - (h/n)*b_0^(h-1)*tau_n,
r'*b_n = -b_0'*ell_n - (k/n)*a_0^(k-1)*tau_n.
```

They coincide term for term with the source packet's `B_n` after setting
`g_n=0`. For `n<=w`, the same calculation with `R_n=g_n-ell_n` reproduces
its general `B_n`. Consequently the matrix records a precise necessary
integrality condition for the recurrence quotients, but contributes no
condition independent of the bottom recurrence plus the top power row.

## Degree loss and leading-parameter cases

The generic two-variable matrix is used only when both coefficients are
available as unknowns. At `n=p` or `n=q`, substitute the prescribed top
coefficient `a_p=rho^h` or `b_q=rho^k` before solving; these are nonzero
polynomials because `rho=gamma*S^(d/2)` and the selected `S` is nonzero.
For `n>p` set `a_n=0`, and for `n>q` set `b_n=0`; these rows are the
corresponding one-column or zero-column specializations, not invertible
two-variable systems. Once `n>max(p,q)`, both entries vanish and the exact
necessary conditions are `R_n=0` and `tau_n=0`. The reversed zero rows run
through `n=dhk`; beyond that both powers have no coefficient. None of these
degree drops permits replacing the actual leading coefficients by zero.

No localization at `rho`, `a_p`, or `b_q` was used: the determinant and
quotient conditions are polynomial identities in `s`, and the endpoint rows
must be retained by direct substitution. Specializing at roots of the
leading coefficient and then saturating them away would lose possible
coefficient conditions, so it is not part of this computation.

## Relation to the Xi/J identity and conclusion

This is the ordinary-end Sylvester matrix of the power and Jacobian rows; its
determinant `n*r'` is not the reversed Wronskian `Xi` and is not a new Xi
separator. Conversely, the reversed power row used here is just a coefficient
of the exact identity `(R)`. The already-known `Xi-R` relation is obtained by
differentiating `(R)`, while `Xi-J` rewrites the existing delayed Jacobian
identity without division. The present elimination likewise adds no equation
beyond `(R)`, the full Jacobian rows, and the polynomial quotient requirement
they already imply. In particular, it does not contradict the reviewed
finite control through `n=w+1`; no resultant excluding `c2!=0` is obtained.

The remaining gap is to use the other reversed-power rows, later Jacobian
rows, and every literal `H` row to prove a genuinely additional condition on
the same arrays, or to construct a full compatible array. No source admission,
chart transfer, W16, or JC2 conclusion follows.
