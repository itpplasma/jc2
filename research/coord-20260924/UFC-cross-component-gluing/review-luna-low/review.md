# Independent low-level review: UFC cross-component gluing no-go

**Verdict: PASS WITH SCOPE for the stated formal valuation/scalar no-go.** I find no arithmetic or logical defect in the claimed failure of the normalizer-membership bridge. The packet shows that the cited scalar constraints and valuation-norm identity do not, by themselves, contradict its formal tuple. It does not exhibit a global surface carrying the tuple or an actual polynomial Keller pair. That limitation is essential and is stated correctly.

## Frozen provenance

The requested base commit `a99d5e72bc0ca305f18965869800ec6827d91f5d` resolves. The candidate result hash is exactly `8be9ed7c8ff011fa5de210cb64da6cd89152f04ee9d5721a1c72b1a71dce3eb1`, as recorded in `freeze.json`. The source proof/review files G08, G09, G10, G10b, and G10d listed in the freeze match their pinned hashes at that base. The coordinator notes that PLAN/frontier/idea-triage/proof-graph were refreshed after the shared branch advanced; those context hashes therefore do not equal their blobs at the original base. The exact reviewed source artifacts do match, as does `docs/full-normalization-ruling.md`. I left the candidate and authoritative files unchanged.

## Normalizer intersection and valuation membership

For a normal noetherian domain, Krull's height-one intersection is
`A = intersection_{xi in X^(1)} A_xi`. Here `U=Spec S` is an open subset of `X=Spec A`; height-one points in `U` give precisely the height-one localizations of `S`, whose intersection is `S` since `S=C[x,y]` is normal. The remaining height-one points of `X` are exactly the generic points `eta_i` of the irreducible components `Z_i` of `X\U`. Hence, inside `L`,

`A = S intersect intersection_i O_{X,eta_i} = S intersect intersection_i V_{Z_i}`.

This uses the actual complement of the finite normalizer. Target-polar and auxiliary completion divisors are not points of `X^(1)` merely because they occur on a compactification resolving `P,Q`; they cannot be appended as membership tests without an additional source theorem identifying their valuation rings with restrictions imposed by actual primes.

The identity-control is decisive and correctly applied. For the identity pair `P=t, Q=z`, the normalizer is `A=S=C[t,z]` with no missing primes. On the completion `P1_z x A1_t`, the section `z=infinity` belongs to `H_P`, and its DVR has `v(z)=-1`. Intersecting `A` with that DVR would discard the regular element `z`, so this completion valuation cannot be a universal normalizer-membership test. This directly falsifies the proposed bridge before any G10b profile is invoked.

## Norm identity and tuple arithmetic

For a finite separable extension of function fields with normalized divisorial valuations, the norm order is
`v_W(N(t)) = sum_{V|W} f(V/W) v_V(t)`. The packet correctly distinguishes these valuation ramification indices `r(V/W)` from G08's finite-map indices `e_i`; only the actual missing component `Z` carries `e_Z=4` in the Euler budget.

The displayed branch data satisfy both the norm orders and degree totals:

- Over `D`: `(r,f,v(t))=(4,1,-1),(1,1,+1)`, so the weighted order is `-1+1=0`, and `sum rf=4+1=5`.
- Over each target infinity: `(2,2,-1),(1,1,+2)`, so the weighted order is `-2+2=0`, and `sum rf=4+1=5`.

Thus all three listed orders are consistent with a unit norm and total degree `mu=5` at the level of these numerical constraints. The packet does not claim that the branch tables alone construct a function-field extension with all these valuations.

The polar-degree identities also check. On either target infinity, `sum q_C d_P(C)` (or symmetrically `sum p_C d_Q(C)`) is `2*2+1*1=5=mu`. For the signed order sum, `R_P^sgn=1*2+(-2)*1=0`, and the right side of G08 (6) is `mu+(-1)*2+(-3)*1=0`. The same holds for Q. The signed nonpositive completion branch is essential here; dropping it would alter the identity.

The source-coordinate pole-degree arithmetic agrees with G08 (7): for P, the actual-prime term is `m_Z f_Z n_P(D)=1*1*2=2`; the positive-m polar term is `u_E d_P(E)=(-1)*2=-2`; and the nonpositive-m branch contributes `-q_C d_P(C)=-1`, giving `2+5-2-1=4`. For Q the calculation is `3+5-2-1=5`. The curve `D: Q^2=P^3+1` has coordinate-map degrees 2 and 3 as stated. The Euler scalar is `mu=1+e_Z=1+4=5`.

## Compatibility with reviewed profiles

The formal orders satisfy the G08 polar relation: on `E`, `u=k+m+1=-3+1+1=-1=m-q`; on `C_P`, `u=-2-2+1=-3=m-q`; symmetrically for `E'` and `C_Q`. For the G10b failure pattern, `alpha=beta=1`, `M=1`, `q=2`, so `delta=q-M=1` and `0<delta<=min(alpha,beta)=1`. Also `-v_E(xy)=2=q`, meeting the reviewed product-floor condition while still having `u=-1`. This is precisely why the product floor does not force the individual linear-coordinate sign.

G10b's Le–Weber survivor permits a one-component noncritical polar divisor `E` distinct from a strong common dicritical. It does not force `deg(P|E)=1`; G10d and its review correctly identify that distinction and allow the formal degree-two choice. The separate `D` with degrees 2 and 3 is compatible with the stated strong-common-dicritical necessary conditions. The G09 local rational control is not a polynomial Keller source, and the candidate does not use it as one. Nothing in the cited PASS-WITH-SCOPE results supplies the missing global adapter from these completion valuations to actual height-one primes.

## First defect, scope, and surviving pieces

No first invalid bridge occurs within the claimed conclusion: the formal numerical assignment defeats an argument deriving a restriction from only the listed norm and scalar equations, and the identity model defeats valuation membership on all completion divisors. The first unsupported extension would be to infer that the formal tuple is jointly realized by an actual finite normalization/surface or by an actual Keller pair; the candidate explicitly disclaims that inference.

Preserve the exact Krull-intersection statement, the valuation norm formula, all displayed scalar calculations, and the identity-control as a no-go for completion-valuation membership alone. Retire only the proposed normalizer-membership gluing inference. A source-specific theorem linking these completion valuations to actual primes could add constraints and remains open. No G09 sign theorem or JC2 conclusion follows.
