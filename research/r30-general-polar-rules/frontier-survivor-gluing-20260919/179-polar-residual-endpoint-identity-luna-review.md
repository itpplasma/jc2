# Luna review 179 — polar-residual endpoint identity

**Frozen base:** `93bdc78cb9b744c32ac4ec73c52b09b174a72711`
**Input:** Astra clean-room candidate, reviewed independently by fresh Luna
**Verdict:** `FAIL WITH SCOPE` (the local identities pass; the source adapter fails)

## Passed at exact scope

- The chart formulas for (H,K,L,U,V,W), the quotient
  (mathbf C[z,t]/(t^2,tz)), and
  (dx\wedge dy=(t^3/f)dz\wedge dt) are correct.
- The node period (2) and the (P^\dagger,Q^\dagger) control replay are
  correct; the control has Jacobian value (11) at the origin.
- For a **reduced irreducible** endpoint image at a generic smooth point,
  the constant-Jacobian equation forces order four. Without reducedness,
  (h^m) gives order (4m), so the restriction is necessary.
- The formal cusp lift has the stated exact wedge and is only a finite-jet
  completion control, not a global polynomial Keller pair.
- The undivided polar identities (3) have the stated signs and remain valid
  at zeros and collisions. Formula (4) is correct only after separately
  assuming endpoint degrees, leading terms and birationality.

## Failed bridge and boundary

The implication

\[
\operatorname{in}P=\alpha c^r,
\quad \operatorname{in}Q=\beta c^s
\Longrightarrow
\deg(P|_E)=r,\ \deg(Q|_E)=s,\ \text{endpoint birationality}
\]

is not proved and is not a formal consequence of the chart. Positive initial
degree in the source algebra need not be endpoint degree; lower-weight terms
can alter the restriction, and (c) need not be the endpoint parameter.
Other infinity charts, constant endpoints and the nilpotent point are outside
the generic order-four statement.

## Nonclaims and Luna tasks

This review does not promote a source-global contradiction, trace regularity,
coprime-power exclusion or JC2. The finite tasks are to replay the wedge and
polar identities, then seek a separately justified (c\mapsto z) adapter; any
such adapter must be tested against the localized (J=1) and formal-cusp
controls and must cover the exceptional strata above.
