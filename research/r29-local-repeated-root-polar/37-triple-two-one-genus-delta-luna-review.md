# R29 — Luna review of note 36 `[3,2,1]` genus/delta candidate

19 September 2026. Independent global proof audit of candidate commit
`ec0fc70135a5b91f0c809605e546275694660f09`; candidate parent/base is
`c7da95df89e52e5df6dc111e8394999cb1f3039b`.

## Frozen inputs

| input | SHA-256 |
|---|---|
| `36-triple-two-one-genus-delta-candidate.md` | `b6effa0f5a73c9f2bd1825b58989336776824b206f884b364a914c637a2b0956` |
| `check_triple_root_3_2_1_genus_delta_candidate.py` | `7eac4486b1662bb71418ad9f960f6ace1021ba871a2eb082513fbe6cae532502` |
| imported packet-13 budget checker | `a0e42faf470b2be9e22cf012527bc5b6d86193f9139b6a69f5d0ecf90cdb36d0` |

The budget-checker digest is recorded for dependency identity; the candidate
does not alter it. No dashboard files were edited by this review.

## Replay

The candidate checker exits with:

```text
PASS R29 [3,2,1] genus/delta candidate algebra
bidegree (4,6); unique u=infinity point; corner H_VV=2
corner critical value: -K*x^12+lambda*x^13+O(x^14)
dense rational Hensel replay: 2 sources x 2 K strata
corner normal forms: delta 6, branch counts 2 and 1
position-honest derivative and shared ordinary-node identities: exact
scope: supporting algebra only; global candidate awaits independent review
```

## Global bridge audit

1. **Compactification and genus.** In the literal `s=1/x` chart,
`f_K=Psi-K*s^4` has exact bidegree `(4,6)`: its `s^4` coefficient is the
monic quartic `E0-K`, and its `u^6` coefficient is one. The restrictions to
the two omitted boundary lines are nonzero (`A0` and the homogenized
`E0-K`), so no boundary line is a component. Under the assumed affine
submersion, `P-K` is squarefree: a repeated affine factor would divide both
partial derivatives. Since no `s` or `u` boundary factor occurs, the
bihomogenized reduced curve `C_K` is reduced as well. The divisor sequence on
`P1 x P1` therefore gives `p_a=(4-1)(6-1)=15`, including reducible fibers.

2. **Corner at `(infinity,infinity)`.** The checker verifies the exact local
equation and
`H(X,X^2)=X^12(-K+lambda*X+O(X^2))`, with `H_V(X,X^2)=O(X^8)` and
`H_VV(0,0)=2`. The implicit critical graph is
`V_*(X)=X^2+O(X^8)`, so the critical value has order 12 for `K!=0` and
order 13 for `K=0` because `lambda!=0`. Parameter Morse splitting gives
`Y^2+X^12*unit` or `Y^2+X^13*unit`; hence `delta_infinity=6`, with two or
one local branches respectively. No division by `lambda` is used.

3. **Horizontal components and component count.** A finite horizontal
component `u=alpha` forces `A0(alpha)=0`, so `alpha` is `a,c`, or `d`, and
also forces `P_x(x,alpha)=0`. At `d`, `P_y` has nonzero `x^4` coefficient
`A0'(d)=(h+q)^3q^2`; at `c`, it has nonzero `x^3` coefficient `m`; and at
the shared `a` chart it has nonzero `x^3` coefficient `B0'(a)=-m`. Each is
nonconstant and has a complex zero, contradicting submersion. In the
complementary chart, `B0(a)=h(bh-m)!=0`, so `a` cannot be horizontal at all.
The `u=infinity` boundary line is not a component by the bidegree check.
Thus `u` is nonconstant on every normalized component and has a pole. The
only point over `u=infinity` is the corner, so distinct components use
distinct corner branches: `R<=2`, and `R=1` when `K=0`.

4. **Normalization inequality.** For a reduced curve, the normalization
sequence gives
`15=sum genus(C_i^nu)+sum delta_p-R+1`. Therefore the total delta away
from the corner is at most `15+2-1-6=10` (and is at most 9 in the one-branch
case). This is the standard finite normalization quotient/delta identity;
the cited Stacks interfaces are applicable to the reduced projective curve.

5. **Contact-to-delta conversion.** On the smooth critical graph at `c`,
`G=4*phi-s*phi'`. If `N=I_c>=5`, choosing `K=[s^4]phi` gives
`phi-K*s^4=s^N*unit`; parameter Morse splitting then gives
`delta_c=floor(I_c/2)`. Infinite order would make the algebraic critical
component common to `Psi_u` and `G`, yielding an affine critical point for
`s!=0`, so submersion forces finite order. In the shared chart, the exact
quadratic tangent at `a` is
`s*(-m*v+C0(a)*s)`, with `m!=0`, hence an ordinary node and `delta_a=1`.

6. **Budget contradiction.** The imported packet-13 strict-transform budget
and the verified unit at `d` give `I_a+I_c=24` under submersion. For
`m!=b*h`, `I_a=2`, so `I_c>=22` and `delta_c>=11`. For `m=b*h`, `I_a=3`,
so `I_c>=21`, `delta_c>=10`, and the shared node adds one. Both exceed the
normalization bound of 10 away from the corner.

No unsupported bridge was found in this chain. The argument is conditional on
the fixed packet-13 reconstruction, the imported 24-unit budget, and affine
submersion; it is not a general q=3 or JC2 closure.

## Verdict

**PASS at the candidate's exact scope:** the compactified bidegree/genus,
reducedness, no-horizontal-component argument, corner branch/delta count,
normalization bound, contact-to-delta identity, and shared-node accounting
are mutually compatible and support the proposed exclusion of the two stated
`[3,2,1]` simple-zero allocations in the fixed normalized cell. This review
does not promote the result or claim q=3 closure.
