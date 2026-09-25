# Independent Luna Low audit: cubic-root full-array correction

**Disposition: PASS WITH SCOPE.** The corrected formal-root argument closes the prior gap at (N=29), and the displayed (C_2=0) array contradiction follows in the frozen fixed profile. Scope is exactly the normalized (d=6,h=2,k=3), (G_2=G_3=0), ρ\ne0 slice in the packet. This does not imply source transfer, W16, or JC2.

## Freeze and replay

The result, verifier, and worktree patch hashes match `freeze.json`; the stated base commit resolves. I made a detached temporary worktree at that exact base, checked and applied the frozen patch, and recovered the recorded result and verifier hashes. The temporary worktree was removed. The requested verifier exits 0 and prints all PASS lines.

## Reconstructed (C_2\ne0) elimination

Over (K=\mathbb C(x)), (F^2=A^3), (F_0=B_0\ne0), uniquely defines the formal square-root series. For (1\le n\le27), subtracting the root row from (R_n), after induction on lower indices, leaves (2B_0(B_n-F_n)=0). Thus (B_n=F_n); the endpoint (B_n=0) for (19\le n\le27) also gives (F_n=0). At (R_{28}), the same coefficient comparison yields (-2B_0F_{28}=G_0), so (F_{28}\ne0).

Differentiation gives (2F F_z=3A^2A_z); since (A,F) are units and (F^2=A^3), this is equivalent to (2AF_z-3A_zF=0). Its (z^{29}) coefficient is

```text
60 A0 F30 + sum(i=1..12) (60-5i) Ai F(30-i) = 0.
```

Using (A_1=0), (F_{19},\ldots,F_{27}=0), and the zero multiplier at (i=12), this reduces exactly to (60A_0F_{30}+50A_2F_{28}=0). Separately, (R_{30}), (G_2=0), and Δ=B-F of order at least 28 give (F_0F_{30}+F_2F_{28}=0); the root rows at indices 1 and 2 give (F_1=0) and (F_2/F_0=(3/2)A_2/A_0). Comparing the equations yields ((2/3)(A_2/A_0)F_0F_{28}=0), hence (A_2=0) and (C_2=0). This is the repaired bridge; the index is the coefficient (z^{29}) of the differentiated root identity, not the coefficient (z^{29}) of (F^2-A^3).

## (C_2=0) array contradiction

The exact (m=4\ldots7) power, syzygy, and Jacobian reductions give the stated polynomial Euler solutions (A_4\ldots A_7). At (m=8), polynomiality of (G_8) and (J_8) give the two displayed eliminants: their nonzero coefficients force (C=0), then τ=0. The remaining (m=8) equations give (G_8=(19/18)x^{-6}A_8) and (E_8)'s coefficient multiplier ((14/3)(6-n)a_n). Polynomiality removes (n<6), and (E_8=0) removes (n>6), so (A_8=\xi x^6).

For (m=9), the syzygy has (G_9=0) by the full (G)-array endpoint. Together with (R_9) this forces (A_9=-(77/246)\rho\xi x^4), rather than leaving higher polynomial terms. Substitution in the actual (J_9) gives −(133/123)ρξ x^15, hence ξ=0. With (A_4\ldots A_9=0) and (G_j=0) for (j\ge2), the syzygy at (m=10,11,12) forces (A_{10}\ldots A_{12}=0); the power rows then force (B_{10}\ldots B_{18}=0). This leaves (A=A_0,B=B_0), contradicting (R_{28}), which requires (B_0^2-A_0^3=G_0\ne0).

The verifier directly expands the corrected root recurrence and checks its reduction, then checks the listed exact row pairings and eliminants. In its (m=9) fragment it substitutes the claimed (A_9); the prose derivation supplies the short preceding implication from (G_9=0) and the syzygy. I independently reconstructed that implication above. I found no remaining bad bridge in the stated scope.
