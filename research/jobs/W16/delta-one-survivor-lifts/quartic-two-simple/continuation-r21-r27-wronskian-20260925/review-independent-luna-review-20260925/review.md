# Independent review: quartic R21–R27 Wronskian reduction

25 September 2026. **Disposition: PASS WITH SCOPE; verifier runtime unresolved.** The pointwise same-array recurrence and the conversion of R21–R27 to the displayed differential identity are algebraically correct for both marked fibers. The frozen inputs, artifacts, and worktree patch digest match. I did not find an existence or exclusion result: this is a reduction only.

## Independent reconstruction

At the marked fiber, write `f=A/A0=1+2z+...+f8*z^8` and `g=B/B0=1+5z+...`, with `z=t^-1`. The common-power rows are coefficients of `g^2-f^5`. Corrected R2 at `lambda=1` is `g2=(5/2)f2+15/2`, which is exactly the coefficient of `f^(5/2)` at degree two. For every `3<=m<=20`, the new `g_m` occurs in `g^2` with coefficient 2 and nowhere else in that row; induction therefore forces `g_m=w_m`, where `w=f^(5/2)` is the unique formal branch with `w0=1`. The free `C(a+2)` in the reviewed second-layer family makes `f2` arbitrary, without changing this recurrence argument.

Set `W=sum_(i=0..20)w_i z^i`. For `21<=m<=27`, omitted coefficients enter the row as

`[z^m](W^2-f^5)=-2 sum_(j=21..m) w_j*w_(m-j)`.

Inductively, R21–R25 targets zero force `w21=...=w25=0`. Here `c=G0/B0^2=1/(2^52*3^13)`. R26 target `c` gives `w26=-c/2`; R27 target `(57/16)c` gives `-2(w27+5w26)=(57/16)c`, hence `w27=(23/32)c`. This confirms the sign/index conversion.

The formal branch satisfies `2fw'-5f'w=0`. With `E=w-W`, it follows that `L=2fW'-5f'W=-2fE'+5f'E`. For coefficient `z^n`, a tail coefficient `w_j` contributes `(5i-2j)f_iw_j` with `i+j=n+1`. Thus the coefficient factor is `7i-2(n+1)`. Below degree 20 the coefficients vanish since `W` agrees with `w`; at degrees 20–24 they vanish under the seven row targets. At degree 25 only `i=0,j=26` survives, giving `-52w26=26c`. At degree 26 the surviving terms are `-54w27-47 f1 w26`; `f1=2` gives `(131/16)c`. Finally `deg L<=27`; the only candidate degree-27 term is `(2*20-5*8)f8*w20=0`. Therefore the displayed polynomial identity follows, and conversely its coefficients at 20–26 recover exactly the seven tail targets (with the lower coefficients already zero by the formal-power construction).

The independent binomial expression is also structurally valid: in `f=r^2+D`, `deg r<=4`, `ord D>=5`, so `r^5`, `(5/2)r^3D`, and `(15/8)rD^2` have degree at most 20. Terms with `D^6` start at degree 30. Thus degrees 21–27 can only come from `(5/16)D^3/r-(5/128)D^4/r^3+(3/256)D^5/r^5`; truncating each reciprocal to the indicated order suffices. Both marked cases use the same `x=2`, hence the same normalized `A_i/A0`, `B_i/B0`, `G_i/B0^2`, and targets; this is pointwise equality, not a shared global coefficient array.

## Verification, freeze, and limits

All six input digests and both artifact digests in `freeze.json` match. The sorted new-file diff reconstructed under the stated convention has SHA-256 `03e65878202a90488bd0a148fae90cbdb6edfe715b807e2cead8dfa162d33ec8`, matching the freeze. Frozen base `725ef601136afdfaea48d952acb33f8f2c8a91b4` exists; current checkout `b0570961b84f500bc7c2e01f92714d3a2ed9152a` is later. The shared worktree contains many unrelated edits and untracked files; none were changed by this review.

I launched the exact verifier command multiple times. Each call exceeded the 30-second execution window without returning output; the script is CPU-bound during symbolic expansion (observed at approximately 100% CPU). The script prints only after all assertions, so I cannot report its exit status or a completed PASS. The frozen command is therefore independently audited algebraically but its advertised exact-verifier run remains pending. No candidate file was changed.

Scope remains the two pointwise fibers at `x=2`. The result neither solves nor rules out the identity for any `f2,...,f8`, realizes values by common global arrays, checks remaining membership rows/endpoints, nor establishes profile-wide, W16, or JC2 conclusions.
