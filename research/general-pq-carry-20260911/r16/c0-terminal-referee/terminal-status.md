# R16-C0 hostile terminal referee

Date: 2026-09-17. Checkpoint 9: new R17 continuation audit.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous checkpoint: `922c74c0a2a6991a517e6f8eb689f54c36cf590e`.

## Terminal contract

PROOF requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, explicit `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian, and independently verified noninvertibility. No audited result below meets either terminal contract.

Each result receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Requested producer delta and provenance

**DUPLICATE — the ten producer refs named in the R16 review prompt remain deleted after the recorded consolidation, and their consolidated mathematical tips remain the checkpoint-8 audited tips.** No new requested-R16/R15 packet was published under those refs. Supporting R15 P1/P2/X1, R14 X2 and HC2 pins are unchanged.

Current `main` is `b895864b5c5b5189b9f1c0e55a553522dedbd8c9`. Relative to checkpoint-8 main `8176093bf1f9687b69b1d4e2d674e2fcad58d0c3`, it adds only three PLAN status lines launching the R17 sparse-support CAS campaign. This is **DUPLICATE** as mathematics, but it exposed six live R17 continuation branches directly attacking checkpoint-8 blockers, so those new published packets were audited rather than ignored.

## New original-plane results

**INDEPENDENT-PASS — weighted-Wronskian gap, R17 Astra `c7b5936fe66879c9f5bb8be32f7290d38776475a`.** For coprime `r,s>1` and a polynomial Keller pair with `deg_x P,deg_x Q>=2`,

`C=s Q P_x-r P Q_x`

cannot lie in `C[y]`. The zero case factors through common powers over `C(y)[x]` and cannot have constant Jacobian. If `C=c(y)!=0`, specialization at every zero of `c` gives exactly one zero coordinate on that source line and `c'(a)=r*kappa` or `s*kappa`; the partial-fraction residue identity excludes `deg c>=2`, and the exact curl/leading-coefficient equations exclude constant and linear `c`. Consequently, when `deg_x P=ru`, `deg_x Q=su`,

`deg_x(Q^r-P^s) >= (rs-r-s)u+2`,

with the analogous y-bound. This is a necessary lower bound, not the missing upper bound for RNS.

**INDEPENDENT-PASS — arbitrary-rank one-block cyclic termination, same Astra head.** For `d>=2`, nonconstant `f in C[x]`,

`P=x+f(x)y^d`

has no polynomial Keller mate of any degree. The review reconstructed the original field `C(p,x,y)` with `y^d=(p-x)/f(x)`, the character-one projection, and the exact scalar equation

`d f(p-x) q_x-[f+(p-x)f']q=-kappa f`.

Finite-pole analysis forces a rational solution into `C(p)[x]` and gives `d*deg_x(q)=deg(f)-1`; original polynomiality forces `q in C[p,x]`, whose highest-p row instead gives `d | deg(f)`. The contradiction is all-rank. The sharp rational family remains a nonpolynomial control.

**INDEPENDENT-PASS — cyclic multi-row closure, same Astra head.** For `d>=2`, every polynomial Keller pair with `P in C[x,y^d]` is

`P=a x+B(y^d)`, `Q=(kappa/a)y+h(P)`, `a!=0`,

and is a polynomial automorphism. The external input, Gwozdziewicz's 1993 one-line injectivity theorem, was checked at its stated algebraically-closed characteristic-zero hypotheses. The source line `y=0` is injective because `P(x,0)=a x+b`; applying the theorem also to the character-one projection forces that projection to be a scalar multiple of `y`. The explicit inverse

`Y=(a/kappa)(V-h(U))`, `X=(U-B(Y^d))/a`

satisfies all four identities separately. This excludes arbitrarily many cyclic lower rows, not arbitrary primitive mixed support.

**INDEPENDENT-PASS — complete rational one-block classification and componentwise gluing obstruction, same Astra head.** The same `P=x+f(x)y^d` admits a rational constant-Jacobian mate iff

`f=c(x-a)^(k d+1)`, `k>=1`.

The explicit rational primitive is retained in the original field. On the special fibre `P=a`, its order-k polar coefficient vector is `(0,kappa*B*tau_1,...,kappa*B*tau_d)` with `B!=0`, hence is non-diagonal across actual affine components. Adding `h(P)` shifts all components equally and cannot make the mate polynomial. This is componentwise original-source information, not aggregate residue or an FE theorem.

## New RNS exclusions

**INDEPENDENT-PASS — complete three-lower-monomial component exclusion, R17 RNS solver current head `33fc0c55acf2032217619ddd3f0a7e680143f7c7`.** If a component has northeast monomial `x^a y^b`, `a,b>=2`, and at most three nonconstant lower monomials, it has no polynomial Keller mate of any degree. The key normalized mixed case

`P=x+y^d+x^a y^b+c x^i y^j`

was reconstructed from the native critical equations. For `D=a j-b i !=0`, reduced exponent compatibility gives the exact one-variable eliminant

`C t^h(i d t-j)^m-(b-a d t)^n=0`.

Its root count produces an actual affine critical point except precisely the repeated case `d=b`, `a` even, `i=a/2`, `j=b`, `c=+/-2`; there the literal U2 source-line lemma applies. The `D=0`, axis and zero-coefficient strata were retained. Therefore any RNS survivor needs at least four nonconstant lower monomials in EACH component after constants.

**INDEPENDENT-PASS — four coupled resonance chains, R17 constructive head `190f2384a92868d7dea15e771c042b59792f03d8`.** For unequal positive `a,b`, `K=x^a y^b`, a pair supported on the four chains `1,x,y,xy` over `C[K]` with nonzero constant Jacobian must be affine. Extreme grading forces constant projective directions in the x and y columns; a constant target change aligns them; the next two unique grades kill the `xy` chains; the remaining Jacobian forces the surviving x/y coefficients to be constants. This is an all-length family theorem, not rectangular coverage.

**INDEPENDENT-PASS — whole-cluster arbitrary-block theorem, R17 arbitrary-rank head `f7847086c1bced4256bab30366d9df0bdf971b2e`.** For nonconstant `L in C[z]`, `L(0)!=0`, nonconstant `F in C[h]`, and arbitrary `D in C[x]`,

`P=y F(y L(xy))+D(x)`

has no polynomial Keller mate, with no degree bounds. For nonconstant `D`, the complete critical norm over all roots of the native critical polynomial has a forced pole and no possible zero under the no-critical-point hypothesis, contradicting the divisor of a rational function. Repeated roots, `F(0)=0`, monomial blocks and zero intermediate coefficients are retained. Constant `D` is handled by the literal lowest-weight/source-line argument. No arbitrary mixed remainder is absorbed into this theorem.

**NEGATIVE-CONTROL — mixed remainder criticality does not extend automatically.** The same arbitrary-rank packet gives an exact polynomial obtained from its no-mate family by a legal source shear whose mixed `R(x,xy)` remainder destroys all affine critical points. Thus `D(x)` cannot simply be replaced by arbitrary `R(x,xy)` in the critical-point proof; the particular example is still excluded only because the inverse shear legally returns it to the proved family.

## New edge preprocessing and Poisson residual

**INDEPENDENT-PASS — complete RNS edge parametrization and first two x-edge equations, RNS solver `33fc0c55acf2032217619ddd3f0a7e680143f7c7`.** The highest-x equation gives unique monic `a(y)` with `p0=a^r`, `q0=beta a^s`, and the highest-y edge gives the analogous `b(x)`; the overlap corner is subtracted exactly. The first lower row for

`d1=r q1-beta s a^(s-r)p1`

is `u a d1'-(su-1)a'd1=0`, including its full power-kernel stratum. The independently reconstructed second row, after the exact correction `T2=R2-(su-1)/(ru)a^(-r)p1 R1`, is

`u a T2'-(su-2)a'T2=0`.

All terms other than `a^(s-2r)p1^2` are polynomial, so for `r<s<2r` one obtains the genuine repeated-root valuation condition

`a^(2r-s) | p1^2`.

This does NOT imply `a|p1` for repeated roots; the packet's explicit partial system is a valid hostile control against that promotion. Lower coupled rows remain open.

**AUTHOR-PROOF — multiplicity-four Poisson first-root exclusion, constructive head `190f2384a92868d7dea15e771c042b59792f03d8`.** The packet claims an all-degree valuation contradiction for bottom depths `(-4,-6)` when the common root `h` is nonsquare and has a multiplicity-four zero, closing the integrated first-root `h=w(w-1)(2w-1)^4` system even with arbitrary positive support. The valuation strategy and terminal pole-order mismatch are coherent, but this referee run did not independently rederive every formal-series coefficient and final syzygy, so the result is not promoted beyond AUTHOR-PROOF. It still supplies no bracket-one pair.

**EXACT-COMPUTATION — bounded RNS module certificates and producer regression suites.** The RNS packets publish exact full-rectangle `Q[c]` certificates and large assertion counts; Astra publishes 1583 exact checks; arbitrary-rank publishes 657. Their artifacts were inspected, but the complete suites were not independently replayed in this checkpoint. Finite certificates remain finite.

**OPEN — R17 conductor/gluing.** `worker/r17-conductor-gluing-20260917` at `8e937851b1a7b1d32459a65ddb6ada155bdd065e` contains a working contract and predictions only; it supplies no proved conductor-to-unit-index theorem.

## Terminal compositions

| Composition | Label | Hostile result |
|---|---|---|
| U3 coverage + U4 divisibility + strict termination | OPEN | Requested R16 inputs are unchanged. The original-plane U5/R17 route now excludes major cyclic, sparse, four-chain and whole-cluster sectors, but arbitrary coupled RNS support is still not excluded. Fixed-surface positive JD/static plane coverage also remain absent. |
| G1 finite-end + P1 componentwise data | OPEN | Universal individual finite-end unramifiedness remains unproved. The new rational one-block polar vector is a scoped componentwise obstruction, not universal FE. |
| D1 zero different | OPEN | No new theorem makes the actual finite normalization stable or the different a unit. |
| P3 attachment exclusion + P2 guarded dictionary/coverage | OPEN | No new theorem supplies actual-plane universal contracted-attachment impossibility or selected finite-image `c_E>=2` exhaustion. |
| HC3 residual obstruction + U4 induction | OPEN | The new multiplicity-four first-root exclusion is at most AUTHOR-PROOF here and does not cover all original two-root/composite regimes. JD remains an output, not an assumed premise. |
| X3 actual bracket-one pair + X2 decoder | OPEN | No actual bracket-one pair was published; the decoder cannot activate. |

The direct RNS frontier is materially narrower: a survivor must evade the cyclic and whole-cluster families, have primitive mixed support, have at least four nonconstant lower monomials in each component, evade the four-chain grading obstruction, satisfy the Wronskian power-difference lower bounds, and satisfy the new repeated-root edge valuation constraints. None of these facts proves arbitrary rectangular RNS empty.

## Checks executed and review boundary

This checkpoint used current authorized GitHub refs and exact files, reconstructed the decisive algebraic equations above, and independently checked the external one-line theorem at its exact hypotheses. No complete producer CAS suite, repository-wide gate, Lean build or formal proof was run in this referee turn. Producer-reported assertion counts and cluster certificates are recorded only as EXACT-COMPUTATION. No rational control was promoted to a JC2 counterexample and no family theorem was promoted to arbitrary coverage.

OPEN