# Saturated collision scheme on the (D=0) stratum

**Disposition: scoped narrowing; no exclusion.** On the saturated off-diagonal collision scheme, (D=0) means the two endpoint tangent vectors are dependent. The same-pair Jacobian and later support rows retain this locus, but the available identities do not eliminate it or decide its singular/nonreduced pieces.

Write (V_i=(P_t(s,t_i),Q_t(s,t_i))), (U_i=(P_s(s,t_i),Q_s(s,t_i))), and δ=(t_1-t_2). On the off-diagonal open set, the divided-difference conormal matrix has determinant

```text
D = -det(V1,V2)/delta^2.
```

The exact same-pair Jacobian rows at either endpoint are

```text
det(U1,V1)=det(U2,V2)=kappa != 0.
```

Consequently neither (V_i) can vanish. At (D=0), there is a unique scalar ρ≠0 with (V_2=ρ V_1). The Jacobian rows then give

```text
det(U2-U1,V1) = kappa*(1/rho - 1).
```

This is a genuine endpoint constraint, but it does not force ρ=1, a contradiction, or a vanishing of the normal coefficient data. In particular, the constant Jacobian guarantees transversality of each individual ((U_i,V_i)); it does not guarantee transversality between (V_1,V_2).

On this locus the motion equation remains the undivided conormal system

```text
M*(dt1,dt2)^T = -(F_s,G_s)^T ds.
```

Since (M) has rank one (the nonzero endpoint tangent vectors ensure it is not rank zero), a smooth point of a one-dimensional collision component either has a vertical tangent/ramified projection or satisfies the left-kernel compatibility condition on ((F_s,G_s)). At singular or nonreduced points this tangent condition is only necessary; the saturated ideal itself must be retained. Nothing permits dividing by (D), deleting those points, or replacing the saturated scheme by distinct geometric pairs.

The later exact power rows give, for (W=Q^h-λ P^k=Σ x^i W_i(t)),

```text
[t^w]W_i = 0       (0 <= i <= mL),
[t^w]W_(mL+1) != 0,
```

where (d=2m), (L=hk-h-k), and the second value is the coefficient of (c_0x^{mL+1}). These rows are same-pair constraints and must be imposed alongside all later power, Jacobian, and literal-membership rows. However, they constrain coefficients in the source expansion and give no established implication that ρ=0, that the conormal compatibility fails, or that the first nonzero support coefficient vanishes. The known (d=6,h=2,k=3) prefix passes the initial off-line rows and fails at later global (t^{33}) power and (s^2t^0) Jacobian rows in one chosen extension; those failures do not classify all arrays or their (D=0) strata.

Thus this continuation retains the diagonal saturation, singular collisions, and projection ramification while narrowing the missing bridge: one needs an elimination or compatibility theorem for the *full* same-pair (R/J/H) arrays restricted to the saturated (D=0) scheme. No such theorem or counterexample follows from the current controls. No injectivity of an immersed curve is used.

Inputs: `collision-scheme-motion/result.md`; `simple-root/children/offline-next-20260925/result.md`; `simple-root/resonant-offline-compat-20260925/result.md`.
