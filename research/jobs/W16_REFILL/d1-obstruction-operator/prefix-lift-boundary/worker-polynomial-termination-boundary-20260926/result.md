# Fixed boundary class representative fails polynomial termination

**Scoped no-go for one complete `P`; no class-wide boundary exclusion.** The
existing common-root lift gives a single common polynomial `U=1` and, for
`r=s^6`, `(d,h,k)=(3,2,3)`, the complete source-frame pair

```text
H=s^6*t^3+t^2, E=s^2*t*(s^3*t+s)^3,
P=H^2+E, Q0=H^3+(3/2)HE.
```

It has complete degrees 6 and 9, `A0=s^12`, `A1=2s^6`, `B0=s^18`,
`B1=3s^12`, hence the same first face `U=1`; `A2=1+s^11` gives
`V=(A2-U^2)/(2r)=s^5/2` and boundary part
`V_inf=u^3V(1/u)=1/(2u^2)`. This is nonzero and within the allowed order
`m_inf-1=2`. Both displayed polynomials are members of the unchanged literal
ring `I=C[t,st,s^2*t,s^3*t+s]`.

For this fixed complete `P`, suppose a polynomial `Q=sum(q_j(s)t^j)` of degree
9 had the required defect degree at most 5 and leading rows `q9=s^18`,
`q8=3s^12`. The power equations at degrees 18 down through 11 determine
`q7,...,q2` successively, since the new coefficient occurs with nonzero
factor `2q9`. The degree-11 equation forces

```text
q2=-3*(3s^15-40s^12-s^11+30s^8-12s^4+2)/(16s^2),
lim_(s->0) s^2*q2=-3/8.
```
Therefore `q2` has a pole at `s=0`; no polynomial `Q` completes this `P`,
even before imposing the Jacobian, source-membership rows for `Q`, or endpoint
rows. This is a polynomial-termination obstruction from a full power row,
not a finite-prefix inference. The preselected `Q0` makes the same failure
visible as `[t^14](Q0^2-P^3)=-3s^34/4`, while the target support ends at
`t^5` (the missing row is the `R4` support condition). Its Jacobian is
nonzero but nonconstant: the low coefficient is 1 and `[t^10]J=27s^27/2`,
so it supplies no exact nonzero constant `kappa`. For `(P0,Q0)`, the literal
low-endpoint determinant is 0; for the perturbed endpoint control it is 1. No
other missing prime or endpoint condition is inferred.

The nearby hostile low-row control `P=P0+(s^3t+s)`, `Q=Q0+t` leaves these
high rows and `V_inf` unchanged and has endpoint determinant 1, but fails the
power support and constant-J rows (`[t^10]J=27s^27/2`). Thus the endpoint
condition alone does not eliminate the boundary component. Neither control
settles arbitrary members of the seven-dimensional principal-part class:
with `P` variable, no uniform full-array/Jacobian/membership argument forcing
its boundary summand to vanish is established here. No admissible Keller
source, profile exclusion, chart admission, or W16 conclusion follows.

This is a scoped integration of the exact complete-array certificates in
`worker-full-array-boundary-20260926` and
`worker-boundary-endpoint-decoupling-20260926`; no scripts were rerun and no
new computation is claimed. Base commit: `cad573c12911ab688aa21afc9cea734e9539237a`.
