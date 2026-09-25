# Independent proof review (Luna Low)

**Verdict: PASS**, for the precise local and family-level claims in the frozen packet. This review does not promote project status.

## Exact scope reviewed

At base `b0570961b84f500bc7c2e01f92714d3a2ed9152a`, I reviewed the nonzero-`A2` low-layer locus and same-array `R2/J2/H^P_(p-2)/H^Q_(q-2)` formulas, and the claimed `R4` obstruction for the specified two-cubic first-jet family (`n>=2`, `a!=b`, characteristic zero, nonzero scalars). The local criterion is conditional on polynomial `A0,A1,...,A4`, `ord_r(A0)=6n`, and finite `nu=ord_r(A1)` at a root `r` of `A0`: `R1`–`R4` are impossible if `nu<9n/4`. This does not address other first jets or any global JC2 conclusion.

## Provenance and replay

The freeze JSON input hashes all match the pinned base, and the three artifact hashes match the current packet; the patch digest matches `worktree_patch_sha256`. In a detached temporary worktree at the pinned base, `candidate.patch` applies cleanly and recreates `result.md` and `verify_uniform_r4.py` byte-for-byte. The patch itself is the source patch and is not recreated as an artifact inside that detached tree. The exact verifier command completed under 120 seconds (15.5 s), printing PASS for `(n,a,b)=(2,2,5),(3,-1,2),(4,1,4)` and the stated residual limit. These are checks, not the proof of the uniform claims. Existing unrelated worktree changes were left untouched.

## Argument in dependency order

1. **Low-layer locus.** Expanding the literal membership rows gives `u^(3p-2)K_P(1/u)` and `u^(3q-2)K_Q(1/u)`, so polynomiality is exactly the stated degree caps. In `K_P`, terms have maximum degree `12n`; canceling coefficients at `12n` and `12n-1` forces the displayed coefficients of `A2`. For `K_Q`, the highest coefficient of `B2` is `5n(10n-1)beta=q(q-1)beta/2`, and thus cancels the top `B0` term. At the next degree, direct leading/next-leading expansion of `R^{3n}A2` and `R^n A1^2` gives the stated `[s^(3q-1)]B2`; together with the specified `B1` next coefficient and `B0` coefficient, the `K_Q` coefficient cancels. All remaining contributions lie below the cap. Since the leading `A2` coefficient `p(p-1)alpha/2` is nonzero, the locus is nonempty and forces `A2 != 0`. I independently checked the symbolic top and next `B2` formulas.

2. **Same-array `R2/J2`.** With `beta^2=lambda alpha^5`, expanding `2B0B2+B1^2` gives the `R2` coefficient `5A0^4A2+10A0^3A1^2`; the displayed `B1,B2` are the same-array solution. The corrected `J2` row has the coefficients `(w-2), (w-1), w` on `G2,G1,G0` derivatives and right side `2 kappa B1`. Substituting `G2=R^(3n)V` reduces it to the exact derivative displayed in the preceding frozen J2-transfer packet. The added `A2` primitive contributes `(w gamma/(4n alpha)) R^(n+1)A2`; its polynomiality is immediate. For this first-jet family `M=ceil((3n-3)/2)`, the inherited pole bounds clear the other terms. The arbitrary homogeneous term `cR^(3n)` is consistent with the homogeneous J2 equation.

3. **Power-row recurrence through order four.** Since `D=14n-2>4`, the coefficient equations through `z^4` of `B^2=lambda A^5 mod z^(D+1)` have not yet acquired a `G` term. Divide by nonzero `B0^2=lambda A0^5` in `C(s)[[z]]`; the unique square-root branch with constant term 1 is `(A/A0)^(5/2)`. Thus R1 through R4 force equality modulo `z^5`. The order-four coefficient is the stated binomial expansion, including `binom(5/2,4)=-5/128`.

4. **Valuation obstruction and threshold.** Let `x=s-r`. Then `ord(A0)=6n`, `ord(B0)=15n`, `ord(x1)=nu-6n`, and polynomiality of each `Ai` gives `ord(xi)>=-6n` for `i=2,3,4`. The order of `x1^4` is exactly `4nu-24n`. The other terms have lower bounds: `x4 >= -6n`; `x1*x3 >= nu-12n`; `x2^2 >= -12n`; and `x1^2*x2 >= 2nu-18n`. For `nu<3n`, `4nu-24n` is strictly below each bound (the tight comparison is the last, gap `6n-2nu>0`), so no cancellation can remove the unique lowest term. Consequently `ord(B4)=15n+4nu-24n=4nu-9n`. A polynomial `B4` is possible only if this is nonnegative, precisely `nu>=9n/4`; hence the claimed contradiction for `nu<9n/4` is exact. For the family, `M=ceil((3n-3)/2)=(3n-2)//2`; direct parity check gives `M<9n/4` for every integer `n>=2`, so it is excluded at each marked root, uniformly in polynomial `A2,A3,A4`.

5. **Row indexing.** `D+2=14n`; the convolution indices in the displayed row are correct because `B` has degree at most `q=10n`, while `A` has degree at most `p=4n`. The proposed row-only assignment only illustrates that the isolated coefficient row can be matched without `B_q`; the packet explicitly disclaims it as a prefix solution. It does not affect the R4 proof.

## First bad bridge

None found in the stated scope. The proof-critical uniform bridge is the valuation comparison in item 4; its strictness uses `nu<3n`, and the resulting negative order requires the sharper `nu<9n/4`. The packet states both conditions correctly.

## Conditional suffix

If a same-array polynomial prefix with this first-jet family satisfies R1–R4 and all stated low rows, the derived contradiction shows no such prefix exists. More generally, for any first jet at a root with `nu<9n/4`, no polynomial R1–R4 prefix exists, independent of later coefficients. For `nu>=ceil(9n/4)`, this local test supplies no conclusion; other roots can still obstruct.

## Non-claims and reopening condition

No claim is made about first jets outside the stipulated family, the residual local order range, later power/Jacobian/membership rows, endpoint completion, chart admission, source transfer, W16 promotion, or JC2. Reopen this review if the coefficient-array convention or low-row equations change, if nonpolynomial coefficients are admitted, or if a new argument purports to extend the R4 obstruction into the residual range or to other first jets.
