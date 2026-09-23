# Independent Luna review: one-prime singular R5, t=2 composition

## Freeze and scope

Reviewed the frozen candidate at base `cfc6e0915d2db4322cc1991bc7ce360f79e82db5`.

- `proof.md` SHA256: `9b73c34b76bbb0b07b90007bf64739ea0e061899aa6630b526fa68c883dc478c`
- `candidate.patch` SHA256: `2cbf5f5a2d9982ee1a958042db8352acf40897a4dcd50c6efd2e2dfab82914da`
- All nine direct dependency hashes in `freeze.json` match the checked-out files.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.**

**REVIEWED SCOPE:** Actual plane Keller sources with one missing prime, singular normalizer, complete irreducible non-special coprime `(r,s)` end (`2<=r<s`), and the actual pulled-back Seifert piece `V0` with two genuine cone orders. Residue degree one is imported from the independently reviewed Theorem R. Within this scope the candidate excludes the source at every degree and positive loss. This is not a conclusion for multiple missing primes, special or reducible ends, or unrestricted JC2.

**FIRST BAD BRIDGE: none found.** The source remains the same marked normalizer throughout. In particular, the end fibre used to obtain the degree-one meridian/fibre intersection is the actual `T(r,s)` fibre on the marked boundary torus; it is not transferred from a local cusp or arbitrary JSJ piece.

## Reconstruction

Theorem R supplies both `f(M/C)=1` and trivial action of the positive regular end fibre `h_t` on every sheet. On a large circle in the normalized end, away from finite exceptional values and the singular point, the torus over the sole missing component therefore has degree `e` (one tangential sheet and normal index `e`). The primitive lifted regular fibre closes after one turn and maps to `h_t` with degree one. Since the target fibre has unit meridian intersection, the covering intersection formula gives `|m_M.h|=1`. This is the needed E1 relation on the actual marked torus.

The quotient chart and actual source compactification give `S3=V0 union P_M`, with `P_M` the marked solid torus and `partial W_Y=V0(m_M)`. In the core basis, `m_M=x beta+g lambda`, `h=c beta+d lambda`, and the transfer over the connected degree-`mu` exterior gives `rs*x=mu*c`: transfer of the target meridian consists of the single `e`-cycle meridian `m_M` plus retained meridians, which die after the retained fillings. Primitivity and `g>=2` give `x,c,d != 0`.

The signed Euler calculation is consistent. The two fillings of the same Seifert piece have absolute Euler difference `g/|d|`; using `E(S3)=-1/(cd)` and `E(partial W_Y)=-mu/(rs)=-x/c` yields `|1-xd|=g|c|`. With `delta=xd-gc` equal to `+1` or `-1`, this is `|1-xd|=|xd-delta|`; the negative sign would force `xd=0`. Thus `xd-gc=1`. The Jankins--Neumann pullback rule applies on the outer Seifert boundaries, and the candidate explicitly handles the one transverse branch along a regular fibre: the local radial section extends without an additional twist. This is the same regular-branch extension reconstructed in the reviewed w9r1 argument.

For the two-cone S3 Seifert exterior, the standard classification gives the torus-knot exterior `T(A,epsilon B)`, with `gcd(A,B)=1`, `c=epsilon AB`, and `|d|=1`. The sign of `rs*x=mu*c` rules out `d=-1`, so `d=1` and `x=1+epsilon*gAB`. Lifting either target exceptional-fibre solid torus with fibre degree one gives `ka=r` (or `ka=s`), hence each lifted cone order divides `r` or `s`. Coprimality then gives `r+s>=A+B`. Riemann--Hurwitz over the two cone values and the single regular branch value gives

```text
mu(1/r+1/s)=e-1+1/A+1/B.
```

The branch value has one preimage of local degree `e` and `mu-e` unramified preimages. The missing fibre itself is regular by E1; retained fillings have degree-one meridian and fibre lattice and add only regular fibres. No additional branch value or cone contribution is omitted.

The normal disk at a smooth point of the actual `M` gives the actual two-handle trace on the source `B4`; its attaching knot is the `(g,x)` cable and its torus framing is `n=gx != 0`. The Chern pairing is `-(e-1)`, because on `Y_reg` the pullback volume form has divisor exactly `(e-1)M`, and the capped surface meets `M` once away from the quotient point. The r5-positive-loss Stein adapter and its Luna review cover the common boundary collar, resolution, differentiably trivial BdO deformation, and containment of this same embedded trace in a Stein ambient surface. The adapter's construction does not use `V0` being a solid torus; only the separate `RP3` filling contradiction in that packet does. With `n!=0`, `H^1(S3_n(K);Z)=0`, so the nonzero canonical Spin-c map factors through the trace map without a gluing ambiguity. The MPV inequality therefore applies to this actual trace.

For the cable calculation, the displayed braid is positive: its extra exponent is `q-gw=gB+epsilon>0`; `gcd(g,q)=1` makes its closure a knot. Its crossing/strand count yields the stated formula for twice the braid-surface genus. To make the genus step explicit, for a positive `n0`-braid with `L` crossings the braid surface has genus `(L-n0+1)/2` and the transverse braid has self-linking `L-n0`. The slice-Bennequin inequality gives `(L-n0+1)/2 <= g4`, while `g4<=g3<= (L-n0+1)/2`; hence this surface is genus-minimizing. Hedden's primary Theorem 1.1 states `tau=g4=g3` for a strongly quasipositive knot, and the same paper explicitly includes positive braids among strongly quasipositive knots ([Hedden, arXiv:math/0509499v1, pp. 2–3](https://arxiv.org/pdf/math/0509499v1)). Thus the positive cable has the asserted `tau`; mirroring changes its sign.

The remaining algebra is correct. For `epsilon=+1`, the MPV inequality implies `e-1<=-g(A+B)`. For `epsilon=-1`, it gives `e<=g(A+B)-1`; the transfer and Riemann--Hurwitz equations then give

```text
AB(e-1)+A+B=(r+s)(gAB-1)>=(A+B)(gAB-1),
```

which together imply `AB<=A+B`. This contradicts coprime `A,B>=2` (including the smallest pair `(2,3)`).

## Checks and dependency boundary

I reran the two existing finite checks with `timeout 120`. `check_cable_tau.py` exited 0 with the frozen output SHA256 `d288c5cf76e2ab24881c89e88001bbcd6d95230bb36945b18310178a0fdfe412`; the independent `oracle_review.py` exited 0 with its frozen output SHA256 `a35c299d69ffcde1b9ebc0ffa001de6652aa4fa716c40d6cad31df08a2b4af9d`. They check cable identification/genus and bounded arithmetic/sign bookkeeping only; they do not certify the universal topology, which is established by the displayed argument and pinned source imports.

The direct frozen inputs to the source composition, signed T2 argument, Euler rule, and Stein/MPV adapter are unchanged. The route does not use the old finite `|x|<=g` window, Hom's cabling formula, or a computed census. The controls fail at the stated source-specific inputs: the quotient germ lacks the marked source `B4` and complete `T(r,s)` end; the finite `f>1` cover controls fail Theorem R's plane Euler characteristic; the Danielewski control has no plane target end; and the `C3` control has `S5`, not the four-dimensional source knot-trace setting.

**CONDITIONAL SUFFIX THAT SURVIVES:** If an upstream actual-source collar or Theorem R producer is withheld, the marked-torus and Stein/cable contradiction remains valid conditionally on relations (1)–(6) on that same source.

**NON-CLAIMS:** The proof does not close multiple-prime, special-infinity, reducible/non-coprime, or unrestricted JC2 sectors.

## Coverage of the one-prime singular sector

Under this same source contract, the actual source splitting is `S3=V0 union_T P_M`, where `P_M` is a solid torus with meridian `beta`. The Seifert fibration on `V0` extends over this filling; the core order is `|beta.h|` when this is greater than one, and the core is regular when it is one. The fibre slope case cannot give `S3`. Since an S3 Seifert fibration has at most two genuine exceptional fibres and the filling adds at most one, `t<=2`. Thus `t=0,1` are inside the previously Luna-reviewed one-prime singular `V0`-solid-torus exclusion, and the present review closes `t=2`. There is no omitted `t>=3` or extra missing-corner pattern under the stated assumptions. This coverage statement depends on the same actual-source and non-special coprime end contract; it does not cover other R5 sectors.

**REOPENING CONDITION:** Reopen if a frozen source dependency changes, the actual boundary/collar identification fails on the same normalizer, or a source meeting this full contract contradicts one of the reviewed geometric relations.
