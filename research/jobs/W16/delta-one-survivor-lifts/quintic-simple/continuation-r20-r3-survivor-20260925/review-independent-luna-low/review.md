# Independent Luna Low review: same-array R20 and R3

25 September 2026. **Verdict: PASS WITH SCOPE.** The corrected-J2 simplification, reverse-coefficient R20 assignment, and same-array assignments for R3, R18, R19, and R20 are correct on the stated fixed slice. The result correctly leaves R4 through R17 and the remaining system open. It is a coefficient-row survivor, not a full-array result.

## Frozen provenance and replay

Reviewed against base commit `886aeacd8f61ab7ee22c2b37270cc9670a735f25`. The worktree is at that commit. The frozen input hashes listed in `freeze.json` all match, including both upstream results and their cited independent reviews, the mathematical contract, and the relevant verifier. Candidate hashes match:

- `candidate.patch`: `b6a3d3bc6d12104505f90825cb01a8b1944cf6313a2f6d9af0a4c76d7d6139f7`
- `result.md`: `74ce003e4a35c40fb4ba0282b4bb3e4fbc3a0102346c5ca8183bfc61e2508fb8`
- `verify_r20_r3.py`: `560c8d23c7d4155ad6c7b931441bc87b7c46b578ed874c7fe57236dc7b8a4d90`

The patch applies cleanly to a temporary index initialized from the pinned base. The exact verifier passes:

`PASS: corrected J2 fixes the displayed polynomial G2.`

`PASS: one array satisfies R0,R1,R2,R3 and R18,R19,R20.`

It explicitly leaves R4 through R17 and remaining membership/endpoints unchecked.

## Independent identity checks

Set `x=s-2`, `y=s-5`, and `rho=x^5*y`. The prior reviewed parameterization gives `A1/A0=12*J/rho^2`, `A2/A0=36*J^2/rho^4+L/rho^3`, and `Z=eta*(2*x+3)/(27*x^4)`. In

`M=6*A2/A0-(3/2)*(A1/A0)^2+5*(A1/A0)*Z`

the `J^2/rho^4` terms are `216*J^2/rho^4` and `-216*J^2/rho^4`, so

`(rho^3/12)*M=L/2+5*rho*J*Z=L/2+(5*eta/27)*x*y*(2*x+3)*J`.

The homogeneous solution is a constant multiple of `rho^2`, as stated. Thus the displayed `G2` is polynomial for polynomial `J,L`. With monic `deg(J)=10`, `deg(L)=14`, and `L_14=30`, it has degree 14 and leading coefficient 15; the eta term has degree 13 and the `gamma*rho^2` term degree 12. The excluded `eta=0` is required by `kappa=-2*eta != 0`.

For degrees 12 and 8, reversing coefficients turns the degree-20 coefficient into the `u^4` coefficient. The cubic contributions are exactly

`3*B8^2*B4+6*B8*B7*B5+3*B8*B6^2+3*B7^2*B6`;

the square contributions are

`2*A12*A8+2*A11*A9+A10^2`.

Under `A12=B8=1`, `A8=-G2/2`, and all other listed reverse coefficients zero, their difference is `G2`. This verifies the reverse indexing and sign.

For the low row, direct substitution gives

`R3=rho^6*(3*rho^2*B3-2*A3+32*J^3+8*rho*J*L)`.

Thus `B3=0`, `A3=16*J^3+4*rho*J*L` solves it. In the same arrays, the only surviving terms in `R18` are `3*B8^2*B2-2*A12*A6=3*B2-2*A6=G0`; for `R19` they are `-2*A12*A7=-2*A7=G1`. These assignments do not overlap the reverse indices used for R20.

## Cap compatibility and scope

The frozen upstream full-family result writes the first and second P/Q cap expressions using only coefficients through `A2,B2` (and the fixed base data); the G-side second cap concerns `G2`. The new choices at `A3,...,A12` and `B3,...,B8` therefore preserve those cited cap rows, while `G2` itself is unchanged. The conditions `deg(L)=14`, `L_14=30`, `L_13=60*H_15+1350` are the previously reviewed top-cap conditions. No marked-root normalization is introduced: `x=s-2,y=s-5` remain in the original coordinate.

No coefficient check here supplies the omitted R4 through R17 equations. Nor are remaining common-power rows, lower literal membership rows, or ordinary-t endpoint conditions solved. Accordingly, there is no full array/pair, source admission, profile-wide result, W16 closure, or JC2 conclusion. The result's boundary and nonclaims are accurate. Minor prose typo only: “The The closest hostile ...”.

## Verifier provenance

Independent audit actions: hash verification of all listed frozen inputs and candidate artifacts; temporary-index replay of `candidate.patch` at the pinned base; execution of the exact verifier; hand derivations above for corrected G2, reverse R20 indexing, R3, R18, and R19. No candidate, queue, graph, or status files were changed.
