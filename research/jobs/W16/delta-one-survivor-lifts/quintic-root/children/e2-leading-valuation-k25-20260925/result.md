# Quintic-root E2 valuation: the residual (h,k)=(2,5) case

25 September 2026. **Exact same-array narrowing; no full-array verdict.**
In the source-filtered quintic-root branch, coupling the zero-shift power row
R1 to the same-array Jacobian row E2 forces an additional vanishing order
for A1 when (h,k)=(2,5). This addresses one member of the previously
residual k>=2h region. The other k>=2h cases remain open.

## Frozen scope

Use the reviewed q_chart=1,n=3,beta=s carrier and the quintic-root profile
from the parent result: even d>=6, x=s-a, p=dh, q=dk,
`w=d(hk-h-k)+2`, and one unchanged polynomial array A,B,G satisfying
all R/J/H rows and both t-endpoints. The imported leading data and first
correction are

```text
A0=alpha*x^M,       M=5p/2,
B0=beta*x^(5q/2),
G0=c0*x^C,           C=5w/2,
G1=(w*c0/(p*alpha))*x^(C-M)*A1
   -(c0*eta/(3*sigma))*x^(C-4),   alpha*c0*eta*sigma != 0.
```

The last equation is the reviewed E1/ODE correction. All coefficients are
polynomials in the same marked coordinate s (equivalently x for orders at
the marked root). No source transfer or chart change is made.

## New bound for (h,k)=(2,5)

Here p=2d, q=5d, w=3d+2, M=5d, and C=15d/2+5. Since D=7d-2>2,
R1 is a zero-shift power row and gives

```text
B1=(5*beta/(2*alpha))*x^(15d/2)*A1.
```

The same-array E2 equation is

```text
(w-2)*A0'*G2-p*A0*G2'
 +(w-1)*A1'*G1-(p-1)*A1*G1'
 +w*A2'*G0-(p-2)*A2*G0' = 2*kappa*B1.
```

Let v=ord_x(A1), with v=+infinity if A1=0. Assume A1 is nonzero and
v<5d-4. The two terms in G1 then have orders

```text
first:  v+C-M = v+5d/2+5,
second: C-4 = 15d/2+1.
```
The first is strictly smaller, so `ord_x(G1)=v+5d/2+5`. If
`A1=a*x^v+...` and `G1=g*x^(v+5d/2+5)+...`, then the leading coefficient
of the known E2 term
`S=(w-1)A1'*G1-(p-1)A1*G1'` is

```text
a*g*((w-1)*v-(p-1)*(v+5d/2+5))
 = a*g*(d+2)*(v-(5d-5/2)).
```

It is nonzero: v is an integer, whereas 5d-5/2 is not. Hence
`ord_x(S)=2v+5d/2+4`.

The remaining E2 terms cannot cancel S below order 5d-1. Indeed, polynomiality
of G2 gives
`ord((w-2)A0'G2-p*A0G2')>=M-1=5d-1`; polynomiality of A2 gives
`ord(w*A2'G0-(p-2)A2G0')>=C-1> M-1`; and R1 gives
`ord(2*kappa*B1)=15d/2+v > M-1`. Thus E2 is impossible if
`2v+5d/2+4<5d-1`, or `v<5(d-2)/4`. Since v is integral, every full array
in this (h,k) case must satisfy

```text
ord_(s=a)(A1) >= ceil(5(d-2)/4),
```
with A1=0 included by the infinite-order convention. For example, d=6
forces x^5|A1 and d=8 forces x^8|A1. This is new in k>=2h: R2's reviewed
valuation argument gave no A1 order bound there, and the prior G1
polynomiality narrowing has w>p in this pair.

## Scope of the valuation mechanism outside (2,5)

For k>=2h, `w>p`. Also `w<2p` can occur only for (h,k)=(2,5):
`w<2p` is equivalent, for even d>=6, to
`hk-h-k<2h`, or `k(h-1)<3h`. With k>=2h and gcd(h,k)=1 this leaves only
h=2,k=5. For every other admissible k>=2h, w>=2p and hence C>=2M.

In that range, the same E2 valuation test creates no term below M-1:
if v<M-4, the first term of G1 has order C-M+v and S has order at
least C-M+2v-1>=M-1; if v>=M-4, both terms of G1 have order at least
C-4 and S has order at least C+v-5>=M-1. The A0,G2 term has order at
least M-1, the A2,G0 term at least C-1, and the E2 right side has order
`5d/2*(k(h-1)-h)+v >= M`. Thus this particular low-order separation
proves no A1 bound for the remaining k>=2h cases. It does not show E2 is
solvable there or that higher coefficients are compatible.

## First remaining gap and handoff

For (2,5), the new necessary order is compatible with the displayed degree
bounds; it is not a contradiction. R2 and later R rows, E3 onward, every
literal H^P_j,H^Q_j row, and both lowest-t endpoint equations still act on
this same array and are unsolved. For all other k>=2h even the additional
A1 order bound remains open. No full pair, all-degree obstruction, chart
admission, literal C[P,Q] integrality, or JC2 conclusion is claimed.

Independent reviewer: reconstruct the E2 order separation and the
classification `w<2p iff (h,k)=(2,5)` under the stated residual range; then
check that the result is only a necessary same-array narrowing and does not
silently infer full-array inconsistency.
