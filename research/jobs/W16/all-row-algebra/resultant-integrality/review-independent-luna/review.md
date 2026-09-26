# Independent review: W16 all-row resultant/integrality

**Decision:** Correct as a scoped no-go for every fixed finite prefix of the stated Jacobian and retained-curve coefficient tests. It does not prove an exact-J source pair exists, rule one out, or supply a full-tail source obstruction. Do not promote the W16 parent from this packet.

## Freeze and replay

The declared base commit `5dbb226b9f7143bef11317388d5f2f844c87bd3f` exists. The declared input patch digest reproduces exactly (`c862952e...9026b6`), as do the hashes for the result, checker, graph and queue inputs, and the remaining listed source inputs. The frozen result and checker hashes match. One provenance hash is malformed: the listed SHA-256 for `research/lane-depth/W16/all-row-algebra/resultant-integrality/freeze.json` is `40d9...6966e22...`, while the actual file hashes to `40d9...696e22...` (one extra `6` in the declared digest). This is a bookkeeping mismatch in a cited prior freeze file; that file's current content is intact and the mismatch does not affect the result/checker freeze.

Replayed `python3 research/jobs/W16/all-row-algebra/resultant-integrality/control-check.py`: passed, reporting `m=2: D=5, d0~X^5, first boundary index=5, J=1+O(s^4)` and `m=3: D=8, d0~X^8, first boundary index=8, J=1+O(s^6)`. These are exact checks only for those two values. The general-m statements below rely on the algebraic derivations in the result, not extrapolation from these checks.

## Independent algebra audit

For arbitrary polynomial coefficients, expansion of `Phi(s,P,Q)=0` gives exactly
`sum_{i=0}^{min(r,n)} [s^(r-i)]d_i(P,Q)=0` for each `r>=0`; in the tail this is a compatibility condition on the earlier coefficients and source jets. Expanding `P_s Q_t-P_t Q_s` gives the stated `J-N` equation. The two terms involving the newest jets are
`(N+1)(P_(N+1)Q_0' - Q_(N+1)P_0')`, which verifies `J-N'` including its sign and factor.

At `s=0`, differentiating the image relation in `s` and `t`, and using `J_0=det((P_1,Q_1),gamma')=kappa`, yields `grad d_0=(-Q_0',P_0')d_1/kappa`. Substitution in the `r=1` Phi row makes its left side `d_1(1-J_0/kappa)=0`. Thus the first row adds no condition. If `d_0` has multiplicity at least two along the retained curve, its gradient vanishes there and the normal identity forces `d_1` to vanish there as well; the stated multiplicity qualification is necessary.

For the controls, put `x=k-1=s^2t`, `p=k(3k-2)`, and `q_m=(k-1)S_m`. The expressions `P=s p(k)=(s^3t+s)(3s^2t+1)` and `Q=tS_m(1+s^2t)` are literal polynomials in the specified generators of `I`. Direct differentiation gives
`J=pS_m+x p S_m'+2x p'S_m`; substituting the finite geometric sum for `S_m` gives `1-(m+1)(v/a)^m` for every integer `m>=2`. Since `v(1+s^2t)` has order two and is nonconstant, this determinant is nonconstant but has the exact constant-J prefix claimed whenever `2m>L`.

The eliminant argument is also valid for general m. `deg q_m=3m-1=D`; the two roots `0,2/3` of `p` have distinct `q_m` values `-1/4,-m/4`, so the degree-two extension `C(k)/C(p)` is reduced to degree one by adjoining `q_m`. Hence the image equation is irreducible. In the product over the two roots of `p(k)=A`, the `q_m(rho_1)q_m(rho_2)` term has nonzero `A^D` coefficient, while the terms involving `B` have lower A-degree, proving `deg_A H_m=D` and constant leading coefficient. Specializing at `A=0` gives the stated two linear factors in B. Consequently `s^D H_m(X/s,s^2Y)` is polynomial, has nonzero `s^0` term proportional to `X^D`, and at `X=0` its first nonzero s-degree is D because `H_m(0,0)=c_m m/16 !=0`. This proves the unbounded first coefficient index for all m, not merely the two checked cases.

Given a fixed prefix length L, choose m with `2m>L` and `3m-1>L`. The whole prefix of Jacobian rows agrees with J=1, and each `d_i` through i=L is divisible by the retained-curve equation X, while the full determinant remains nonconstant. Thus every proposed separator using only those fixed-prefix data fails on this literal-I family.

## First missing source-side implication and scope

The recurrences are exact coefficient identities, but the packet does not derive a nontrivial implication from the **entire** source-side system `Phi(s,P,Q)=0` plus `J_(s,t)(P,Q)=kappa` that constrains the complete `d_i` tail or excludes/constructs an exact-J pair. That all-order/global implication is the first missing bridge. The control family establishes only that no fixed finite prefix of the listed Jacobian rows and `d_i|_Gamma` divisibility tests suffices. It says nothing against an invariant that depends essentially on the unbounded tail or the full polynomial identity.
