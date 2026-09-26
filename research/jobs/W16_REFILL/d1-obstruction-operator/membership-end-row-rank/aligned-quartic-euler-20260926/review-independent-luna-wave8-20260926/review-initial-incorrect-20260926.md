# Independent review: aligned quartic all-patch exclusion

26 September 2026. **The all-pivot reduction and the vector-field/root-count argument check through the final coordinate step, but the submitted proof does not establish its last contradiction as written.** The first invalid bridge is the assertion that the displayed coordinates linearize the vector field. The error is repairable by changing the coordinate factor from `L=5+2 beta` to `5`; the submitted artifact must state and use that correction before I can certify the no-go.

## Reconstructed and checked

The fixed-`P` membership solve leaves the complete lower `Q` coefficients in the finite basis of `I_(q-1)`. The leading term of `U_P(F)` for nonzero `F` has coefficient `h*(j-q)*A0*f_j` at degree `p+j-1`, nonzero and of degree at least two, so its projection to degrees at least two is injective. Appending the actual rows `C1=0` and `C0=kappa` gives a full-column-rank affine system: the high rows kill the `Q`-correction, the strictness row kills `tau`, and the `C0` row kills `kappa` in the homogeneous system. Thus the union over all maximal minors with the compatibility minors and strict opens is an exact converse. Any point of any patch reconstructs the same complete pair and both actual Jacobian endpoints; a vanishing selected pivot does not remove that point from the union.

For the aligned profile, the normalized field has `E(P)=2P`, `E(Q)=3Q`, and divergence `5`. The literal chart substitutions imply `deg b<=3` and `c=-b3`; these uses do not assume that the ring is E-invariant. At every equilibrium the local coordinates `(P,Q)` make `DE` conjugate to `diag(2,3)`, so its determinant is `6`. Substituting `t=-b/a` for `s!=0` gives the displayed `q(s)`; direct differentiation of the equilibrium condition yields `-q'(rho)/rho=6` at its nonzero roots.

The root-count split is sound. For `b0!=0`, the constant coefficient prevents a root at zero. If `deg(q)>=3`, `q'+6s` has degree below the number of distinct roots and vanishes at all of them, impossible. Degree two forces `q'+6s` identically zero; the degree-three coefficient gives `b2=0`, while then the degree-two coefficient is `50/9`, contradicting its required value `-3`. Degree one gives `(b1,b2)=(0,0)` or `(-5,0)`, with determinant values `-25/2` and `-50`; degree zero is ruled out by the displayed coefficients. For `b0=0`, `q=s^2R` with `R` nonzero; the full `s=0` fibre is handled separately. Its only possible eigenvalue pair gives `b1=beta in {2,3}`; the case `b1=5,b3!=0` forces `s|P,Q`, contrary to `kappa!=0`. Every nonzero root of `R` obeys `-sR'=6`; if `deg R=n>=1`, `sR'+6-nR` has degree below `n` and vanishes at all roots, hence is zero, implying `6=nR(0)=-n beta(beta+5)<0`. Thus `R` is constant and the remaining coefficients give `b2=b3=0`.

These steps prove the stated remaining vector field, with `beta in {2,3}` and `C!=0`. They also prove the global implication needed for all-pivot emptiness if the final eigen-coordinate contradiction is supplied: no pivot patch can contain a complete source pair that the vector-field argument excludes.

## First invalid bridge and exact repair

The proof sets `z=s^3t`, `w0=L+Cz`, `U=s/w0`, `V=t*w0^2`, with `L=5+2 beta`, and asserts `E(U)=beta U`, `E(V)=(5-beta)V`. For the displayed field,

```text
E(s)=beta*s+C*s*z,     E(t)=(5-beta)*t-2*C*z*t,
E(z)=z*(5+C*z).
```

Consequently, with the submitted `w0`,

```text
E(U)/U = beta + 2*beta*C*z/(L+C*z),
E(V)/V = 5-beta - 4*beta*C*z/(L+C*z),
```

which are not the asserted weights for `C!=0` and `beta in {2,3}`. The claimed formal eigenfunction classification and the divisibility contradiction therefore do not follow from the coordinates as written.

There is a simple exact repair: use `H=5+Cz`, `U=s/H`, `V=t*H^2`. Then `E(H)=CzH`, so direct differentiation gives `E(U)=beta U` and `E(V)=(5-beta)V`; the Jacobian is `5`, and the inverse is

```text
s=5U/(1-CU^3V),     t=V*(1-CU^3V)^2/25.
```

These are formal coordinates at the origin. Since the weights are `(2,3)` or `(3,2)`, the weight-`beta` formal eigenspace is `C*U`. The corresponding nonzero polynomial output (`P` when `beta=2`, `Q` when `beta=3`) would then satisfy `H P=c*s` or `H Q=c*s` for `c!=0`, impossible because `H=5+C s^3t` is nonconstant and coprime to `s`. Thus the terminal argument appears salvageable by this correction, but the current source does not contain that corrected proof.

## Verdict and strict scope

**Verdict: not certified as written; one explicit algebraic error remains in the decisive final bridge.** Replacing the coordinate factor by `5+Cz` appears to repair the aligned-profile contradiction and the resulting all-pivot implication. The no-go, even after repair, is restricted to the exact aligned `(d,h,k)=(3,2,3)`, `r=s^6`, `A0=s^12`, `B0=s^18`, `G0=gamma*s^10`, `gamma!=0` profile with literal `I=C[s,t] intersect C[1/s,s+s^3t]` membership and actual nonzero constant Jacobian including both endpoint rows. It says nothing about other profiles, `q>1`, source-to-cover transfer, target-ring integrality, universal W16 exclusion, or JC2.
