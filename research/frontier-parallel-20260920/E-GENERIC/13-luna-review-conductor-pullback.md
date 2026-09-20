# Luna review: E-GENERIC 12 conductor pullback

20 September 2026. **PASS WITH SCOPE.** Fresh review of
`12-conductor-pullback-and-singularity-length.md` at author main
`b74411c0`.

Under the inherited visible-transverse hypotheses
`E=A^1_z`, irreducible image `D`, normalization `A^1_t`, finite
factorization `psi:E->A^1_t`, and nonconstant `p_D`, the conductor formulas
are correct. Plane-curve Gorenstein duality gives

```text
H_V(p_D,q_D)=lambda*h_D*p_D',   -H_U(p_D,q_D)=lambda*h_D*q_D',
deg(h_D)=2*dim_C(C[t]/A_D).
```

Comparing the source boundary-Jacobian equations and cancelling the nonzero
polynomial `p_D'(psi)` gives

```text
psi' * c = Lambda*h_D(psi),
deg(c)=f_E*(2*delta_D-1)+1.
```

The divisor identity includes all finite polynomial zeros; the conductor,
tangential ramification, boundary correction, and residue degree remain
distinct. Nodal and cuspidal controls pass at their stated scopes. No
infinity term is omitted from the affine degree calculation.

## First open bridge

The note does not relate `delta_D` or `h_D` to the actual boundary correction
`b_E`, nor derive a strict retained/missing sheet-budget contradiction:

```text
conductor defect data -> relation with b_E or a source-global contradiction.
```

No E closure, trace regularity, or JC2 conclusion follows. **Status:**
independent pass with scope; useful finite conductor/Jacobian identity.
