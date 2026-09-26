# Independent Luna audit: R4 r=4 marked triad and passport control

23 September 2026. Fresh independent review of the corrected frozen packet.

## Frozen inputs

- Writing base: `7a64bc9b6f2e787069f13407053c52b011b05fa5`.
- Author's observed head at freeze: `e47afe2a43f687b0220102fce94c47f7a5d4cc12`.
- Candidate patch SHA-256: `9fa8231f7262afff4bdea313abedc0fc7b3ec36d7935a5a3f71b4131d447b941`.
- Proof SHA-256: `4990fa569b3a6d41188e099f337a1953e2c15f5d2c16335568b2fd9972d017eb`.
- Checker SHA-256: `92a7aff018984954ffe6daeb412323e1c96ee521344771dc107df3601b0132e8`.

The corrected patch and all owned-file hashes match `freeze.json`. I recomputed all 14 pinned source/review dependency hashes; every one matches. Main advanced several times during the audit; at the final source check local HEAD was `4e601b78827b83f23b7fc3112a83a352ccf6854a`, while the frozen candidate and dependencies remained unchanged. I used the project proof-audit workflow and wrote only this review and the independent oracle/log in `review-luna/`.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE.** Section 1 correctly derives the common pole divisor `2E+E'` for the actual original-plane triad on the stated `mu=11, r=4` carrier, including the nonempty source components of all three marked zero fibres. The printed tuple is a valid transitive branch-cycle passport with the claimed generic and central ramification data. Its glued central curve is a legitimate abstract nodal finite cover and the stated Euler counts are correct. Section 3 gives a valid conditional source-specific next test for either contracted component.

**FIRST BAD BRIDGE:** none within that scope. No inference from the passport to a global family, the complete complement representation, a polynomial triad realization, or an actual Keller source is made. Those missing lifts remain open.

## Reconstruction and independent exact checks

For the actual carrier, the complete two-prime list gives

```text
R_y=(3-1)*2*2+(2-1)*1*4=12=mu+1.
```

The directional identity therefore leaves `(g,k)=(0,3)` or `(1,1)`; the reviewed elliptic one-polar theorem excludes the latter. The reviewed three-polar adapter applies on the same original `A2` and supplies `(A,B)=S`, `C(u,t)=C(a,b)`, `du` nowhere zero, `W=B-A`, `t=B/W`, and
`B delta(A)-A delta(B)=ABW`, with `delta=Jac(u,-)` and `delta(v)=kappa`. Thus the source transfer is to the actual carrier, not to the line-cover control.

From `A=(t-1)W`, `B=tW`, the identity gives `delta(t)=t(t-1)W`; the chain rule gives `v_t=kappa/[t(t-1)W]`. At a generic E point, `t,t-1` are units and `v_t` vanishes to order `3-1=2`; at an E' point it vanishes to order `2-1=1`. Hence `W,A,B` each have pole order two on E and one on E'. There are four points of each kind on a generic `u`-fibre: `2*deg(y|D^nu)=4` for E and `1*r=4` for E'. Since these are the only finite-normalizer boundary primes, there are no other finite-normalizer poles. Each polynomial is nonconstant and therefore has a nonempty zero divisor in `A2`.

At the three distinct poles of `v`, local differentiation gives `ord_0(v_t)=-(n_0+1)`, `ord_1(v_t)=-(n_1+1)`, and `ord_inf(v_t)=1-n_inf`. Substitution in the displayed formula for W yields zero orders `(n_0,n_1,n_inf+1)` for W, `(n_0,n_1+1,n_inf)` for A, and `(n_0+1,n_1,n_inf)` for B. Each zero divisor has degree 12, balancing the four double and four simple finite poles. Divisor uniqueness then gives (3), with an arbitrary nonzero `c(u)`; the proof correctly labels this only a function-field expression.

I independently implemented the permutations as 11-entry maps with right-to-left composition, without SymPy. The oracle checks the cusp braid, common fixed letters 9,10,11, transitivity on the first eight and all eleven letters, the stated full product and infinity cycle lengths `(5,4,2)`, total ramification `12+8`, and the central orbits of sizes `9+2` with orbitwise ramification `(5,4,7)` and `(1,0,1)`. Both RH calculations give genus zero. A deliberately mutated partner transposition joins the central orbits, confirming the oracle detects loss of the claimed split.

For the divisor calculation, the independent oracle reconstructs orders directly from `v_t` and `W=kappa/[t(t-1)v_t]`; it verifies the zero/pole degree balance for all 45 positive triples `(n_0,n_1,n_inf)` summing to eleven. At `(5,4,2)` it gives W `(5,4,3)`, A `(5,5,2)`, and B `(6,4,2)`. The command `timeout 120 python3 -B research/autonomous-20260923/sol-r4-r4-triad/review-luna/independent_oracle.py` completed with all checks passing. Oracle SHA-256 is `8c71606c76cab68dc512097aa8bb1f7bf27f002a62a2700058f042827e885f3a`; the saved log SHA-256 is `fdfc84e55d5f1afcb05df4edec7a5f26b99f2677ded7b4046390e625a80303a1`.

The central restrictions are connected rational covers by their orbit definition and the orbitwise RH calculations. Gluing the two indicated ramified points over the collided value gives a connected nodal arithmetic-genus-zero curve, finite over the v-line, with local branch degrees six and two. The cited rank-zero model checks directly: for `u=h j`, `v=h^2-2h j^3-j^6/3`, the fibre `u=0` has v-orders two and six on its axes, while `h=-j^3` maps to `u=-j^4` and `v=8j^6/3`, on a cusp. This verifies local compatibility only.

The central open components have the stated punctures in the chosen control subcase: `P1` minus two points is `C*` on the degree-two component, and `P1` minus seven points on the degree-nine component. Their Euler characteristics are 0 and -5, versus -9 for the generic `P1` minus eleven points. The resulting jump is 4; it violates none of the cited source Euler bookkeeping by itself. No assertion that this nodal curve is the central fibre of a global family is established or needed for the stated control.

Finally, in any actual realization, `(u,[B:W])` is a birational morphism because `(B,W)=S` and `C(u,t)=C(a,b)`. Of two distinct components dominating the target divisor `u=0`, at most one can induce its generic DVR valuation in the common function field; hence at least one actual component is contracted. On a contracted component t is constant, and `delta(t)=t(t-1)W` places it in `B=0`, `A=0`, or `W=0` (including t=infinity). The reviewed primitive-unit theorem then applies to either component: the C* case needs a degree-one unit, and the P1-minus-seven-points case needs its own specified degree-one unit. The packet treats both placements and does not infer that either one is impossible. In the C* case, `v=v_0+c z^2` and `delta=(kappa/(2cz))d/dz` are regular and nowhere zero on C*, so the curve-level data alone do not contradict the source derivation.

## Novelty, scope, and remaining gap

Since the candidate freeze, main has incorporated `campaign-r4-f2-highr` at commit `8c98d2f0`. Its different tuple has the same `(5,4,2)` product and, by direct computation, the same central orbit sizes `9+2`; it already supplies an existential branch-cycle control for the generic local braid/transitivity/RH data. I did not test whether the two tuples are Hurwitz-equivalent. Thus this packet's second tuple is not a new existential passport-level obstruction. Its distinct useful content is the explicit original-source `2E+E'` divisor transfer and the two-placement primitive-unit reduction for the central split. No historical novelty claim was checked.

The exact next gap is correctly left open: impose the specified primitive-unit condition, the degree-nine companion, both missing divisors, and all three marked fibres simultaneously in the original polynomial identity, or construct a control satisfying that original-plane contract. The abstract passport determines none of those polynomial embeddings. The complete-complement relation is also not supplied. The result excludes no R4 source and proves no inverse identity for unrestricted JC2.

## Dependencies and limits

All frozen upstream reviews are reused at their unchanged hashes: the `r=3` actual-source adapter; the all-coordinate directional ramification theorem; the elliptic one-polar exclusion; the original-plane three-polar residue adapter; the unit/contraction review; the primitive-unit theorem; and the C3 rank-zero source note and audit. I did not reopen those proofs or audit the cited historical novelty. Their scopes match the uses above; the R4 carrier provides the same actual source and complete support throughout.

**CONDITIONAL SUFFIX THAT SURVIVES:** the divisor theorem, passport arithmetic, and necessary contracted-component test remain valid independently as stated, even though they do not provide a global Keller source.

**UNNECESSARY DEPENDENCIES:** the earlier R4 `r=3` contradiction is needed only to establish the surviving carrier range `r>=4`; the passport arithmetic and valuation derivation for the exact `r=4` case use only the actual `r=4` carrier plus the directional and three-polar adapters. No cap filling, Orevkov smooth-branch theorem, or full complement relation is used.

**REOPENING CONDITION:** a changed frozen source/adapter or a concrete defect in the generic-fibre valuations, branch-cycle tuple, or conditional birational-contraction argument.
