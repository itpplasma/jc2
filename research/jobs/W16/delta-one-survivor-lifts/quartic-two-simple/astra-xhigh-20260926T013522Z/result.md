# Quartic two-simple profile: the current first layer cannot terminate

**AUTHOR-LEVEL — exact scoped exclusion and replacement frontier; independent
review required.** Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

Every full nonzero-J array extending the capsule's first choice
`A1/A0=p/(s-a)^2` is impossible, uniformly in the retained `d,h,k`, scales,
and marked position `a`. This includes all its later `A2/G2` variations.
The obstruction combines an exact formula for the *entire* linear Wronskian
factor with the reviewed vertical-content theorem. Consequently the pending
R21–R27 fibre calculation is dominated for the purpose of extending that first
layer. This does **not** exclude the whole `[4,1,1]` profile.

## Same source, quantifiers, and inputs

Keep the selected carrier `I=C[t,st,s^2*t,s^3*t+s]` inside `C[s,t]`, and
the unchanged source pair `P,Q in I`, `J_(s,t)(P,Q)=kappa in C*`.
Let `d>=4` be even, `h,k>=2` coprime, `p=dh`, `q=dk`,
`L=hk-h-k`, `w=dL+2`, `D=d(h+k)-2=p+q-2`, and
`W=Q^h-lambda P^k` have exact t-degree `w`. All finite R/J/H rows and both
endpoints remain required. Write `x=s-a`, `F=x^2-delta^2`, `delta!=0`, and

```
A0=alpha*x^(2p)*F^(p/2), B0=beta*x^(2q)*F^(q/2),
G0=c0*x^(2w)*F^(w/2), lambda=beta^h/alpha^k,
H=A1/A0, B1/B0=(k/h)H, G1/G0=Z+(w/p)H,
Z=zeta/x^3, zeta!=0, C=-D*alpha*c0/beta^(h-1).
```

All displayed leading scalars are nonzero. Here `zeta=eta/(2*sigma*delta^2)`
in the capsule's ODE notation; exact J1 fixes the normalization
`C*zeta*delta^2/kappa=D/d`. For clarity, with the above displayed `G0`,
J1 reads `2*x^4*F*Z'+(x^4*F)'*Z=-2*kappa*beta^(h-1)/(d*alpha*c0)`;
its left side is `2*zeta*delta^2`. Thus no free scalar is silently normalized.
The source coordinate in membership remains `s`; `x` is only notation.

Reviewed inputs: the full strict-membership system, strict-Wronskian degree
bound, and vertical-content theorem and review. The newest adjustable-R28,
R21–R27 Wronskian, and modular-timeout packets were read; their finite-scope
statements are retained. Exact input hashes are in `freeze.json`.

## The two Wronskian coefficients determine every fibre

The reviewed full-system consequence is

```
Omega=k*A_z*B-h*A*B_z=z^(D-1)*(xi0+xi1*z),
xi0=C*x^4*F.
```

Differentiating the *full* power identity gives the polynomial syzygy

```
B^(h-1)*(xi0+xi1*z)=k*z*A_z*G-A*(D*G+z*G_z).
```

Its first two coefficients, using R1, give

```
xi1/xi0=(D+1)/D*(G1/G0)+(1-k/D)*H-(h-1)*(B1/B0)
        = H/p+(D+1)/D*Z.                              (1)
```

The last equality uses `w=dhk-D` and `p+q=D+2`. This is an identity in
`C(s)` whose product by `xi0` is polynomial. No root specialization divides
by a vanishing leading coefficient. Crucially, the full finite-array degree
bound makes (1) the **last** coefficient of Xi, rather than an early jet.
In the original t-coordinate it also says
`h*P*Q_t-k*Q*P_t=xi0*t+xi1`, including `t=0`.

The reviewed content theorem says: if both `xi0(b)` and `xi1(b)` vanish,
then precisely one output is identically zero on `s=b`; moreover
`xi0'(b)=0` and `xi1'(b)` equals `h*kappa` or `k*kappa`, respectively.
It uses all exact-J rows and all possible output cases, so no generic-fibre
assumption is being substituted for endpoint conditions.

## Uniform first-layer obstruction and necessary pole pattern

At each simple root `b=a+delta,a-delta`, `xi0` has order one and Z is
regular. Polynomiality of (1) bounds the pole order of H there by one.
If H is regular, (1) gives `xi1(b)=0`; the content theorem would force
`xi0'(b)=0`, a contradiction. Therefore every full solution must have

```
ord_(a+delta)(H)=ord_(a-delta)(H)=-1,
ord_(a+delta)(A1)=ord_(a-delta)(A1)=p/2-1.          (2)
```

The original `H=p/x^2` fails (2) at **both** simple roots. No choice of
`A2,...,Ap`, `B2,...,Bq`, or `G2,...,Gw` repairs this, including the reviewed
free polynomial C(s) and homogeneous theta directions at the second layer.
This conclusion holds even when one simple root is the marked `s=0`.

The central root gives an additional independent restriction. Polynomiality
of xi1 bounds H's pole order at x=0 by four. If it has no fourth-order pole,
write `H_-3=[x^(-3)]H`. Then xi1(0)=0 and (1) gives

```
xi1'(a)/kappa = -C*delta^2/(p*kappa)*H_-3-(D+1)/d.
```

The content theorem forces this value to be h or k. Consequently the only
remaining possibilities at the central root are

```
pole order four, with nonzero fourth-order coefficient; or
pole order three with H_-3=-(p*zeta/D)*(d*e+D+1), e in {h,k}.  (3)
```

In particular, a pole of order at most two cannot occur: it gives
`-(D+1)/d<0`, whereas h and k are positive. The order-three alternatives
are necessary conditions only and correspond to the two one-output-zero
fibre cases; their existence is not asserted.

## A repair that survives this discriminator, not the full system

Simply adding poles at the simple roots is insufficient: the tempting repair
`p/x^2+epsilon/(x^2*F)` still has the forbidden central derivative above.
Instead, for any `epsilon!=0`, set

```
H_epsilon=p/x^2+epsilon/(x^4*F),
A1=A0*H_epsilon, B1=(k/h)*B0*H_epsilon,
G1=G0*(Z+(w/p)*H_epsilon).
```

All three coefficients are polynomials in the full retained range; the
denominator removes at most four central factors and one simple factor.
They satisfy R1 and J1. At infinity `H_epsilon=p/x^2+O(s^-6)` and
`Z=O(s^-3)`, so the top membership rows still have
`deg(s^2*A1-p*A0)<=3p-1`, and the analogous bounds for B and G.
These statements hold for every marked a. The actual linear factor is

```
Xi=C*x^4*F+C*(x^2*F+epsilon/p+(D+1)*zeta*x*F/D)*z.
```

At all three roots of `x^4*F`, its z-coefficient is `C*epsilon/p!=0`.
Thus this repair removes the whole vertical content, not just one offending
root. It proves first-layer compatibility and passage of the new necessary
test only. Higher equations, polynomial termination, endpoints and remaining
membership rows have not been solved.

## Evidence, first gap, and changed next action

`verify_first_layer_obstruction.py` independently checks the coefficient
algebra, the repaired exact R1/J1 at `d=4,h=2,k=5`, top membership at
`a=0,2,1`, both rejected first-layer choices, and both content-derivative
signs against actual elementary Keller pairs. It also checks the reviewed
zero-J common-X control: that control fails the indispensable `kappa!=0`
premise. The finite checks verify identities, not universal quantifiers;
the proof above supplies those quantifiers. The arbitrary-jet/nonconstant-J
control likewise lacks the full constant-J premise needed by the content
theorem. The reviewed R28 fixed-prefix obstruction and its adjustable-family
repair remain valid at their original finite scopes.

**First gap:** determine whether a first layer with (2) and (3), for example
the explicit epsilon repair, can satisfy the remaining same-pair equations.
**Surviving conditional suffix:** all exact R/J/H recurrences and endpoint
identities remain valid; numerical fibre targets derived from the old H must
be recomputed. No old finite-prefix witness becomes a full pair.
**Strongest next discriminator:** apply the same global Xi/content test to
the proposed first layer before any row search, then couple corrected R2/J2
and full membership with nonzero epsilon. Do not continue the old R21–R27
system as a candidate source lift, even if it has pointwise solutions.
**Cross-profile transfer:** equation (1) applies to every delta-one profile;
combine the root orders of xi0 and Z with the reviewed content condition.
This supplies genuine exclusions of coefficient choices, not a universal
profile exclusion from a common formula. No chart entrance, q>1 transfer,
integrality, W16 closure, or JC2 conclusion is claimed.
