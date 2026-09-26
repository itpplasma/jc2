# Two later support cuts: exact same-array system

This capsule tests the target-zero rows `n=w+2,w+3` for the selected
`[3,1]`, `delta=1`, `c2!=0`, even `d>=4` branch. It gives their exact
same-array equations, including the endpoint/free-index cases and the complete
membership constraints. I do not obtain a uniform incompatibility or solve the
resulting coefficient system.

Keep all notation and hypotheses of the two parent c2 packets. In particular,
`p=dh`, `q=dk`, `w=d(hk-h-k)+2`, and the one unchanged pair has ordinary
arrays `a_i,b_i,g_i`, endpoint coefficients `a_0,b_0`, and
`r=b_0^h-a_0^k` with `r'!=0`. The exact power and Jacobian arrays are
`Q^h-P^k=W` and `J(P,Q)=kappa`; the full reversed identity is
`B^h-A^k=z^(p+q-2)G`. Every coefficient remains an element of `C[s]`.

## The two cuts

For `n=w+2` and `n=w+3`, `g_n=0`. Define the lower-array quantities without
freezing any coefficient:

```text
ell_n = [t^n](sum_(i=0)^(n-1) b_i*t^i)^h
      - [t^n](sum_(i=0)^(n-1) a_i*t^i)^k,
j_n   = sum_(i=1)^(n-1) ((n-i)*a_i'*b_(n-i)-i*a_i*b_(n-i)'),
tau_n = -j_n,       R_n=-ell_n.
```

The exact power row, Jacobian row, and their elimination are therefore

```text
h*b_0^(h-1)*b_n-k*a_0^(k-1)*a_n = -ell_n,
n*(a_0'*b_n-a_n*b_0') = -j_n,
r'*a_n = -a_0'*ell_n+(h/n)*b_0^(h-1)*j_n,
r'*b_n = -b_0'*ell_n+(k/n)*a_0^(k-1)*j_n.
```

These equations are imposed at each of the two indices, using the same lower
array and hence the same `ell_n,j_n`. They retain both `a_n,b_n` whenever
`n<=p,q`, respectively. If `n>p`, set `a_n=0`; if `n>q`, set `b_n=0`.
No variable is set to zero merely because `n>w`: the zero is the power
coefficient `g_n`, while `a_n,b_n` can still occur in the shared power and
Jacobian rows. Divisibility by `r'` is necessary, not sufficient; the quotients
must equal these actual coefficient variables.

For each of `n=w+2,w+3`, additionally impose the coefficient of
`z^(dhk-n)` in the same reversed identity

```text
B(z)^h-A(z)^k = z^(p+q-2)G(z),
A_i=a_(p-i), B_i=b_(q-i), G_i=g_(w-i).
```

This is the same ordinary power equation written at the opposite end, not an
independent array. In particular, all the higher `a_i,b_i` appearing in this
reversed coefficient are retained, as are every other coefficient equation
of this identity. Likewise impose every coefficient of

```text
A_s*(w*G-z*G_z) - (p*A-z*A_z)*G_s
                                      = h*kappa*z*B^(h-1).
```

Finally impose every literal membership row for both polynomials. Explicitly,
for `F=P` with `N=p` and `F=Q` with `N=q`, and for every `0<=j<=N`, require

```text
H_j^F(u)=sum_(m=j)^N (-1)^(m-j)*binom(m,j)
                         *u^(2*m+j)*f_m(1/u) in C[u].
```

Here all `f_m=a_m` or `b_m` from these exact arrays are used. The degree
projections `deg(f_m)<=N+2m` are consequences only and do not replace these
rows. This spells out the two later support cuts as a constrained coefficient
system; the two recurrence divisibilities alone do not decide it.

## Outcome and boundary

This is a precise surviving-freedom description of the requested cuts, rather
than a proof that their solution set is nonempty: simultaneous polynomial
solvability of the two cuts with all reversed `R`, full `J`, and `H` rows has
not been established. Nor do I have a symbolic incompatibility for arbitrary
admissible `d,h,k`. The finite `d=4` control in the parent support-cut packet
fails at `n=w+2=8` (`[t^8](Q^2-P^3)=2V-3s^2*rho^2 != 0`), so it supplies no
solution to this two-cut system and cannot certify a general exclusion. This
result does not promote W16 or make a universal claim.
