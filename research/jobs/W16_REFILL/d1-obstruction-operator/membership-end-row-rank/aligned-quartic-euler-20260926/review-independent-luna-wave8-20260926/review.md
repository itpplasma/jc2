# Independent review: aligned quartic all-patch exclusion

26 September 2026. **The aligned-profile exclusion checks, including the final formal-coordinate contradiction.** The all-pivot converse is exact, and the vector-field/root-count proof excludes every complete source pair on the specified aligned profile. This is a scoped no-go only.

## Independent reconstruction

For fixed `P`, the finite basis of `I_(q-1)` parametrizes all remaining coefficients of `Q`. If `F` is a nonzero difference of two candidates and `j=deg_t(F)`, the leading coefficient of `U_P(F)` is `h*(j-q)*A0*f_j` at degree `p+j-1`; it is nonzero and this degree is at least two. Hence projection to degrees at least two is injective. Appending `[t]U-tau*S` and the actual endpoint rows `C1=0`, `C0=kappa` gives a full-column-rank affine system: the high rows kill the `Q` correction, the strictness row kills `tau`, and the `C0` row kills `kappa` in the homogeneous system. The union of all maximal-minor patches with their augmented compatibility minors and strict opens is an exact converse. Every patch point reconstructs the same complete source pair and retains both actual endpoint rows, so no selected pivot or its zero locus is privileged.

For the aligned `(3,2,3)` profile, the normalized field has `E(P)=2P`, `E(Q)=3Q`, and divergence `5`. Literal chart substitutions give `deg b<=3` and `c=-b3` without assuming invariance of the membership ring under `E`. At each equilibrium, `P=Q=0`; since `J(P,Q)=kappa!=0`, `(P,Q)` are local coordinates and `DE` is conjugate to `diag(2,3)`. Thus every equilibrium has determinant `6`.

For `s!=0`, `F=0` gives `t=-b/a`; substitution into `G` yields the displayed `q(s)` and the equilibrium determinant identity `-q'(rho)/rho=6` at each nonzero root. If `b0!=0`, `q(0)=-2b0^2`, so all roots are nonzero and simple. Degree at least three is impossible because `q'+6s` has degree below the number of distinct roots and vanishes at all of them. Degree two forces `q'+6s=0`; its degree-three coefficient gives `b2=0`, after which the degree-two coefficient `50/9` contradicts the required `-3`. Degree one yields `(b1,b2)=(0,0)` or `(-5,0)`, with determinant values `-25/2` or `-50`; degree zero is incompatible with the displayed coefficients.

For `b0=0`, `q=s^2R` and `R` cannot be zero identically, since every nonzero `s` would then give an equilibrium with determinant zero. On the full `s=0` fibre, if `b1=5,b3=0` the fibre consists of equilibria with determinant zero; if `b1=5,b3!=0`, the restricted polynomial eigenfunction equations force `s|P,Q`, contradicting `kappa!=0`. Otherwise a fibre equilibrium forces `b1=beta in {2,3}`. Each nonzero root of `R` satisfies `-sR'=6`. If `deg R=n>=1`, `sR'+6-nR` has degree below `n` and vanishes at all its roots, hence is identically zero. At zero this gives `6=nR(0)=-n*beta*(beta+5)<0`, impossible. Thus `R` is constant; the remaining coefficients give `b2=b3=0` and `c=0`.

## Formal-coordinate check

For the remaining field and `z=s^3t`, direct differentiation gives

```text
E(s)/s=beta+Cz,     E(t)/t=5-beta-2Cz,
E(z)=z*(5+2*beta+Cz)=z*w,     w=L+Cz, L=5+2*beta.
```

Therefore `E(w)=Czw`, and with `U=s/w`, `V=t*w^2`,

```text
E(U)=beta*U,     E(V)=(5-beta)*V.
```

The Jacobian is exactly `J(U,V)=L`: writing `x=Cz`, the determinant simplifies to `((L-2x)(L+3x)+6x^2)/(L+x)=L`. Also `U^3V=z/w`, so the inverse is

```text
s=L*U/(1-CU^3V),     t=V*(1-CU^3V)^2/L^2.
```

Since `L=9` for `beta=2` and `L=11` for `beta=3`, these are formal coordinates at the origin. In the `(U,V)` coordinates, the positive weights are `(2,3)` or `(3,2)`. The only nonnegative solution to `beta*i+(5-beta)*j=beta` is `(i,j)=(1,0)`, so the formal eigenspace of weight `beta` is exactly `C*U`. The corresponding nonzero polynomial output (`P` if `beta=2`, `Q` if `beta=3`) must equal `cU`, `c!=0`. Thus `wP=cs` or `wQ=cs`. This is impossible in `C[s,t]`: `w=L+C s^3t` is nonconstant and coprime to `s`, so it cannot divide `cs`. The formal-coordinate divisibility bridge is valid.

## Verdict and strict scope

**Verdict: passes for the claimed exact aligned profile.** Therefore any point on any maximal-minor patch would reconstruct a pair contradicted by the global vector-field argument, so every such patch is empty after imposing the strict nonzero-J conditions. This establishes the all-pivot implication without separate unit certificates for individual patches.

A correction to review history: the initial review draft in `review-initial-incorrect-20260926.md` incorrectly assigned linear weight `5` to `z`; its objection to the formal-coordinate step was my arithmetic error. The displayed field gives weight `5+2*beta`, as checked above.

Scope is only `(d,h,k)=(3,2,3)`, `r=s^6`, `A0=s^12`, `B0=s^18`, `G0=gamma*s^10`, `gamma!=0`, literal `I=C[s,t] intersect C[1/s,s+s^3t]` membership, complete power support, and actual nonzero constant source Jacobian including both endpoints. No other profile, `q>1`, source-to-cover transfer, target-ring integrality, universal W16 exclusion, or JC2 conclusion follows.
