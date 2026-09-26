# Independent review: v4 corrected content-fibre block

**VERDICT: PASS.** The exact v4 result withdraws the v3 full-fibre exclusion, gives both correctly specialized reversed-array rows, and leaves the same-pair full-array compatibility question open. I found no remaining use of the invalid inference from `t^w G(s,1/t)` to divisibility by `t^w` in `C[t]`.

## Freeze and hashes

The frozen base `1fa6ef28b36d8865b7d04ead0531b732a6ef8cbc` exists. `HEAD` is `445aa12b375b86c617eff43bc31569f183a6a0ec`, so review is against the exact frozen base rather than current `HEAD`. The result hash `923eee7f...`, candidate patch hash `26822cc3...`, all five input hashes, and scoped patch hash `93abd72a...` match `freeze.json`; the scoped patch digest reproduces from the binary diff against the frozen base restricted to the result and candidate patch. Full hashes are in provenance.

## Mathematical check and scope

For the fixed convention `z=1/t`, `W=t^w G(s,z)` with `G` polynomial in `z`, the v4 fibre rows are correct. If `P(a,t)=0`, then `J=P_sQ_t=kappa`; the factors are nonzero constants in `C[t]`, so `Q(a,t)=ct+e`, `c!=0`. Reversal gives `B(a,z)=z^(q-1)(c+ez)`, and the exact power identity gives `G(a,z)=z^(w-h)(c+ez)^h`.

If `Q(a,t)=0`, then the exact Jacobian row is `-P_tQ_s=kappa` (with no `lambda`); both factors are nonzero constants, hence `P(a,t)=ct+e`, `c!=0`. Reversal and the exact power identity give `G(a,z)=-lambda*z^(w-k)(c+ez)^k`. The signs and exponents are correct.

The retained filter gives `d>=3`. With `K=max(h,k)>=3`, the stated coprime estimate `L=hk-h-k>=K-2` is valid: equality holds when `min(h,k)=2`; otherwise `L-K=(m-2)K-m>0` for `m=min(h,k)>=3`, using `K>=4` when `m=3`. Therefore `w-K>= (d-1)(K-2)>0`, so both specialized rows are polynomials. The result correctly says this supplies no contradiction and leaves compatibility with the remaining same-pair power, Jacobian, endpoint, and membership rows unresolved.

The v4 scope is exact: it blocks the proposed marked content-root separator, leaves `Pi=1` as the separate no-content boundary, and claims no source admission, universal coverage, or W16/JC2 conclusion.
