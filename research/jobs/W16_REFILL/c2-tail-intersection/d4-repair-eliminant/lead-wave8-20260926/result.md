# Two-free-coefficient d=4 eliminant: scoped certificate

**Disposition: exact exclusion of the frozen n<=7 prefix, not the full [3,1] branch.** Let a8,b8 denote the full coefficients of t^8 in P,Q. From the frozen lower arrays (a0=s, b0=s+1, b1=1, a1=...=a5=b2=...=b6=0, a6=A, a7=U, b7=V), direct coefficient extraction gives

```text
g8=[t^8](Q^2-P^3)=2(s+1)b8+2V-3s^2*a8,
J7=[t^7]J(P,Q)=8(b8-a8)+U'.
```

The Jacobian row forces `b8=a8-U'/8`. The power row then requires

```text
c*a8=N,
c=-3s^2+2s+2,
N=(s+1)U'/4-2V.
```

Using the frozen exact constants `u=-10571456/531441`, `v=-45371264/3720087`, `A=-s^13+u*s+v`, `U=(-2A+(2/7)(s+1)A')/c`, `V=U-A'/7`, exact polynomial division gives

```text
rem(N,c) = -43260592/3720087 + (14825792/1240029)*s != 0.
```

Therefore no polynomial a8,b8 solve both equations for this fixed lower prefix. In the original frozen pair, a8 is the full coefficient `rho^2` and b8=0; if introducing a perturbation, the full coefficient is `rho^2+delta_a8`. This resolves the earlier notation concern. It excludes repairs to this prefix even when both coefficients are free.

The result does not vary any earlier coefficients through n=7 and does not show every legal continuation reaches this prefix. A generalization must establish `c | N` for the parameterized n<=7 arrays and then use additional rows or source constraints; the whole branch remains open.

Worker `/root/wave8_lead3_integrality/wave8_d4_repair`; independent Luna reviewer `/root/wave8_lead3_integrality/wave8_d4_independent_review` reconstructed the two row coefficients and exact remainder independently. No broader claim or promotion follows.
