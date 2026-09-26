# Independent review: first shifted slice, quintic-root (2,3)

**Disposition: PASS WITH SCOPE.** Exact first-row identities and support claim pass. This is a row-level narrowing only; it gives no conclusion on full-array existence or obstruction.

## Frozen inputs and reproducibility

- Declared base: `076d0bf1797653416cadda9ff5985bb9656c5cfa` (present in object database).
- Candidate artifacts match `freeze.json`: `result.md` SHA-256 `4462efb9093d72f3a303e397fc3a48d64c344c0897d6e4a5edc45ed6c5f14166`; verifier `3fd37f12aee3708003d6d21671c3e480c2df00a36c8b7abc40fa1db9782fdffb`; candidate patch/worktree patch `9ca4621c49c80e75b4a49695e935c5337d8cd8044846c1d851f03f0acc346a36`.
- All frozen predecessor hashes checked against the supplied checkout: project/rules, quintic-root parent, shifted-power-precut result/freeze/review/erratum/verifier, E-row control result/freeze, and later-row result/freeze match their frozen values. The cited shifted-precut conclusion for (2,3) is `A1=0` or `ord_x(A1)>=5d/2+ceil(5d/6)`; the controls explicitly leave shifted rows, membership, and endpoints open.
- HEAD is `5da28be119c8afb80f635b8c156c632b2e59416b`, not the frozen base; candidate files are untracked. Review uses the exact patch digest above and does not rely on unrelated dirty state. No candidate files were changed.

## Mathematical reconstruction

Set `p=2d`, `q=3d`, `w=d+2`, `D=5d-2`. The power identity in the reviewed shifted arrays is `Q^2-lambda P^3=t^w G(s,t^-1)`, whose highest coefficient is `g_w=G_0`. Since `qh=pk=6d`, shifted index `D` is ordinary `t` degree `6d-D=d+2=w`. Thus its ordinary coefficient is exactly

`sum_{i+j=w} b_i b_j - lambda sum_{i+j+k=w} a_i a_j a_k = g_w`.

The sums are over ordered indices, so convolution multiplicities/sign are correct. This is the `R_D` row, with no omitted multiplicative factor.

For `J(P,W)=P_s W_t-P_t W_s`, the product rule gives `J(P,Q^2-lambda P^3)=2Q J(P,Q)` (the `P^3` term cancels). With `J(P,Q)=kappa`, the identity is `2 kappa Q`; its `t^w` coefficient is `2 kappa b_w`. Direct coefficient extraction on the left gives

`sum_{i+j=w+1} (j a_i' g_j - i a_i g_j')`.

To compare with the shifted row, put `A_i=a_{p-i}`, `G_j=g_{w-j}`. Its index condition is `i+j=p-1`; substituting `r=p-i`, `ell=w-j` yields `r+ell=w+1`, and weights `w-j=ell`, `p-i=r`. Hence it is precisely the stated `E_(p-1)` coefficient, including the sign and derivative weights. The right index in the shifted row is `B_(p-2)=b_(q-(p-2))=b_w`, as claimed.

For even `d>=6`, `w+1=d+3 < p-1=2d-1`. `R_D` therefore involves only ordinary coefficients through `w`; `E_(p-1)` involves `a_i` through `w+1`, `g_j` through `w`, and right-hand `b_w`. None has `a_{p-1}=A_1` directly. The `g_j` remain derived from the same `P,Q`; this is not a free-array construction.

## Scope and verifier

The text correctly retains all higher-power coefficient vanishing through the full identity, the original-`s` membership rows (including their coupling to higher coefficients), and both lowest-`t` endpoint equations. It does not claim that these two rows solve the membership/endpoint bridge, extend to all shifted rows, yield a survivor, or prove an obstruction. It keeps root `x=s-a` distinct from carrier coordinate `s`, and limits the result to selected chart, even `d>=6`, and `(h,k)=(2,3)`; the stated nonclaims for `(3,2)`, other charts, source admission, literal integrality, and JC2 are appropriate.

Exact replay of the frozen command succeeded:

`PASS: exact raw-convolution checks for R_D, E_(p-1), and the Jacobian product identity; d=6,8,10`.

The verifier is an arithmetic/indexing check on fixtures, not a uniform proof; the uniform support bound follows from the displayed index inequality. No defect found within the stated scope.
