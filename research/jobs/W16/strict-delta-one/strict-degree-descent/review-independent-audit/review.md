# Independent audit: W16 strict delta-one degree descent

**VERDICT: PASS WITH SCOPE.** The frozen no-go argument is valid under its selected-carrier hypotheses. It rules out the proposed residual as a generator-preserving replacement and rules out strict decrease of the fixed maximum t-degree under a polynomial source automorphism preserving the target ring. It does not solve the full delta-one coefficient system, exclude W16, or resolve JC2.

## Freeze and scope

The candidate `result.md` digest is `af64bfcfb254d0830fa620ef813615089f77070b89467812704e188e9a9f3f2b`; the candidate patch digest is `da78440e32489b35e00f592a6b79836e151e368735ab12ccc931a45a4ab7f227`. Both match the candidate's `freeze.json`. The recorded base `7c5a216578e7f41fe57226079e6d3c55d95c809a` resolves in Git. All 13 input hashes in that freeze were recomputed against their named worktree files or recorded Git object; every hash matches. The historical degree review was read at its recorded object `4101a003b05439a75cbe456d4a66ee21128dd6df` and matches its recorded hash.

Scope is conditional on `S=C[s,t]`, the selected carrier `I=S intersect C[u,c]` with `u=1/s`, `c=s^3*t+s`, one unchanged `P,Q in I`, `J_(s,t)(P,Q)=kappa in C*`, and the reviewed strict leading data `p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`, `d>=1`, with nonzero leading coefficients. It is only the `q_chart=1,n=3,beta=s` selected chart. No chart admission, `q_chart>1` transfer, full coefficient-system exclusion, full W16 result, or JC2 conclusion follows.

## Residual and exact ring failure

For `lambda=beta^h/alpha^k` and `W=Q^h-lambda P^k`, direct bilinearity and the chain rule for the Jacobian give

```text
J(P,W)=h Q^(h-1) J(P,Q)=h*kappa*Q^(h-1),
```

because `J(P,P)=0`. Since `P,Q` lie in the ring `I`, so does `W`; hence `C[P,W]` is contained in `C[P,Q]`.

If the reverse inclusion held, then `Q=F(P,W)` for a polynomial `F` in two variables. Differentiating gives

```text
kappa=J(P,Q)=F_Y(P,W) J(P,W),
1=h F_Y(P,W) Q^(h-1).
```

Here `Q` is nonconstant (its t-degree is `dk>0`), so `Q^(h-1)` is a nonunit in the domain `C[s,t]`. The last equality is impossible. Thus `Q` is not in `C[P,W]`, equivalently `C[P,Q]` is not contained in `C[P,W]`; the reverse inclusion is proper. This proves the precise failed inclusion in the candidate. It also explains why `I`-membership of the residual does not establish preservation of the target ring. The claimed strict drop `deg_t(Q^h)=dhk` to `deg_t(W)=d(hk-h-k)+2` is only a cancellation from a power to a residual, not a degree-lowering generator change preserving `C[P,Q]`.

## Source automorphism to target automorphism

Let `phi` be a polynomial `C`-automorphism of `S` with `phi(R)=R`, where `R=C[P,Q]`. Nonzero constant Jacobian implies `P,Q` are algebraically independent, so `R` is a polynomial algebra on these two generators. Restriction gives a `C`-algebra automorphism `phi|_R:R->R`; therefore there are polynomials `F,G in C[X,Y]` forming a target-plane polynomial automorphism such that

```text
phi(P)=F(P,Q),  phi(Q)=G(P,Q).
```

This is the needed source-to-target bridge, and it follows from setwise preservation of `R`; preservation of `I` is an additional condition not needed for the bridge. Although `phi` can move `s`, no coefficient-field action issue arises: the induced target automorphism has coefficients in `C`, and base change makes it an automorphism over `C(s)` as well. Its evaluated outputs are exactly the source images above, whose t-degrees are measured over `C(s)`.

The nondividing-degree lemma is applicable to this target automorphism. The positive degrees are `p=dh` and `q=dk`; neither divides the other because `h,k` are coprime and both exceed one. The cited historical review proves the needed Jung normal-form degree statement for any characteristic-zero coefficient field: for an input pair of distinct positive nondividing degrees, every target-plane automorphism has sorted output degrees componentwise at least the sorted input degrees. Its scope is target automorphisms, so it alone would not justify the source claim; the restriction argument above supplies precisely that missing implication. Consequently `max(deg_t(phi(P)),deg_t(phi(Q)))` cannot be smaller than `max(p,q)`. The fixed frame and coefficient field used by the invariant are unchanged in this comparison.

## First bad bridge and surviving boundary

**FIRST BAD BRIDGE: none found in the claimed scoped no-go.** The residual Jacobian identity and failed inclusion are exact. The source-ring-preserver restriction is a target automorphism, and the cited degree lemma applies after extending its constant coefficients to `C(s)`. The additional requirement `phi(I)=I` only narrows the class of automorphisms and cannot invalidate that obstruction.

The strict-case assumptions and formulas for `w` are inherited conditions from the frozen strict-residual packet, whose result and review hashes are among the verified freeze inputs. The degree argument does not infer existence or nonexistence of a pair satisfying the entire coupled coefficient system.

**NON-CLAIMS:** No full delta-one solution or exclusion, no exact Keller pair construction, no chart admission or transfer, no source-wide statement, no literal integrality theorem, and no W16/JC2 conclusion.

**REOPENING CONDITION:** A proposed descent must preserve `R` by an actual source automorphism (or separately prove another invariant applicable to the changed ring). A residual that merely belongs to `I` is insufficient; the displayed `W` specifically fails `Q in C[P,W]`.
