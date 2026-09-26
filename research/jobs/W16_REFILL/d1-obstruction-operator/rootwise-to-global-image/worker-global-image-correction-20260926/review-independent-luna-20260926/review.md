# Independent review: corrected global-image exponent

**VERDICT: PASS.** The frozen correction repairs the exponent error in the cited `H^Q_2` row and draws the right scope consequence: this row no longer supplies the claimed separator. It does not claim to solve the remaining same-array system.

## Freeze and scope

The frozen base `075839cf83adaedef6a47540453b9ad72e1af460` equals `HEAD`, and the commit exists. The candidate SHA-256 matches `freeze.json`. Each of the three cited input hashes matches both the worktree file and the blob read from the frozen base commit. The accompanying provenance records these checks.

I reviewed only the correction for `d=1,p=2,q=3,deg(r)=3`, using the exact strict-membership formula, the frozen full-array cut, and its follow-up. No conclusion about source admission, other profiles, or full-array solvability is in scope.

## Reconstruction and adversarial check

For `q=3`, the ordinary coefficients are `b_2=B_1` and `b_3=B_0`. In

```text
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j) binom(ell,j)
                     u^(2*ell+j) b_ell(1/u),
```

putting `j=2` gives `H^Q_2=u^6 B_1(1/u)-3u^8 B_0(1/u)`. Thus the `u^4 B_1` term in both earlier artifacts is the first bad bridge: it is an exponent transcription error, and its asserted `u^-3` obstruction does not follow from the governing membership formula.

The correction's degree calculation is sound. Since `deg(A_0)=6` with leading coefficient `alpha*rho^2 != 0`, the `u^-1` term of `H^P_1=u^3 A_1(1/u)-2u^5 A_0(1/u)` forces `deg(A_1)=4` and `lc(A_1)=2 alpha rho^2`. In particular, terms of `A_1` of degree above four would give uncancellable powers below `u^-1`, and the degree-four term must cancel the nonzero `u^-1` contribution from `A_0`.

Cross-multiplied R1, `2 A_0 B_1=3 B_0 A_1`, permits cancellation of the nonzero polynomial `r^2` in the domain `C[s]`, giving `B_1=(3 beta/(2 alpha)) r A_1`. Hence `deg(B_1)=7` and `lc(B_1)=3 beta rho^3=3 lc(B_0)`. In the correct `H^Q_2`, the two degree-leading contributions both occur at `u^-1` and cancel. Every lower-degree contribution has exponent at least zero. The corrected row is therefore polynomial; it gives no contradiction.

## Scope consequence

The candidate correctly withdraws only the claimed fixed-profile exclusion based on this row. The correction neither establishes that a global affine image point extends to one common `P,Q` satisfying all R/J and literal membership rows, nor proves the full array empty. Its stated remaining bridge is accurate. No replacement separator or compatible completion is supplied.

**FIRST BAD BRIDGE:** in the earlier full-array cut/follow-up, the `H^Q_2` exponent was written as `u^4 B_1` rather than `u^6 B_1`; the derived uncancellable `u^-3` term is consequently spurious.

**REPLACEMENT ARGUMENT:** none needed for the correction. The exact row and its leading cancellation are the repair.

**CONDITIONAL SUFFIX THAT SURVIVES:** the R1 leading-coefficient deductions above, the corrected polynomiality of `H^Q_2`, and all independently stated same-pair obligations remain in force. The previous proposed `H^Q_2` exclusion does not survive.

**NON-CLAIMS:** no proof of global-image extension, no exact completion or contradiction of the full residual array, and no transfer beyond this fixed profile.

**REOPENING CONDITION:** provide a fresh same-array separator using the exact `u^6 B_1-3u^8 B_0` row, or exhibit and verify a common polynomial tuple satisfying the full residual system.
