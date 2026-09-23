# Independent Luna review: marked (14,21) AM-stuck quadratic exclusion

VERDICT: PASS

## Frozen inputs

- Base commit: `bc70f47eb81bd924429686c7fdc4c50a576f1903`.
- Candidate proof SHA256: `511656fcacc4837a0ce2d0f12128dfa0d350f6daba6fe7819797e3fd2ba6ccc7`.
- Candidate patch SHA256: `2ae0d796d5a4198b956364297a825697050915f39dae0d5cc064d9bd8e5b6b64`.
- I independently reconstructed the decisive valuation reduction, the quadratic-mate lemma, and its marked-chart adapter. I compared the packet with the reviewed bb4 AM1 proof, the bb3 NQ review, the Luna E1-face correction, the prior joint-mate quadratic result, and the P-only hostile submersion control.

## Reviewed scope

For the actual marked original-plane chart `C[f,u]` with `y'=f^5u+beta(f)` and reduced `deg beta<5`, assume the reviewed `(N)` and `E2` valuations and twig equations, `P,Q` regular at the same marked missing prime, `J(P,Q) != 0`, and E1 pole orders `(2,3)`. The candidate excludes the specific proper-power node face

```text
in_N P = alpha f^6 u^2,    in_N Q = beta0 f^9 u^3,
alpha beta0 != 0.
```

The proof in fact needs the stated `P` face but not the particular `Q` node face. Its source adapter is conditional on this exact original marked chart and the reviewed geometric inputs. It does not prove that every abstract row-8c twig supplies this chart, exclude the whole AM-stuck class, or settle row 8c or JC2.

## First bad bridge

None within the stated scope.

## Evidence

The twig equations give
`p2=p1+m0+z1` and `pN=3p1+7m0+7z1+4z2+z3`. With `p1=2`, `pN=14`, and nonnegative `m0,z_i`, this yields `deg_u P=p2<=3`. The prescribed N-face contains `u^2`, so the degree is at least two.

The corrected E1 residue face has the form `P=z^-2 p(lambda)+...`; the Keller leading-face identity gives `p^3` proportional to `q^2`. Factor multiplicities in `C[lambda]` therefore make `p` a square. Regularity at the same free M blow-up forces a zero of order at least two at its marked point. If `deg_u P=3`, its cubic coefficient `D(f)` has `ord_0 D>=11` from the N lower bound, while the E1 pole bound forces `deg D<=11`. Its `lambda^3` coefficient is consequently nonzero in the E1 face, giving `deg p=3`, impossible for a square. Thus `P=A(f)u^2+B(f)u+C(f)`. The double zero of `p` makes its degree exactly two; its `lambda^2` coefficient `A(z^-1)z^6` then forces `deg A=8`. The exact N face forces `ord_0 A=6`.

For the algebraic lemma, let `n=deg_u Q` and `q_n` be its leading coefficient. The `u^(n+1)` coefficient in the constant Jacobian equation is `nA'q_n-2Aq_n'=0`, hence `q_n^2/A^n` is constant. Odd `n` makes every root multiplicity of `A` even. At even `n=2m`, subtracting the appropriate constant multiple of `P^m` lowers the degree of `Q` and preserves both polynomiality and the same marked regularity. Degree zero cannot have nonzero constant Jacobian. Finite descent therefore proves `A=a^2`. Since `deg A=8` and `ord_0 A=6`, `a=d f^3(f-r)` for some `r!=0`; this gives the required simple root.

I reconstructed the generic-fibre equation. With `t=P`, `v=au+B/(2a)`, and `R=C-B^2/(4a^2)`, we have `v^2=t-R`. The variables `f,t` are algebraically independent, and `t-R` is not a square in `C(f,t)`, so reduction gives a unique `Q=E(f,t)+vS(f,t)`, with `E,S` polynomial in `t` and coefficients in `C[f,a^-1]`. Differentiating along a generic `P`-fibre, using `P_u=2av`, yields `E_f=0` and

```text
(t-R) S_f - (R'/2) S = -k/(2a).
```

Writing `S=sum s_j(f)t^j`, the top `t` coefficient gives `s_N'=0`; hence the nonzero leading coefficient `s_N` is a constant.

At the simple root `r`, if `B(r)!=0`, the formal implicit-function theorem supplies a branch `u_0` in `C(t)[[f-r]]` solving `P=t`. On that branch, polynomial `Q(f,u_0)` and `E(t)` are regular, whereas `v` has a simple pole. Thus `S=(Q-E)/v` vanishes at `r`; coefficientwise independence of powers of `t` makes every `s_j(r)=0`, contradicting the nonzero constant `s_N`.

If `B(r)=0`, then `B/a`, `R`, and `R'` are regular at `r`. Over `C(t)`, `t-R` is a unit there. A pole of order `j>0` in `S` gives the first term of the differential equation an uncancelled pole of order `j+1`, since the `R'S/2` term has order at most `j`. If `S` is regular, the left side is regular. Both cases contradict the simple pole on the right. This covers both alternatives without requiring `B(0)!=0`; the new argument correctly handles the different N-face constraint.

The adapter is consistent with the closest controls. The earlier P-only control `A=f^8` has no simple root and also has a different N pole; its global submersion therefore does not contradict this theorem. The Morrow/Ramanujam proper-power model has zero Jacobian and N poles `(6,9)`, outside the candidate. The prior joint-mate quadratic theorem handles its own `B(0)!=0` cell, whereas this proof uses the exact `(14,21)` face to obtain `ord_0 A=6` and a distinct simple root. The reviewed AM1 result leaves proper-power AM-stuck pairs open; this theorem excludes only this specified marked face. The dimension-two argument is the two-variable Jacobian equation on the quadratic generic fibre together with the marked surface twig data; it asserts nothing about the three-dimensional normalization control.

## Conditional suffix that survives

If an actual Keller source supplies the exact chart and valuations stated above, the specific `(14,21)` face is excluded. The algebraic simple-root lemma stands independently for every polynomial `Q` and every finite mate degree. No claim here makes the marked chart automatic for an arbitrary abstract row-8c source.

## Unnecessary dependencies

The proof does not use the `Q`-side N-leading form after stating the target face. It uses the reviewed AM1, E1-face, N/E2 valuation, and twig inputs only through their displayed consequences. The finite oracle and literature are not load-bearing.

## Non-claims

No universal AM-stuck exclusion, source-chart production theorem, general row-8c closure, polynomial inverse identities, or JC2 conclusion follows. The `(0,3,1)` case has a different pole pattern and is governed by the earlier joint-mate result.

## Reopening condition

To extend this result, produce an actual-source adapter for a different AM-stuck leading face or prove that the exact `(14,21)` marked chart is forced for a residual row-8c source. A different face, a different E1 pole pair, or changed dependency proof requires a separate review.
