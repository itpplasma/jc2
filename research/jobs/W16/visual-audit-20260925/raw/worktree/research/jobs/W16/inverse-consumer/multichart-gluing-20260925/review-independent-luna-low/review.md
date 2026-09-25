# Independent review: multichart gluing

## Verdict

**PASS WITH SCOPE** for the normalization-ring identity, conditional on the
reviewed common-cover theorem in the frozen inputs. The argument correctly
identifies the source-polynomial intersection with the integral closure of
literal `R` in `K`. It does not establish `A=S`, produce a new source
obstruction, or advance source completeness or JC2.

## Cover and algebra audit

Use the common frame and notation of `shared-linear-frame/result.md`: `L` is
the lcm of the actual `q_i`, `E=K(z)`, `z^L=x`, and `w_i=z^(L/q_i)`. The
normalization `Yhat` of `Y=Spec(A)` in `E` is finite over `Y`; over
`X=Spec(C[x,y])` it is `Spec(C[z,y])`. Each admitted chart lifts to an open
`U_i=Spec(T_i)=Spec(C[t_i,c_i])` with `t_i=1/z` and
`c_i=z^((L/q_i)n_i)y+beta_i(z^(L/q_i))`. The common-frame result supplies
the crucial cover: `Xhat` together with deck translates of these `U_i`, for
every actual missing prime, covers `Yhat`. Finiteness here comes from
normalization in the finite extension `E/K`; the chart-open assertion uses
the reviewed quasi-finite birational map to the normal restricted
normalization. I find no missing cover hypothesis within that cited result.

For `h in S`, membership in every `K intersect T_i` means its image in `E`
is regular on each selected chart. Since `h` lies in `K`, the deck group
`Gal(E/K)` fixes it. If `h` is regular on `U_i`, deck invariance makes it
regular on each translate of `U_i`. It is already regular on `Xhat`, as the
pullback of a polynomial on `X`. The stated cover therefore makes `h` a
global section of `Yhat`, hence an element of `B`, integral over `A`.
Because `h in K` and `A` is integrally closed in `K`, `h in A`.

Conversely, `A subset S`: an element of `A` lies in `K` and is integral over
`R subset S`, while `S=C[x,y]` is normal. Such an element is a global
function on `Yhat`, so restricts to the source open and all chart opens; in
particular it lies in each `K intersect T_i`. This proves
`A = S intersect (intersection_i (K intersect T_i))`.

The `K intersect T_i` qualification is necessary when `q_i>1`, since
`T_i` lives in `E`, not generally in `K`. The pole calculation is also
correct: `x=u_i^(-q_i)=t_i^(-L)`, so `x` is not in `T_i`. This is consistent
with `x` being regular on the source open but not global on `Yhat`; it does
not imply `x notin A` by itself. The equality then shows `x notin A` under
the stated nonempty-boundary chart hypotheses, and hence `A != S`.

The claim that `A` is finite over `R` additionally uses the standard
finite-normalization fact for finitely generated `C`-domains and the finite
field extension `K/Frac(R)`. Both hold for an actual plane Keller pair:
the Jacobian condition makes the map dominant and generically finite, and
the rings are finite type over `C`. They should remain explicit if this
argument is detached from the Keller-pair setting.

## Scope and disposition

The identity computes the standard normalization `A`; it does not show
`A=S`. Membership of `P,Q` is automatic because they lie in `R subset A`,
and the reciprocal `u_i` is not a source-field global function. Thus the
stated limitation is accurate: no source-completeness or JC2 conclusion
follows without a further specific producer/consumer or a proof `A=S`.

## Freeze and hashes

- Base commit exists and equals the current `HEAD`:
  `770d870f66b58c6869f3ddec12554760425113af`.
- `result.md` matches frozen SHA-256
  `39a9c697493fd4766f6198eee52c757c57e8047f9ce70272d836c98e0b1312fb`.
- All 12 paths listed under `freeze.json.inputs` exist and match their
  recorded SHA-256 digests.
- The candidate patch is reproducible as
  `git diff --no-index --binary /dev/null <packet>/result.md`: its SHA-256 is
  `ee25e5caae97d600ea84079cf61988b00d9bf5a5fbf6d62c58333f404de75702`, and
  `result.md` is 5206 bytes, matching the frozen digest and byte count. The
  frozen initial tracked-worktree patch cannot be reconstructed from this
  checkout: `HEAD` is the base, while the shared worktree contains unrelated
  dirty changes. I did not alter those changes.
