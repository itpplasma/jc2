# Independent Luna review: special (4,10), I=1, literal j=9

23 September 2026. Fresh independent proof audit of the frozen candidate.

## Freeze and verdict

The review target is base commit `3b450b37f4eb5cf7e227326eb9d2e531506301ee` and candidate patch SHA-256 `940e8fb77adc5c8bb09a9a5cf0661afdba1bd05685fb4ad5c726eea0813134eb`. The candidate proof SHA-256 is `158a9328e57c81ddb828c4febd037a7eab9eb7c7ed043418c2d5e11918adc631`. I checked all 20 source entries in `inputs.json`: each current SHA-256 and each Git blob at the stated base matches. `timeout 120 python3 research/autonomous-20260923/r6-j9-cap-low/check.py` returns `PASS: all 9 twisted torus actions, Euler positive control, and slope mutation`.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** I find no invalid bridge in the exact claim that an actual plane Keller map has no complete nonempty irreducible nonproper divisor with birational polynomial normalization of exact coordinate degrees `(4,10)`, intrinsic finite excess `I=1`, and literal first odd infinity index `j=9`, under the cited reviewed source contracts. No normal-index bound is imposed. This does not prove unrestricted JC2 or any other end level, degree type, `I>=2`, or reducible-support case.

## Source admission and full-sector composition

The proof distinguishes the curve parametrization `(p,q)` from the Keller pair. The reviewed slack-one source extension applies without a coprime coordinate-degree restriction when there is a finite multibranch point. It gives the same actual source's smooth finite normalizer, sole residue-one missing `M=A1` of index `e>=2`, `mu=2e`, and isolated cusp `(2,2e-1)`. CAP-SI uses the literal parameter `u=q^(-1/10)` and first odd index `j=9`; its (4,10) application has `a=20-j=11`, with the preceding odd coefficients zero and the ninth nonzero. The same curve meets C410's `j>=5` hypothesis, hence `2e-1<=11`, so `2<=e<=6`. The reviewed all-level application excludes `e<=4`; the new source-cover calculation excludes 5 and 6. If there is no finite multibranch point, the separately reviewed node-free theorem applies to the complete irreducible A1-normalized actual divisor. These two cases exhaust the stated source claim. The cited reviews keep the cap/source interfaces explicit; this composition does not infer the cap premises merely from a curve parametrization.

## Cap and companion reconstruction

For `a=11`, `c_inf=18`, `B=4`; Bridge B therefore gives `G=gcd(e,4)`, `N=e/G`, `A=4/G`, and primitive lifted fibre `h_*=A m_M-N lambda`. At `e=5,6`, the missing cap is a genuine even-order cone. The retained-filling Euler equation is

`4b+2(t-1)+v=G-k`.

The filled cap piece embeds in the actual source `S3`; the reviewed integral-homology argument makes its first homology torsion-free and gives `b=v=0` in these even-cap cases. Thus `e=5` has `(k,t)=(1,1)` and `e=6` has exactly `(0,2)` or `(2,1)`.

The proof retains every splice torus. The reviewed source-star argument gives one edge from each raw companion to the distinguished cap piece; its other boundaries are retained solid-torus leaves. Filling those leaves regularly gives a one-boundary Seifert submanifold of the same `S3`. A leaf has degree `n_i` because its meridian is trivial and `h0=10m0+ell0` acts by its longitude. Therefore `D_i=n_i(q_i+r_i)`, with `sum L_i=N(G+k)` and `sum D_i=2e`. Integral homology restricts the companion base to genus zero with at most one order-2 and one order-5 cone. Equating its Euler characteristic to the raw `(2,5)` companion base cover, and adding one ordinary disk for each regular filled leaf, gives

`7r_i=3q_i+10-5a2-8a5`.

This arithmetic leaves the hostile local record `(q,r,a2,a5)=(3,2,1,0)` alive, as the candidate acknowledges. For `e=5`, all sheets lie in the one ordinary degree-ten companion, excluded by the reviewed even-degree ordinary-cover obstruction.

For `e=6`, the stated basis identities check directly: with `d=6m0+ell0`, `det(d,hC)=1`, and `h0=9d-4hC`. On any actual outer orbit, the commuting `H=hC` and `T=d` actions are transitive. Since `H` has 3-cycles, the orbit has size `3l`; the induced `T` action on the `l` H-orbits is an `l`-cycle, and commutation gives `T^l=H^s` for arbitrary `s mod 3`. In the `(k,t)=(0,2)` case the full sheet total forces both orbit sizes to be 3, so `l=1`; in `(2,1)` it forces size 12, so `l=4`. The literal companion fibre is `Z=T^9H^-4`. Its quotient action on the H-orbits is `T^9`, transitive because `gcd(9,l)=1` for `l=1,4`. Moreover `Z^l=H^(9s-4l)`, whose exponent is nonzero mod 3 (it is `-l` mod 3), so it is a full 3-cycle on each H-orbit. Thus `Z` is one full `3l`-cycle for every twist. This proves `q_i=1` without a zero-twist assumption and propagates the same fibre degree over every retained leaf by centrality on the connected raw companion. The Euler equation then forces `r_i=0`. For two 3-sheet companions this gives total `D=6`, contradicting `mu=12`; for the single 12-sheet companion it gives the prohibited ordinary even-degree cover. I find no missing sheet or retained leaf in these counts.

## Controls and boundaries

The j7 review confirms the same cap/star/Euler framework but has a different literal fibre exponent and different surviving local records. The j13 review separately treats `B=0` as fibre filling; it does not supply an argument imported into this positive even-cap case. The present proof computes its own slope and twist dependence. The acknowledged `q=3,r=2` Euler control is not mistaken for a cover satisfying the complete cap sheet totals. The three-dimensional normalization control has neither the actual plane-source `S3` boundary nor the rational plane-curve cusp contract; the dimension-two data doing work here are stated explicitly.

**FIRST BAD BRIDGE: none within the frozen claim and its cited reviewed contracts.** The executable is corroborative only; the conclusion rests on the written topology and reviewed source applications, not the finite checks.
