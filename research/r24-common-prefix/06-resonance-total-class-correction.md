# R24/R27 packet 06 — total-residual correction and literal-native falsifier

18 September 2026. **AUTHOR-PROOF + EXACT-CONTROL.** JC2 remains OPEN.

## Claim tested

Packet 05 correctly proves the difference formula
[
\delta E_n(\omega)=\frac{h(\omega)}n\left((E_{n-1}/g)'\right)(\omega)
]
when a row-n change repairs the preceding defect at a simple degenerate common critical point. The proposed unconditional inference that a nonzero right-hand side is itself an obstruction is false: it is only the change of the next residual.

The correct total class is
[
\Theta_n(\omega)=E_n(\omega)+\frac{h(\omega)}n\left((E_{n-1}/g)'\right)(\omega).
]

## Literal native falsifier

Put
[
z=x^2y,quad H=y^2(z-1),quad P=H^2+2x,
]
and
[
Q_+=H^5+H^4+x(5H^3+4H^2)+x^2(4+15H/2).
]
This is inside the literal ((u,v;r,s)=(2,3;2,5)) rectangles and
[
J(P,Q_+)=15z(3z-2).
]

Let
[
S=x^4H=x^6y^3-x^4y^2,qquad Q_-=Q_+-S.
]
This remains in the same Q rectangle. In the terminal chart
[
x=tz,quad y=t^{-2}z^{-1},quad z=1+t^4W
]
both pairs have
[
A=W^2, B=W^5+W^4, g=W, a=2, b=5W^3+4W^2, h_1=1,
]
and (operatorname{Wr}(a,b)(0)=0).

For (Q_-), direct expansion of the exact transformed Jacobian defect gives
[
E_0=E_1=E_2=0,quad E_3=8W^2,quad E_4=-2,quad E_5=0.
]
Adding (S) is a row-4 repair with
[
\delta E_3=-8W^2.
]
Thus (n=4), (ho=((8W^2/W)')_{W=0}=8), and packet 05's valid difference identity gives
[
\delta E_4(0)=8/4=2.
]
Hence
[
\Theta_4(0)=-2+2=0.
]
The repair solves both rows. Therefore the unconditional "nonzero increment implies next obstruction" inference is refuted in literal native data.

## Scope

This does not affect packet 05's particular packet-04 row-11 application, where the old next residual is zero, nor the independent fixed-rectangle row-11 theorem. It changes the universal consumer: one must prove a nonzero TOTAL class, not merely a nonzero increment.

Checker: `check_resonance_total_class.py`.
