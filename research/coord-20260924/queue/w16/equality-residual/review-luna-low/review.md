# Independent Luna Low review: W16 lower-degree equality residual

24 September 2026. Fresh proof audit of the frozen lower-degree equality packet.

## Verdict

**PASS WITH SCOPE.** The reviewed necessary-condition derivation is correct under its frozen conditional chart hypotheses. It proves no exclusion or construction of the residual.

## Frozen object and provenance

- Candidate: `result.md`, SHA-256 `d42ccf554c2363afaa1af789e5bdeded7324a4d43fdcea4f79f606481cb1fc1c`, matching `freeze.json`.
- Frozen base commit: `8c323cc2c1ef730da32a274d1510796bc0b1d03d`; commit exists. Current HEAD differs, and the candidate has no git diff against current HEAD because it remains untracked. The freeze records its exact single-file patch SHA-256 as `cd96636f7ac5a72af1f7898da28ebed9d3e38eee041854b6f7a2cfaee1c96647`; this is the pinned patch provenance.
- The hashes for the directly used W16 terminal-keyform result, its Luna review, exact-Jacobian result, and mathematical contract match the freeze. The live `PLAN.md` and `docs/proof-graph.yaml` hashes differ from their freeze hashes, as expected for worktree state that advanced; do not treat present files as the frozen copies. No plan/graph edits were made for this review.
- Scope is the selected `q_chart=1,n=3,beta=s` coefficient carrier with `S=C[s,t]`, `T=C[u,c]`, `u=s^-1`, `c=s^3t+s`, `I=S intersect T=C[t,st,s^2t,c]`, and the exact conditional premises in the packet. No source-chart admission or transfer is added.

## Reconstructed algebra and evidence

Let `M=deg_s(r)`, `w=dL+1`, and `N=deg_s(gamma)`. From the top identity
`w r' gamma - d r gamma' = C r^(L+1)`, `C!=0`, the leading coefficient on
the left is proportional to `wM-dN`. If it is nonzero, degree comparison
gives `M+N-1=d(L+1)`, hence `N=dL+d-M`. This is compatible with the
equation at the level of degrees and the leading coefficient imposes a scalar
relation; it does not force `N=ML+1`. The cancellation alternative is
`N=wM/d=ML+M/d`, impossible since `M/d` is strictly between zero and one.

**First bad bridge:** the packet says noncancellation forces `N=ML+1`; it
actually forces `N=dL+d-M`. These agree only when `M=d-1`. Thus the stated
global one-root rigidity is not established as written.

The local root-order calculation is sound: at a root of `r` of multiplicity
`m`, cancellation would require `n=mL+m/d`, impossible for `0<m<d`; otherwise
the left vanishing order is `m+n-1`, equal to the right order `m(L+1)`, hence
`n=mL+1`. Summing over distinct roots gives `deg(gamma)>=ML+v`, where `v` is
the number of distinct roots of `r`. This does not by itself imply `v=1`
without an upper bound on `deg(gamma)`. If one independently proves
`deg(gamma)=ML+1`, then `v=1`, no additional zeros occur, and substitution
gives the stated `r=a(s-s0)^M`, `gamma=b(s-s0)^(ML+1)` and
`b=C*a^L/(M-d)`.

The next-coefficient identity is correct: its only index pairs are `(p,w-1)` and `(p-1,w)` in the source Jacobian. If `r=a(s-s0)^M` and `gamma=b(s-s0)^(ML+1)` were available, then `a_p=alpha*r^h`, `b_q=beta*r^k`, and `gamma` all vanish at `s0` to orders at least two (`L>=1`). Consequently every left term vanishes there. For `h=2`, the RHS is `2*kappa*b_(q-1)` (since `b_q^0=1`), forcing `b_(q-1)(s0)=0`. Symmetrically `J(Q,W)=lambda*k*kappa*P^(k-1)` gives `a_(p-1)(s0)=0` when `k=2`. For `h,k>=3`, these RHS terms still contain positive powers of the vanishing leading coefficients and give no condition. These consequences inherit the unproved one-root premise; the coefficient identities themselves stand.

For membership, substitution is `t=u^3c-u^2`. The coefficient of `c^(D-1)` is exactly
`H_(D-1)=u^(3D-3) f_(D-1)(u^-1)-D*u^(3D-1) f_D(u^-1)`.
If `deg_s(f_D)<3D-1`, its second summand has only strictly positive powers of `u`; it cannot cancel negative powers from the first. Thus `deg_s(f_(D-1))<=3D-3`. The leading-degree hypotheses in the packet imply `deg_s(a_p)=hM<p`, `deg_s(b_q)=kM<q`, and `deg_s(gamma)=ML+1<w` if the claimed ODE conclusion holds; since `p,q,w` are positive and `L>=1`, these are strict enough for the bounds `3p-3`, `3q-3`, `3w-3`. More generally, the last implication for `gamma` depends on the disputed degree conclusion; it would follow from a separately proven bound `deg_s(gamma)<3w-1`.

## First bad bridge

The first unsupported implication is the global degree comparison in the ODE lemma: noncancellation does not force `N=ML+1` when `0<M<d`. Therefore the one-root form and the numeric value/order of `gamma` are not certified for all `0<M<d` by this packet.

## Conditional suffix that survives

- The top ODE follows from the reviewed coefficient identity.
- The cancellation case is impossible for `0<M<d` because it would require integer `N=wM/d=ML+M/d`.
- For any root of `r`, the local order relation is `ord(gamma)=mL+1` if leading cancellation is excluded locally; that exclusion follows from `m/d` nonintegral. Hence `gamma` has zeros of total multiplicity at least `ML+v`, where `v` is the number of distinct roots of `r`.
- If one separately proves `deg(gamma)=ML+1`, the stated one-root conclusion and `b=C*a^L/(M-d)` follow by substitution.
- The exact next-coefficient identities and the conditional `h=2` / `k=2` vanishing deductions remain valid under the one-root orders.
- The exact `H_(D-1)` formula and membership bounds remain valid under their explicitly stated leading-degree hypotheses.

## Nonclaims

`M=0` remains open. The packet supplies no exclusion or construction for `h,k>=3`, and no resolution of any remaining lower Jacobian coefficients or lower `H_j` equations. It is a necessary-condition calculation, not an exclusion or exact pair. No actual normalizer admission, `q>1` transfer, literal integrality, or unrestricted JC2 conclusion is established.

## Reopening condition

Repair the ODE degree step by using the actual noncancellation relation `N=dL+d-M` and testing its compatibility with polynomial solutions and the root-order lower bound `deg(gamma)>=ML+v`. Then rederive the root shape and constant only if those constraints force it. Reopen the one-root branch only after that corrected argument (or an independent bound `deg(gamma)=ML+1`) is supplied; retain all lower Jacobian and membership equations as open conditions.
