# Independent review: W16 delayed first-forcing coupling

**VERDICT: PASS WITH SCOPE.** The coefficient identity (3) follows from the frozen same-pair equations and the reviewed moving-coordinate normal form. It is exactly the Kummer exactness condition already obtained by the global filter. The packet therefore completes the former first-forcing task of identifying the first cross-order relation, but it does **not** complete the current queue task: no incompatibility beyond that filter, and no full-array control, is supplied.

## Freeze and provenance

- Declared base `7c5a216578e7f41fe57226079e6d3c55d95c809a` exists and is an ancestor of checkout `638e6689db33b17fec5a14e9947e5e32feec6b5d`.
- Result SHA-256 `1499598e8b7403b348ae0ce3689b780787bb88af7f1540f168a644fbaf276c90` and patch SHA-256 `51c0dd37a1841563ca880f9d509d34c9eb17e447b51033c1b2272855f011626b` match `freeze.json`.
- The frozen hashes for the strict-residual result/review, nonpower-rigidity result/review, homogeneous-chain result, strict-membership result/review, target, and mathematical contract match. The queue and graph hashes are the two exceptions detailed below.
- **Freeze inconsistency:** the declared SHA-256 values for `docs/queue/w16.yaml` (`a17f...b63d`) and `docs/proof-graph.yaml` (`52f1...c2f8`) match neither the files at the declared base (`b1ef...12af`, `bd5c...bd01`) nor the current worktree (`ba40...094f`, `9e12...e7b7`). I found no matching versions in reachable history. The result/patch and the other frozen inputs verify, but those two frozen-input claims do not.
- The current queue explicitly asks for incompatibility beyond global exactness or a surviving full-array control. The declared base queue asked only to isolate the first cross-order relation. The result meets the former task's mathematical objective but not the current narrowed residual.

## Mathematical audit

The three displayed polynomial identities have the stated powers and signs. From `P=t^p A(s,z)`, `Q=t^q B(s,z)`, `W=t^wG(s,z)`, `z=t^-1`, the Jacobians factor as

`J(P,W)=t^(p+w-1){A_s(wG-zG_z)-(pA-zA_z)G_s}`

and

`J(P,Q)=t^(p+q-1){A_s(qB-zB_z)-(pA-zA_z)B_s}`.

Using `p=dh`, `q=dk`, `w=d(hk-h-k)+1+delta`, and `N=p+q-1`, these give exactly the stated `z^delta` and `z^N` right sides. Dividing `W=Q^h-lambda P^k` by `t^(dhk)` gives (R), since `D=dhk-w`.

The membership formula is also exact: substituting `s=1/u`, `t=u^3c-u^2` into `t^ell` gives `u^(2ell+j)(-1)^(ell-j) binom(ell,j)` as the coefficient of `c^j`. Thus imposing its polynomiality for every indicated `j` is precisely the cited literal `I` condition, with no finite-row substitution.

For the cross-order calculation, `D+w=pk` and `z=xi*A^(1/p)` give

`X-1=xi^D [G/(lambda*A^(w/p))]=xi^D H_* exp(ell)`.

The order-zero `J_W` row gives `(G_0^p/A_0^w)'=0`; hence `H_*^p` is a nonzero constant and `H_*` is constant. The reviewed homogeneous-chain normal form has constant coefficients `C_r` for `r<delta` and the forced derivative (F) at `delta`. Therefore the coefficient at `N=D+delta` is exactly `H_*(C_delta+K_delta)`, with the lower constants retained. No condition `D>=delta` is used. Formal inversion puts this coefficient in `C(s,rho^(1/d))` because `A_0^(1/p)` is a scalar multiple of `rho^(1/d)` and all other array coefficients are in `C(s)`.

Differentiating and substituting (F) yields

`X_N'=-(h*kappa/(p*lambda))*A_0^((delta-w)/p-1)*B_0^(h-1)`.

The exponent of `rho` is `h*((delta-w)/p-1)+k*(h-1)=-1/d`, so this is `c_*/rho^(1/d)` with `c_* != 0`. The displayed example `rho=s^3(s-1)`, `d=2`, `g=2/s^2` satisfies `rho*g'+(rho'/2)g=1`, confirming that the relation itself is not a universal obstruction. It does not solve the full array.

## Scope and disposition

No bad bridge was found in the coefficient derivation. The result establishes a necessary exactness condition and coupling, not the requested residual incompatibility: its own relation (3) is explicitly the already-reviewed condition, and its example demonstrates a profile passing that filter. Nor is there a full-array control satisfying (R), all of both Jacobians, and every membership row. The current `first-forcing` task therefore remains open. No chart admission, literal `C[P,Q]` integrality, W16, or JC2 conclusion follows.
