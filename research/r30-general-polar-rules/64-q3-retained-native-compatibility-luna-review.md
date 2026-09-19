# Fresh Luna review — q=3 retained-prefix native `[2,2,2]` compatibility

19 September 2026. **INDEPENDENT-PASS at the exact local-algebra scope;
source/Keller/global implications remain OPEN.** This review audits note 62
and its checker from the equations, not from the prose alone.

## Frozen review packet

The candidate records base abbreviation `9db7376e`; its full revision is
`9db7376ec36b70bb131c954b6ad2739b1d85876a` (the exact object inspected as the
historical source). At review time the worktree was at
`b4a6029d63625b9309390851aba57ba5fcbbdbe3`.

The uncommitted review inputs were frozen by content hash:

```text
62-q3-retained-native-compatibility.md
  ffeb0d83d7c61174bceec2091216c1714197705e1081ccb201ddd600cfc25289
check_q3_retained_native_compatibility.py
  d753530bf4ebe16f07f37088a14c360026a25157196a80a74746c5d7a002576a
60-q3-prefix-retaining-uniform-primary-candidate.md
  cac7bfceed54785d8ea55622d0e26be26ec0276e8aad9b031bc54735e6d98484
```

Replay command and result:

```text
python3 research/r30-general-polar-rules/check_q3_retained_native_compatibility.py
PASS q=3 retained-prefix native [2,2,2] compatibility
fixed roots: 0, 1, 2; Vandermonde determinant: 2
quotient g3 rows: lambda, lambda, lambda
residual: d0 + 6*beta*gamma + 12*beta - 2*delta*gamma - 4*delta
legal control lambda: 12
lambda=0 boundary control: retained
```

## Audit of the first nontrivial bridge

For `W=z(z-1)(z-2)`, direct expansion gives

```text
A=W^2,
A''(0)/2,A''(1)/2,A''(2)/2 = 4,1,4,
```

so every Hensel denominator used in the three displayed branches is a
rational unit. The coefficient bands in the candidate are exactly the note
60 family after setting `a5=-6, a4=13, a3=-12, a2=4, a1=a0=0`; no extra
parameter relation is silently introduced.

Writing `Psi=A+sB+s^2C+s^3D+s^4E`, the local polar is
`G=4*Psi-s*Psi_s=4A+3sB+2s^2C+s^3D`. Solving
`Psi_z(alpha+u1*s+u2*s^2)=0` through order `s^2` independently gives
`u1=-B'(alpha)/(2a2)`. Substitution into `G` gives exactly

```text
g1=3*B(alpha),
g2=2*C(alpha)-B'(alpha)^2/(2*a2),
g3=D(alpha)+C'(alpha)*u1
   +(B''(alpha)/2)*u1^2+(A'''(alpha)/6)*u1^3.
```

The `u2` term cancels by the critical equation; `E` cannot enter before the
fourth row. A separate symbolic expansion at all three roots reproduced these
rows and the same identities after the pivot substitution.

## Quotient, rank, and residual audit

The `g1=0` equations have coefficient matrix `3V` in `(b0,b1,b2)`, and after
that substitution the `g2=0` equations have coefficient matrix `2V` in
`(c0,c1,c2)`, where

```text
V=[[1,0,0],[1,1,1],[1,2,4]], det(V)=2.
```

Thus the “fixed Vandermonde” statement means these scalar multiples of `V`;
both are units over the stated characteristic-zero coefficient ring. The
Hensel units are the fixed values `4,1,4`. There is consequently no hidden
parameter-dependent rank drop inside the separated fixed-root cell.

Direct substitution of the six displayed pivot values gives, independently at
each root,

```text
g1=0,  g2=0,
g3=d0+6*beta*gamma+12*beta-2*delta*gamma-4*delta =: R.
```

Substituting the same pivots into the retained-prefix leakage coefficient

```text
lambda=d0+b1+beta*c2-24*beta-beta^3-2*gamma*delta
```

gives `lambda=R`. The checker’s Groebner reduction additionally verifies
`g3(alpha)-lambda` modulo the six earlier equations, so the ideal containment
claimed in the note is exact rather than a numerical specialization.

The legal control `(beta,gamma,delta,d0)=(1,0,0,0)` has `lambda=12`; the
boundary `(0,0,0,0)` has `lambda=0` and all three `g3` rows zero. No parameter
is inverted in either branch. Root collisions and higher degeneracies are
outside this fixed separated stratum, as the candidate states.

## Verdict and surviving suffix

**VERDICT: PASS** for the stated `[2,2,2]`, separated-root, first-three-contact
coefficient-quotient claim. The exact local obstruction
`g1=g2=g3=0 => lambda=0` survives independent reconstruction and replay.

The following suffix is conditional only: an argument that a relevant native
source must realize these three contacts on all three smooth double-root
branches would then contradict `lambda != 0`. This review does not establish
that contact-budget implication, the source-to-chart bridge, passport
coverage, global polar properness, a Keller mate, or JC2.

No unnecessary dependency was used beyond the literal note 60 coefficient
relations and characteristic zero. Reopening the broader route requires an
independent bridge to this separated `[2,2,2]` cell (or an analysis of the
omitted collision/degenerate strata).
