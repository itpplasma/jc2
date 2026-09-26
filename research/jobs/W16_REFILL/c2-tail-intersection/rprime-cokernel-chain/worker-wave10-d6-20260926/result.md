# Same-array first-cut transport at (d=6)

26 September 2026. **Scoped finite control.** The (d=4) first-cut
compatibility extends to one (d=6) array with the same bottom data and the
same squarefree (r'=-3s^2+2s+2). The power/Jacobian recurrence and both
same-(r') cokernel divisibilities hold on that array through (n=w+1=9),
the zero-support coefficient (g_9) vanishes, (J[t^0],\ldots,J[t^8]) are
exactly (1,0,\ldots,0), and every literal (H) row for (P,Q,W) passes.
The control fails at (g_{10}) and (J[t^9]); it is not a full pair or a
uniform transport theorem.

## Exact control

Take (h=2,k=3,d=6,a=0,b=1,\sigma=\gamma=1). Thus

```text
p=12, q=18, w=8, S=s^3(s-1), rho=S^3=s^9(s-1)^3.
chi=s+s^3*t, y=s^2*t, c=r'=-3s^2+2s+2.
```

Define

```text
u=-1844647168/43046721, v=-3313410560/129140163,
A=-s^17+u*s+v,
U=(-2*A+(2/9)*(s+1)*A')/c,
V=(-2*A+(1/3)*s^2*A')/c.
```

Exact division gives polynomials with degrees `deg(U)=15` and `deg(V)=16`;
also `V-U=-A'/9`. Let

```text
L=chi*(1-y+y^2-y^3+y^4-y^5+y^6-y^7)=s-s^17*t^8,
P=L+(A+s^17)*t^8+U*t^9+rho^2*t^12,
Q=L+1+t+(A+s^17)*t^8+V*t^9+rho^3*t^18.
```

These are in (I=\mathbb C[t,st,s^2t,s^3t+s]). The displayed `L` is a
polynomial in `chi,y`. The added coefficient at (t^8) has degree at most
one; the (t^9) coefficients have degrees 15 and 16, within the (2n)
membership bounds; and the top pure terms have degrees 24=`2p` and 36=`2q`.
The exact checker verifies all (H_j^P,H_j^Q), and all (H_j^W) through the
actual degree of (W=Q^2-P^3).

The bottom data remain

```text
a_0=s, b_0=s+1, a_1=0, b_1=1,
a_2=...=a_7=b_2=...=b_7=0,
r=b_0^2-a_0^3=-s^3+s^2+2s+1, c2=-s-3 != 0, r'=c.
```

Here `deg(r)=3<=w-1`. The coefficients at row 8 are `a_8=b_8=A`; at row 9
they are `a_9=U,b_9=V`. With the full lower arrays used in the recurrence,
the exact calculation verifies (B_n) and both displayed (r')-cokernel
forms for every `1<=n<=9`, retaining the roots of `r'` without division as an
unjustified operation. In row 9, `ell_9=2*A`, `j_9=A'`, `tau_9=-A'`, and
`g_9=0`. The formulas for `U,V` are exactly the two quotient conditions at
that row. The relation `V-U=-A'/9` makes `J[t^8]=0`; lower rows give
`J[t^0..t^8]=(1,0,...,0)`.

This is not a full pair: exact expansion gives `deg_t(W)=33`,
`[t^10]W` has degree 16 and leading coefficient `34/9`, and `J[t^9]` has
degree 14 and leading coefficient `80/9`. Thus it only transports the
first zero-support row and the exact Jacobian rows through the required
support degree. It supplies no universal conclusion for even (d\ge4), no
full-array verdict, and no W16/JC2 conclusion.

## Reproduction and provenance

Run `python research/jobs/W16_REFILL/c2-tail-intersection/rprime-cokernel-chain/worker-wave10-d6-20260926/check_d6.py` from the repository root. It performs exact SymPy checks of the divisibilities, the power/Jacobian rows, the support-cut coefficient, and all literal membership rows. The frozen base and patch digest are in `freeze.json`.
