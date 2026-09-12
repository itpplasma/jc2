# Contact factorization is not a second Sigma order

## Scope

This note audits whether meromorphic contact factorization can supply the
missing second independent order in the non-scalar `Sigma` transport route.
It does not promote contact data to a producer or to an original-plane
attachment.

Write

```text
Sigma = x^rho R,  Z = N Q - 6 H R,  G0 = H(0,w).
```

At order `rho`, the transport equation has the form

```text
3 G0 B_rho = -delta G0 z_rho' + (k-rho) G0' z_rho + K_rho.
```

For `k != rho`, reduction modulo `G0` gives

```text
(k-rho) G0' z_rho + K_rho == 0 mod G0.
```

Consequently its solvability condition is exactly

```text
gcd(G0,G0') | K_rho.
```

If `G0=prod_pi pi^(e_pi)`, this records
`gcd(G0,G0')=prod_pi pi^(e_pi-1)`, i.e. the repeated-branch/ramification
multiplicity already present in the one-row transport equation.

The contact tree may distinguish contacts between distinct squarefree
branches, but that factorwise information does not identify another
coefficient `[x^rho'] Sigma` or produce a second transport equation. At the
scalar coincidence `k=rho`, the same equation instead strengthens to
`G0 | K_rho`; this is resonance of the existing row, not a new Sigma order.

Therefore the conditional two-row valuation repair still requires two
genuinely distinct orders `rho_1 != rho_2` for which
`G0 | K_(rho_1)` and `G0 | K_(rho_2)` hold. Contact factorization supplies no
such pair automatically. The route is closed as an independent source of
the missing premise; any reopening must provide a new bridge from a contact
factor to a separate x-order.

## Boundary

This is a route-closing audit, not a JC2 proof. It leaves the two-ended,
higher-jet, source-character and original-plane regularity mechanisms open.
