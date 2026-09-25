# The first support cut is row-compatible

25 September 2026. This continuation isolates the first target-zero ordinary
power row `n=w+1` in the reviewed nonzero-`c2` branch. It derives no general
contradiction. Instead, it gives one scoped finite-array control that passes
the ordinary coefficient rows through `n=w+1`, including all literal
membership rows and the required leading coefficients. The control fails at
the next support row and is not a full pair.

## General first support row

Keep the exact arrays and notation of the frozen parent packet. For `n>=1`,
write

```text
ell_n = [t^n](sum_(i<n)b_i*t^i)^h - [t^n](sum_(i<n)a_i*t^i)^k,
j_n   = sum_(i=1)^(n-1)((n-i)*a_i'*b_(n-i)-i*a_i*b_(n-i)'),
tau_n = kappa*[n=1]-j_n,
R_n   = g_n-ell_n.
```

At the first row beyond the required support, `n=w+1`, one has `g_n=0` and
`R_n=-ell_n`. The same-array power and Jacobian equations, and their
elimination, are therefore

```text
-ell_n = h*b_0^(h-1)*b_n-k*a_0^(k-1)*a_n,
n*(a_0'*b_n-a_n*b_0') = tau_n,
r'*a_n = -a_0'*ell_n-(h/n)*b_0^(h-1)*tau_n,
r'*b_n = -b_0'*ell_n-(k/n)*a_0^(k-1)*tau_n.
```

An index beyond `p` or `q` means the corresponding array entry is zero. These
are exact necessary equations, but the endpoint identities alone do not make
their right sides incompatible with polynomial quotients. The following
specialization shows that this first support cut can be passed along with the
preceding ordinary power/Jacobian rows and every membership row.

## Scoped control through `n=w+1`

Take `d=4`, `h=2`, `k=3`, `a=0`, `b=1`, and `sigma=gamma=1`. Thus
`p=8`, `q=12`, `w=6`, `S=s^3*(s-1)`, and `rho=S^2`. Put

```text
chi = s+s^3*t,       y=s^2*t,
L = chi*(1-y+y^2-y^3+y^4-y^5) = s-s^13*t^6,
c = -3*s^2+2*s+2,
u = -10571456/531441,    v=-45371264/3720087,
A = -s^13+u*s+v,
U = (-2*A+(2/7)*(s+1)*A')/c,
V = U-A'/7,
```

where prime denotes `d/ds`. The chosen `u,v` make the numerator defining `U`
divisible by `c`; exact division gives `deg(U)=11` and `deg(V)=12`. Define
the same pair by

```text
P = L+(A+s^13)*t^6+U*t^7+t^8*rho^2,
Q = L+1+t+(A+s^13)*t^6+V*t^7+t^12*rho^3.
```

These are literal elements of `I`: `L` is a polynomial in `chi,y`, while
`(A+s^13)*t^6`, `U*t^7`, and `V*t^7` are pure terms `t^N f(s)` with
`deg(f)<=2N`; the top terms have `deg(rho^2)=16=2p` and
`deg(rho^3)=24=2q`. Such pure terms lie in `I` since it contains `t,st,s^2t`.
The exact check also verifies every `H_j^P`, `H_j^Q`, and every `H_j^W` at
the actual degree of `W=Q^2-P^3`.

The bottom data are

```text
a_0=s, b_0=s+1, a_1=0, b_1=1,
a_2=...=a_5=b_2=...=b_5=0,
a_6=b_6=A, a_7=U, b_7=V,
a_8=rho^2, b_12=rho^3.
```

They give `kappa=1`, `r=b_0^2-a_0^3=-s^3+s^2+2s+1`, and
`c2=2*a_0*b_0'-3*b_0*a_0'=-s-3 != 0`; `deg(r)=3<=w-1`. Both reviewed
endpoint identities hold.

The coefficient check gives `J[t^0]=1` and `J[t^1]=...=J[t^6]=0`.
The ordinary power/Jacobian recurrence `B_n` holds for `1<=n<=7`. At the
support cut,

```text
ell_7=2*A,       j_7=A',       tau_7=-A',       R_7=-2*A,
g_7=[t^7](Q^2-P^3)=0,
7*(V-U)+A'=0,
c*U=-2*A+(2/7)*(s+1)*A',
c*V=-2*A+(3/7)*s^2*A'.
```

Thus both divisibilities in `B_7` hold on these same arrays, with `a_7=U`
and `b_7=V`. This establishes compatibility of the first zero-support
power/Jacobian row with the preceding ordinary rows in this finite control.

It does not give a full pair. The next required support coefficient is

```text
[t^8](Q^2-P^3) = 2*V-3*s^2*rho^2 != 0,
```

since the last term has degree 18 in `s` while `V` has degree 12. Also
`J[t^7]!=0`; hence `J` is not constant. No all-`d`
contradiction, full-array example, or W16/JC2 conclusion follows.

## Frozen basis and exact check

This is a separate continuation of the c2-nonzero packet. It leaves that
packet and its freeze unchanged. The exact inputs, workspace head, and patch
digest for this continuation are recorded in `freeze.json`. Run
`python3 check_control.py` to verify the finite symbolic control.
