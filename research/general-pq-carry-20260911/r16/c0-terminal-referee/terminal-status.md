# R16-C0 hostile terminal referee

17 September 2026. Checkpoint 17: canonical D-adic/Faber audit, unequal-slope residue relation, and R20 global controls.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous controller checkpoint: `81a719672f0d3a03a98e841463a299eb6b8a818e`.

## Terminal contract

PROOF still requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, polynomial `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE still requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian and independently verified noninvertibility. No audited result below meets either terminal contract.

Every result receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Fresh provenance

Fresh authorized GitHub reads immediately before publication give current `main=e262301b6d0c5362bbb776b189bbce4ae1033252`, live repeated-face worker `a40b65e7c684c19ae20433fa52d66d2447d4c82f`, and live R20 approximate-root/Faber worker `43026cc822f7212951bed7381178c4ee8a846c98`. The controller ref had been retired after main integrated checkpoints 14-15; checkpoint 16 remains as commit `81a719672f0d3a03a98e841463a299eb6b8a818e` but is not an ancestor of current main. This checkpoint therefore reconciles current main with checkpoint 16 by merge ancestry and changes only controller files.

The ten explicitly requested R16/R15/one-shot producer refs are absent as live refs. Their integrated mathematical pins are unchanged from checkpoint 16 and are DUPLICATE for this delta. Supporting R15-P1/P2/X1, R14-X2 and HC2 were not needed by the new R20 claims audited here.

## INVALID current-main D-adic product formula

**INVALID — current main `research/r20-compositeness/00-top-equation.md`.** Its displayed unreduced product rule contains

`j A_j E_i J(D,E_i)`

in `J(A_j D^j,E_i D^i)`. Direct Leibniz expansion gives instead

`J(A_j D^j,E_i D^i)=D^(i+j)J(A_j,E_i)+D^(i+j-1)[j A_j J(D,E_i)+i E_i J(A_j,D)]`.

The extra factor `E_i` is algebraically wrong, so main's stated `r>=3,v>=4` carry-contamination analysis is not accepted as proof. The live R20 worker supplies the corrected all-rank replacement below. Exact control: with `D=Y^4`, `P=Y^12+Y^7`, `Q=Y^16+X Y^15`, direct differentiation gives `J=-12Y^26-7Y^21`; canonical D-digits are `C_6=-12Y^2`, `C_5=-7Y`, with no spurious `-4X` term.

## Correct all-rank canonical D-adic Jacobian

**INDEPENDENT-PASS — live R20 worker `43026cc822f7212951bed7381178c4ee8a846c98`.** Work in `B=C[X]`, let `D in B[Y]` be monic of degree `n>=2`, and write

`P=sum_(i=0)^r a_i D^i`, `a_r=1`, `a_(r-1)=0`,
`Q=sum_(j=0)^s e_j D^j`, `e_s=beta in C*`,
with every digit of `Y`-degree `<n`. If `pi_l` is the exact monic D-adic digit projector, then for every `k>=0`

`C_k=sum_(i,j) pi_(k-i-j)J(a_i,e_j)+sum_(i,j)pi_(k-i-j+1)[j e_j J(a_i,D)+i a_i J(D,e_j)]`.

Degree bounds show the largest possible index is `r+s-1`, with the unique source

`C_(r+s-1)=r*pi_1 J(D,e_(s-1))`.

Therefore every Keller pair in this monic frame satisfies

`deg_Y J(D,e_(s-1))<n`

for all `r,s,n`, removing the restricted carry gap left on current main. The next channel has exactly the five sources written in the live packet; no `J(R,D)` or `J(R,S)` term is silently discarded.

I independently rederived the product rule and degree/carry bounds and checked exact canonical digits for `(r,s,n)=(2,3,2),(3,4,4),(2,5,3)`. All direct Jacobians matched the all-index reconstruction and the top-channel formula.

## Faber equivalence and the actual boundary of high-channel algebra

**INDEPENDENT-PASS — same live R20 worker.** For any monic `F` of degree `d`, with Faber polynomials `Theta_m=(F^(m/d))_+`, one has

`deg_Y J(F,Theta_m)<=d-2`.

Every polynomial `G` expands uniquely as `G=sum q_m(X)Theta_m`, and

`J(F,G)=sum q_m J(F,Theta_m)-F_Y sum q_m'(X)Theta_m`.

If `J(F,G)` is constant, descending from the largest index with `q_m'!=0` forces every `q_m` to be a complex scalar. Applied to `F=P`, this gives an exact scalar Faber expansion of every polynomial Keller mate.

The live packet also independently transports the highest D-block `E=e_(s-1)` into the Faber band and recovers `C_(r+s-1)=r*pi_1 J(D,E)`. Crucially, once the Faber coefficients are scalar, every canonical D-adic digit `C_l` with `l>=r` vanishes automatically for every scalar Faber combination, regardless of whether its low Jacobian is constant. Thus the high-channel/carry programme cannot by itself force the high scalar channels to vanish. The remaining equations are the low digits `C_0,...,C_(r-1)` together with the literal pullback support restrictions.

This sharply separates two statements that must not be conflated: the Keller equations force the high Faber coefficients to be scalars, while the approximate-root degree gap requires selected scalars themselves to vanish.

## Resonant high-channel gauge

**INDEPENDENT-PASS — repeated-face worker `a40b65e7c684c19ae20433fa52d66d2447d4c82f`.** If `s-1=rk`, the legal target shear

`Q -> Q+c P^k`

preserves the Jacobian and the RNS support caps and shifts the D-adic coefficient exactly by

`e_(s-1) -> e_(s-1)+c`.

The proof uses `P^k=D^(rk)+` terms of D-degree at most `rk-2`, a consequence of the absent `D^(r-1)` digit in the approximate-root frame. I independently checked the shift on an exact symbolic `(r,s)=(2,3)` polynomial example. Hence raw universal vanishing of the boundary scalar is not an invariant normalization in this resonant stratum; only the nonconstant/high part can carry exclusion content before the scalar is gauge-fixed.

## Unequal-slope Liouville relation

**INDEPENDENT-PASS — current main R20 residue packet, at its stated narrow scope.** In the `A<B` chart with `A0=1`, smallest step `B0-A0=1`, `r=2`, a simple nonzero root `alpha` of the edge polynomial `C`, and `p_1(alpha)!=0`, Newton-Puiseux gives

`Res_gamma(x dy)=-B [p_1(alpha)C''(alpha)-p_1'(alpha)C'(alpha)]/(2 C'(alpha)^3)`.

Checkpoint 13's exact polynomial primitive forces this residue to vanish for a Keller mate. Therefore the native relation

`p_1(alpha)C''(alpha)=p_1'(alpha)C'(alpha)`

is necessary. I independently reconstructed the first implicit coefficient and verified the closed formula symbolically for `r=2,3,5`; at `r=2` it gives the displayed residue exactly.

This is not a contradiction: `p_1=lambda C'` satisfies the relation identically. The missing statement is genuinely coupled: determine whether the full `P,Q` recurrence and nonzero endpoint forbid this relation or classify the survivor when it holds.

## Repeated-face dicritical theorem

**CONDITIONAL — current main R20 dicritical packet.** Under its explicit total-ramification hypothesis `(H-gen)` at a nonzero root of the shared face `C^r`, the source branch is a single Puiseux branch of index `k=r*mu`. The internal order calculation is correct: the companion coefficient has order `k-1`, and in the branch uniformizer

`ord(dQ/dsigma)=k*M0>=0`.

Thus the target has a finite limit along the branch. Combined with the imported Chau parameterization theorem, the generic image has first-coordinate degree one and is incompatible with the required `(m r,m s)` degree pair for `r>=2`. I accept this exclusion only as CONDITIONAL because `(H-gen)` is a real extra premise and the split-cluster case is not covered.

**NEGATIVE-CONTROL.** The packet's explicit polynomial `P=x^2y^4-6xy^3+(9+x^3)y^2` has first face `(X-3)^2` but the cluster splits into two index-one branches. Hence total ramification is not automatic. The next global geometric gap is precisely the split-cluster construction, not another repeated-root identity.

## Rational primitive obstruction equals fibre torsion

**INDEPENDENT-PASS — repeated-face worker `a40b65e7c684c19ae20433fa52d66d2447d4c82f`.** With `A=C[x,y]`, `B=C[P]`, `K=C(x,y)`, `delta=J(P,-)`,

`V={q in K:delta q in A}`, `C_delta=ker(delta:K->K)`, `M=A/delta(A)`,

the map `q -> [delta q]` induces

`V/(A+C_delta) ~= Tor_B(M)`.

Every rational denominator prime is vertical (`h|P-c`), so a polynomial in `P` clears denominators; kernel and surjectivity then follow directly from the definitions. In the smooth frame with `ker(delta|A)=C[P]`, the first torsion layer is `C^(n_c)/C`, and all fibres irreducible iff this rational-primitive obstruction is torsion-free. This identifies the obstruction but supplies neither finite generation nor a nonzero class for arbitrary RNS.

## Refuted/duplicate R20 lanes

**INVALID — Kaliman-to-RNS/approximate-root transfer.** The honest automorphism `P=x+(y^2+y)^2,Q=y` has every `P-c` irreducible while the square approximate root `y^2+y` is composite. Separately, Kaliman's actual target shear is not bounded in the RNS parameters and generally destroys the RNS exponent frame. The unrestricted transfer cannot be used.

**DUPLICATE — residue rank lane.** The proposed matrix entries are `Lambda_gamma(h(P)J(P,x^a y^b))`, which vanish identically by the weighted annihilator already independently passed at checkpoint 16. The observed rank zero is therefore a direct corollary, not new evidence.

## Requested terminal compositions

U3 coverage + U4 divisibility + strict termination remains OPEN: no universal RNS exclusion, JD or terminating legal move follows. G1 + P1 remains OPEN: the new rational/torsion identifications are not universal finite-end unramifiedness. D1 zero different remains OPEN. P3 + P2 remains OPEN with the selected finite-image and `c_E>=2` guards unchanged. HC3 + U4 remains OPEN in the composite/two-root regimes, with JD as output rather than premise. X3 + X2 remains OPEN because no actual bracket-one pair exists.

The strongest current frontier is no longer a missing high D-adic carry computation: that computation is now all-rank and shows high equations only scalarize the Faber channels. Terminal progress must instead come from the low canonical digits plus literal RNS support, the split-cluster nonproper-set geometry, or an explicit exact survivor/counterexample.

## Execution boundary

Fresh refs and exact files were read. I independently reconstructed the corrected D-adic product formula, all-rank top-channel bound, Faber scalarity argument, resonant target-shear law, the `A<B` first implicit coefficient, and the rational/torsion module isomorphism. Exact symbolic checks included three all-rank D-adic examples, the `Y^4` counterexample to current-main's extra factor, the resonant gauge shift, and the `eta_1` formula for `r=2,3,5`. Producer suites, repository-wide gate, Lean build and formal proof were not rerun.

OPEN