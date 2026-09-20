# TR-Keller packet 04 — audit of the proposed both-polar leading-form exclusion

20 September 2026. **AUTHOR-AUDIT / REFUTED CLOSER.**
Base synchronized to `main@b00c894a5bbf99e1d98e983bec8326585ccf8b27`.

This packet audits the proposed theorem that a missing Keller valuation cannot
have both source coordinates polar. The conclusion remains OPEN. The proposed
proof fails at the passage from vanishing of the highest weighted Jacobian
layer to a pole of the full Jacobian.

PARENT: 3, native endgame.
CONSUMER: prevent reuse of a false leading-layer implication in the both-polar lane.

## 1. Setup

Let
[
J(P,Q)=kappainmathbf C^	imes
]
and let a divisorial valuation satisfy
[
v(x)=-a<0,qquad v(y)=-b<0,qquad a,b>0.
]
Give source monomials positive weight
[
deg_{a,b}(x^iy^j)=ai+bj.
]
Write
[
d=deg_{a,b}P,qquad e=deg_{a,b}Q
]
and let (P_d,Q_e) be the highest weighted pieces.

If the valuation has a torus residue direction
[
x=t^{-a}X,qquad y=t^{-b}Y,qquad X(0)=X_0
e0,quad Y(0)=Y_0
e0
]
and (P,Q) are regular at the valuation, then the coefficient of the
first possible pole must vanish:
[
P_d(X_0,Y_0)=0,qquad Q_e(X_0,Y_0)=0.
]
This is the safe content of the first step. One must not identify the full
valuation of (P) with the valuation of (P_d) after this cancellation;
lower weighted pieces and higher coefficients of (X(t),Y(t)) can interact
at subsequent orders.

## 2. Correct weighted Jacobian bookkeeping

Both products in the Jacobian of the two highest pieces have the SAME
weighted degree
[
(d-a)+(e-b)=d+e-a-b.
]
The expression (d+e-min(a,b)) is incorrect.

Because the full Jacobian is the nonzero constant (kappa), every positive
weighted layer of (J(P,Q)) vanishes. Hence if (d+e>a+b),
[
J(P_d,Q_e)=0.
]

If (d+e=a+b), then (J(P_d,Q_e)) has weight zero and is therefore a
constant. At the common torus zero, weighted Euler gives
[
aX_0(P_d)_x+bY_0(P_d)_y=dP_d(X_0,Y_0)=0,
]
and similarly for (Q_e). Thus the two gradients are both orthogonal to
the same nonzero vector ((aX_0,bY_0)), so their determinant vanishes at
that point. Therefore the constant is zero:
[
J(P_d,Q_e)=0.
]

Thus the valid leading conclusion is the familiar one:
[
oxed{J(P_d,Q_e)=0.}
]
In characteristic zero this gives algebraic dependence of the highest
weighted forms, and under the usual primitive homogeneous reduction they
are common powers of one homogeneous polynomial. This is a reduction, not
a contradiction.

## 3. Fatal step: lower weighted layers can restore valuation zero

The rejected argument claims that once
[
J(P_d,Q_e)=0,
]
the first nonzero term of the full Jacobian must have negative valuation,
so the full Jacobian has a pole. This is false.

Use the exact both-polar survivor chart already present in the repository:
[
x=z^{-2},qquad y=z^{-3}+z+z^6w.
]
Define original source polynomials
[
H=y^2-x^3-2x,qquad W=yH^2.
]
Their exact expansions begin
[
H=z^2+2z^3w+2z^7w+z^{12}w^2,
]
so
[
v(H)=2,qquad v(W)=v(y)+2v(H)=-3+4=1.
]
Thus BOTH (H) and (W) are regular at this both-polar valuation.

For weights ((a,b)=(2,3)),
[
H_{m top}=y^2-x^3,
]
and
[
W_{m top}=y(y^2-x^3)^2.
]
They vanish at the torus direction ((X_0,Y_0)=(1,1)), and
[
J(H_{m top},W_{m top})=0.
]

Nevertheless the FULL Jacobian is
[
oxed{
J(H,W)=-(3x^2+2)H^2.
}
]
After substitution,
[
J(H,W)=-3-12wz-12w^2z^2+O(z^4),
]
so
[
oxed{v(J(H,W))=0.}
]

Therefore the proposed implication
[
	ext{common vanishing highest forms and }J(P_d,Q_e)=0
Longrightarrow
v(J(P,Q))<0
]
is false even when BOTH source polynomials are regular at the same
both-polar valuation and their highest forms vanish on the actual torus
direction.

The control is not Keller because (J(H,W)) is not globally constant.
That distinction is exactly the point: a valid both-polar exclusion must
use the GLOBAL identity (J(P,Q)=kappa), or an equivalent full
cancellation-chain constraint, not merely the local valuation of the
Jacobian.

## 4. Consequence for the frontier

The proposed theorem "no both-polar missing prime" is NOT proved.

What survives is only:

1. regularity at a both-polar valuation forces cancellation of the highest
   source-weight pieces on the residue direction;
2. the highest weighted Jacobian layer vanishes;
3. hence the highest forms are algebraically dependent/common-power at the
   standard homogeneous scope.

Those facts are already compatible with the repository's proper-power/RNS
frontier. The open problem is the entire lower-layer cancellation chain down
to the constant Jacobian layer.

The existing low-index coprime-pole theorem remains valid at its own scope:
for an actual Keller root chart with coprime pole orders (m,n),
[
elemin(m,n)
]
is excluded by a global monic-key producer. It does NOT exclude all
both-polar valuations.

## 5. Evidence

The companion checker verifies symbolically:
[
J(H,W)=-(3x^2+2)H^2,
]
[
J(H_{m top},W_{m top})=0,
]
and the substituted Jacobian has nonzero constant coefficient (-3).

**Verdict:** proposed Target-B proof rejected; leading common-power reduction
retained; full both-polar Keller exclusion remains OPEN.
