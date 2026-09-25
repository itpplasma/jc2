# Independent review: actual-boundary derivation lattices

25 September 2026. **PASS WITH SCOPE** for the frozen local derivation-lattice calculation and its actual-normalization intersection. The matrices, Smith exponents, commutator, and coefficient regularity condition are correct at every stated actual missing height-one prime. The intersection is exactly the image of `Der_C(A)` under evaluation on `(P,Q)`. No argument assumes that either lifted target derivation individually preserves `A`, and the rational control does not provide an original polynomial Keller pair because it fails the source-open/source-ring adapter.

## Frozen inputs

- Candidate result: `research/jobs/W16/normalization-exact-j-defect/derivation-boundary-lattice/result.md`, SHA-256 `1049853fb4941e486af7fda0b81120e060ecdf11f8782b2b25b35cd5661c718a`.
- Candidate patch: `research/jobs/W16/normalization-exact-j-defect/derivation-boundary-lattice/candidate.patch`, SHA-256 `e5851f801faee0c7bb20bf9a9f410d66129064d2c1a9d4cf8dbd83878f135206`.
- Freeze: `freeze.json` identifies base `d9de6753627dde177fcb79b293289e8f2ed78125`; this is the current checkout. Candidate and patch hashes match. The patch adds only the stated result to that base.
- The freeze's listed inputs were rehashed and match: `AGENTS.md`, the mathematical contract and rules, the multichart normalization result/review, and the shared-frame and derivation-finiteness results/reviews. I use the reviewed normalization, source-open and complete-boundary facts only as frozen carrier hypotheses.

## Local reconstruction

At a height-one point of the normal surface `Y`, the local ring is a DVR and is regular. In the completed equicharacteristic ring `O=l[[t]]`, take a separating residue parameter `z` and its coefficient-field derivation. For `M=((P_t,P_z),(Q_t,Q_z))`, inversion gives exactly

`delta_P=(Q_z partial_t-Q_t partial_z)/Delta` and `delta_Q=(-P_z partial_t+P_t partial_z)/Delta`.

The residue map of a finite map sends a height-one point to a height-one target point. Its residue extension is separable in characteristic zero, so one of `P_z,Q_z` is a unit after choosing a separating parameter. If `s` is an equation of the target divisor and `r` a separating tangential function, then locally `s=t^e u`; `r_z` is a unit and `r_t` is regular. The determinant `s_t r_z-s_z r_t` has leading term `e u r_z t^(e-1)` and its other term has order at least `e`. Changing target coordinates from `(P,Q)` to `(s,r)` multiplies by a unit. Hence `v(Delta)=e-1`, including the unramified case `e=1`.

Thus `det(M)` has order `e-1`, while `M` has a unit entry. Over the DVR its Smith exponents are exactly `(0,e-1)`. The inverse entries have poles of order at most `e-1`; for `e>1` the inverse determinant has order `-(e-1)`, so at least one entry has that exact pole order.

For `D=a delta_P+b delta_Q`, its vector coefficients in the `(partial_t,partial_z)` frame are `M^{-1}(a,b)^T`. They lie in `O^2` exactly when `(a,b)^T` lies in `M O^2`. Since the entries of `M` lie in `O`, this lattice is contained in `O^2`; its colength is `v(det M)=e-1`. Requiring vector coefficients in `t^n O^2` gives `t^n M O^2`. This is the coupled pair condition in (3), not two independent bounds on the poles of the basis derivations.

The bracket kills `P,Q`, hence `K=C(P,Q)`, and is a `K`-derivation of the finite separable extension `L/K`; it is zero. This does not use extension of either derivation to `A`. The coordinate check in (4) is consistent with this conclusion.

## Global intersection and source-regularity scope

For a coefficient pair in `A^2`, let `D=a delta_P+b delta_Q` on `L`. If it is in every local lattice, then `D(A)` is contained in every `A_p`; normality gives `A=intersection_{height-one p} A_p`, so `D(A) subset A`. Conversely, a derivation preserving `A` preserves every localization. The local-completion formulation contracts faithfully to the same condition. Therefore the displayed intersection is precisely

`G = image(Der_C(A) -> A^2, D |-> (D(P),D(Q)))`.

The map is injective because a derivation zero on `P,Q` is zero on `K` and then on finite separable `L/K`. `Der_C(A)` is finite over `A` since `Omega_A/C` is finitely presented, so `G` is finite over `R`. At primes in `X`, the Keller Jacobian makes the inverse matrix regular and invertible, giving no extra lattice condition there. At missing primes the completed lattice has colength `e_i-1`; the resulting divisorial determinant statement is local and does not assert a principal determinant or a trivial determinant line.

In particular, `(1,0)` and `(0,1)` need not lie in `G`: that would assert preservation of `A` by `delta_P` and `delta_Q`, a property not proved or used here. Closure of `G` under the bracket is just closure of `Der_C(A)` under bracket, with the coefficient formula following from `[delta_P,delta_Q]=0`.

For the control, `P=t^e,Q=z`, `x=t^-1,y=t^(e+1)z` do give `dx wedge dy=-t^(e-1)dt wedge dz` and `J_xy(P,Q)=-e`; the stated commuting derivations and lattice follow directly. But `P=x^-e` is not in `C[x,y]`; correspondingly the normalization `C[t,z]` is not contained as a ring in `C[x,y]` and `Spec C[x,y]` is not the required source open of that normalization. It is a valid rational local control for the displayed identities and a valid warning against a local-only contradiction, not a polynomial Keller source.

## Verdict

No invalid bridge found under the frozen actual-normalization and source-boundary hypotheses. **PASS WITH SCOPE**: the first-order lattices and their simultaneous intersection are compatible with the existing `Der_C(A)` module. The packet identifies a missing source-global restriction; it proves neither such a restriction nor `A=S`, nor any source exclusion. The rational control fails exactly the source-ring/open adapter needed for a Keller pair, so it must not be promoted as a counterexample.
