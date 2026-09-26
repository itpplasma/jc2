# Quintic-root: later Jacobian rows do not close the pre-shift prefix

25 September 2026. **Scoped no-go for an E-row-only obstruction.** This
continuation uses the Luna-reviewed R2/A1 valuation bounds and keeps the
source-filtered scope: selected `q_chart=1,n=3,beta=s` carrier, even
`d>=6`, coprime `h,k>=2`, and one marked coordinate `x=s-a`.

## Exact prefix control

Keep the frozen leading coefficients and write

```text
A0=alpha*x^(5p/2), B0=beta*x^(5q/2), G0=c0*x^(5w/2),
Z=-eta/(3*sigma*x^4),  eta!=0,
p=dh, q=dk, w=d(hk-h-k)+2, D=d(h+k)-2.
```

For the rows before the shifted power difference first reaches `G`, set
`A_i=B_i=0` for every `i>=1`, and take

```text
G1=-(c0*eta/(3*sigma))*x^(5w/2-4),  G_j=0 for j>=2.
```

This is a row-local assignment, not a full `W=Q^h-lambda*P^k` array.
It is exact for the following equations:

* `R_0` holds by the leading relation, and every `R_m` with `1<=m<D`
  holds because `A` and `B` are constant in `z`.
* `E_0=0`. The displayed `G_1` has `G_1/G_0=Z`, so the frozen `E_1`
  equation holds with the same nonzero `kappa` as the ODE normalization.
  For every `m>=2`, both sides of `E_m` vanish: the only nonzero
  coefficient pairs on the left have `i+j<=1`, while `B^(h-1)` is
  constant in `z`.
* The formal first-row combinations are
  `U_P=-p*A_0`, `U_Q=-q*B_0`, and
  `U_W=s^2*G_1-w*G_0`. They obey the exact first-row compatibility
  `A_0*U_W-(w/p)*G_0*U_P=s^2*A_0*G_0*Z`. Their degree bounds hold:
  `deg(U_P)=5p/2<=3p-1`, `deg(U_Q)=5q/2<=3q-1`, and
  `deg(U_W)<=5w/2<=3w-1`. Here `p,q>=12`, `w>=8`, and
  `5w/2-4>=0`, so all displayed coefficients are polynomials. Since
  `R_D` fails below, this checks only the formal first-row degree test; it
  does not establish membership of an actual derived `W`.

Consequently the reviewed R2 conditions create no contradiction in these
rows. For `k<h`, both the reviewed R1 divisibility and the R2 bound
`x^ceil(5p/4)|A_1` are met by `A_1=0`. For `h<k<2h`, the reviewed R2
bound `x^ceil(5d(2h-k)/4)|A_1` is also met. For `k>=2h`, this note makes
no R2 order claim; `A_1=0` is only the chosen row-local assignment.

## First unresolved rows

The assignment is not a full coefficient array. At `m=D`, its power
difference has coefficient zero, while the shifted right side requires
`G_0!=0`; thus `R_D` fails. The later shifted rows must derive every `G_j`
from the same `A,B`. All remaining literal `H^P_j,H^Q_j` rows and both
lowest-`t` endpoint equations also remain mandatory and untested. This is
therefore a precise no-go for obtaining an obstruction from E2 or any later
Jacobian row without using the shifted power rows and the remaining
membership system; it is not a compatible polynomial-pair witness.

The arbitrary-fixed-jet hostile control in the reviewed ODE split remains
only a warning about finite prefixes; it is not used as a source pair or
as evidence for `kappa!=0`. No full-array existence or nonexistence, source
admission, chart transfer, target-integrality, or JC2 conclusion follows.

## Provenance

The exact base commit and hashes of the parent result/review, reviewed R2
child/review, active queue, project instructions, and hostile-control
reference are recorded in `freeze.json`. The row checks above are symbolic;
no numerical search or verifier is needed.
