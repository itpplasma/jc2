# Euler constraints on the all-patch membership solve

26 September 2026. **Narrowing only; the varying-P elimination remains open.**
Consumer W16_INTEGRALITY; exact scope is the fixed marked q=1 source in the
parent packet, with p>=3, A0=alpha*r^h and the stated nonzero profile/open
conditions. No source/cover or q=1/q>1 transfer is used.

## Exact effect on the patch criterion

Let theta denote the coefficients of P in the finite basis of I_p, after
imposing its prescribed A0 and every already derived coefficient/profile
constraint. For each theta, the all-support system is

```text
M(theta) v = b(theta),    v=(x,tau,kappa),
```

with the high-U rows, `[t]U-tau*S`, `C1=0`, and `C0-kappa=0` as in the
frozen result. Its m columns remain independent for every permitted theta.
Consequently, if `Delta_I(theta)` ranges over **all** m-row minors, adding
coefficientwise repeated-root Euler equations `E(theta)=0` gives the exact
feasibility locus

```text
union_I { E(theta)=0,
          all (m+1)-minors of [M(theta)|b(theta)] = 0,
          Delta_I*N_tau,I*N_kappa,I*Hprofile != 0 }.
```

The endpoint conditions are still the actual C0/C1 rows; `tau` still encodes
strictness through (2). A repeated-root locus may make a chosen Delta vanish,
but full column rank ensures another patch covers that point. Therefore no
single-pivot reduction follows from imposing Euler equations. If an Euler
equation is written using auxiliary vector-field coefficients or denominators,
those variables/equations must be retained (or eliminated exactly) before
claiming this displayed locus is equivalent to the source system.

## Result and first missing implication

This checks the structural insertion requested by the capsule: Euler/profile
constraints restrict the theta locus while preserving the exact every-pivot
criterion and all nonzero conditions. The available capsule evidence does not
give the coefficient ideal `E(theta)` for a specified residual repeated-root
profile together with its elimination against the augmented minors. Thus it
does not establish that the displayed union is empty, nor supply a point in it
with `tau*kappa!=0`. Constant rank remains uniqueness for fixed P, not
nonexistence as P varies.

**Hostile next falsifier:** choose one explicit retained repeated-root profile,
derive its exact polynomial Euler equations in the same P-basis variables,
and compute the saturated/open elimination separately on every maximal-minor
patch. Reject any conclusion obtained by dropping Delta=0 without showing
coverage by the other patches, discarding `tau` or `kappa`, or replacing the
actual membership cancellations by a degree ceiling. Keep both endpoint rows
and all literal membership conditions in the projection.
