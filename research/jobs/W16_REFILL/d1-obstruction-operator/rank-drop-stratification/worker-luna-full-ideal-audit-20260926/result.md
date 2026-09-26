# Repeated-root full ideal: exact target audited, first implication remains open

26 September 2026. Consumer: `W16_INTEGRALITY`. This is a precise block for
the assigned fixed profile, not a full-array exclusion or construction.

## Frozen profile and scalar-free row

Base commit: `71e0359783b27bab767c4b8a39c4145a482c592b`.
The unchanged selected carrier is `I=C[t,st,s^2*t,c]`,
`c=s^3*t+s`. Normalize the nonzero leading scalars to

```text
d=3, h=2, k=3, p=6, q=9, w=5, D=13, L=1,
r=s^6, A0=s^12, B0=s^18, G0=s^10, lambda=1, kappa!=0.
```

Use the same complete arrays `A=sum(i=0..6) A_i z^i`,
`B=sum(i=0..9) B_i z^i`, `G=sum(j=0..5) G_j z^j` for one unchanged
`P,Q in I`. The complete same-pair identities are

```text
R: B^2-A^3=z^13 G,
J: A_s*(5G-zG_z)-(6A-zA_z)*G_s=2*kappa*z*B.
```

The actual shift coefficient is forced, with no free `G2`:

```text
G2=S15=[z^15](B^2-A^3)
   =sum(i+j=15) B_i*B_j - sum(i+j+k=15) A_i*A_j*A_k,
```

where all indices stay in the finite arrays. Substituting this `S15` into
the corrected J2 relation gives

```text
Phi = 72*A0^2*S15 - 60*A0*G0*A2 - 48*A0*A1*G1 + 45*G0*A1^2,
Psi = A0^2*r = s^30.
```

The existence of one scalar `C` in `Phi=72*C*Psi` is equivalent over C to
all coefficient minors `Phi_i*Psi_j-Phi_j*Psi_i=0`, with zero padding to
the literal-membership degree bounds. Since `Psi=s^30`, this is exactly
`[s^n]Phi=0` for every `n!=30`. This reformulation neither divides by a
selected coefficient nor loses the root-collision stratum `s=0` of
multiplicity six.

## Full ideal and status

The target ideal must also contain every coefficient of R and J, every
literal membership row `H^P_0..H^P_6`, `H^Q_0..H^Q_9`, and
`H^W_0..H^W_5` (with W derived from this same P,Q), and both actual
endpoints:

```text
low:  a0'*b1-a1*b0'=kappa,
high: B9^2-A6^3=G5,
      A6'*G4-A5*G5'=2*kappa*B9.
```

The required saturation is only by the nonzero leading scalars and kappa;
no root difference, chosen coefficient, or generic minor may be inverted.
I did not produce a unit-ideal certificate for this full ideal or a complex
point satisfying it with `kappa!=0`. The precise first open implication is
from the displayed scalar-free minors plus the full same-array R/J/H rows
and endpoints to either (a) `1` in the prescribed saturation or (b) an
admissible point. Local R2/J2 rank, any generic-pivot calculation, and the
ODE first layer do not establish this bridge.

## Hostile same-source controls

The endpoint-operator packet supplies two exact controls on the same
unchanged chart/source ring. Its nonzero-J endpoint witness has all literal
membership rows, the required leading coefficients, bottom W and bottom J,
but its actual W has t-degree 16 instead of 5. It falsifies any inference
from those boundary data and endpoints alone to the required power support.
Separately, `P0=f(c), Q0=g(c)` has complete power support of degree 5 and all
membership rows, but J=0; it falsifies any inference from the power and
membership system to nonzero forcing. These controls are not combined and
neither is a point of the full saturated ideal. They force the obstruction
test to keep every row on the same arrays.

Inputs consulted: the capsule's shifted-coefficient result, monomial-spectrum
note, fixed-profile full-ideal target, and the complete strict-delta-one
system. Input SHA-256 values at this base are recorded here for exact
reconstruction:

```text
shifted-coefficient result 211b3f7ae0039313c5535438b3169e2e7f787de015f6937541e290eb9247ea58
monomial-spectrum note    2842c2e5aa5cda912e012b7db9d431ca88ac9206b79046db74bcc09cc4d75f30
strict exact system       7c80b8270331c9b4573b4feb77665400b50f4b26564fa9b39ce0f3c2c27ccc39
fixed full-ideal target   8b91ae9ca79a6093f85a45d31a7835a1df3c72816ddb232f39af819d8495c11
```

The endpoint controls are in
`research/jobs/W16_REFILL/d1-obstruction-operator/reverse-endpoint-operator/astra-xhigh-20260926T013522Z/result.md`
(SHA-256 `e75dbeb01954ced59ec479498a997b155a7baaa35e9fc448ea69bc009cda5511`).
Scope remains this fixed profile and selected carrier. No q>1 transfer,
source-admission claim, integrality conclusion, W16 closure, or JC2 claim is
made.
