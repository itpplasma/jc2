# R9/01 same-pair coverage lemma

Status: AUTHOR PROOF at the explicitly cited reviewed-source scope. This file does not promote any repository status.

Base main SHA: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-01-foundations-20260915`.

## Statement

Let `(P_m,P_n)` be the **same** B-attaining prepared standard polynomial Keller witness supplied by H6 section 1, with `1<m<n`, `gcd(m,n)=1`, source rectangles `[0,rU] x [0,rV]` (`r=m,n`), strict upper successor, nonzero Keller constant `kappa`, and its actual starting corner of primitive normal `(rho,-h)`, `rho>h>=1`, with common face

`in_(rho,-h)(P_r)=a_r R^r`,  `R=x^r0 y^s0 prod_i(x^h y^rho-lambda_i)^e_i`,

where `r0>s0>=0` and every root multiplicity, coefficient-zero stratum and source mark is retained.

Then the reviewed H6 atlas, reviewed R7 translated bridge, and reviewed U1 normal form compose to an exact marked equivalence between this same source pair and one point of the translated complete system `U_tr(c;m,n)`. In particular:

1. no new polynomial pair is selected after the B-minimal witness;
2. no actual corner is replaced by the top vertex `T=(U,V)`;
3. the full source polynomials are reconstructible from the translated Laurent coefficients;
4. the Jacobian constant remains nonzero up to the explicit monomial multiplier;
5. both endpoint descriptions belong to the same global pair;
6. every negative, zero and positive residual row in the stated finite window is retained;
7. the translated endpoint removes U1's old original-chart opposite-endpoint existence condition, but does **not** prove H9's `AS(c;E_-)`, adapted collapse, or H10 emptiness.

## Proof

### 1. H6 is an exact marked source-to-atlas map

For the actual starting corner set

`x=z*w^(rho-1)`,  `y=w^(-h)`.

H6 section 3, independently reviewed in `controller-uniform/reviews/h6-astra.md`, proves that a source monomial `x^i y^j` maps injectively to

`z^i w^k`,  `k=(rho-1)i-hj`,

and that the exact image of the source rectangle is

`0<=i<=rU`,
`(rho-1)i-h rV <= k <= (rho-1)i`,
`k == (rho-1)i (mod h)`.

The inverse is the unique source exponent

`j=((rho-1)i-k)/h in Z_{>=0}`.

Hence source polynomiality is not inferred from deck invariance; it is reconstructed monomial by monomial. Every additional source support inequality, face coefficient and prescribed zero is transported as an equation. The same chain-rule computation gives

`J_(z,w)(F,G)=-h*kappa*w^(rho-h-2)`.

Thus the H6 map loses no source stratum and keeps `kappa!=0` explicit.

### 2. One fixed source translation supplies the actual polar endpoint

Apply the reviewed R7 bridge to the **same** source pair:

`F_r(u,t)=P_r(1+u*t^rho,t^(-h))`, `r=m,n`.

The H6 strict upper successor forces the pure highest-y row

`[y^(rV)]P_r=tau_r*x^(rU)`, `tau_r!=0`.

The bridge review `controller-uniform/reviews/r7-jc2-universal-bridge-opus.md` independently replays the resulting formulas

`deg_t F_r=rW`,
`[t^(rW)]F_r=a_r M(u)^r`,
`ord_t F_r=-h rV`,
`[t^(-h rV)]F_r=tau_r`,
`J_(u,t)(F_m,F_n)=-h*kappa*t^(rho-h-1)`.

The translation is invertible on the original polynomial coefficients. If `b_(k,ell)=[u^k t^ell]F_r`, then

`[x^i y^j]P_r = sum_(k=i)^(rU) (-1)^(k-i) binom(k,i) b_(k,rho*k-h*j)`.

This triangular binomial transform has diagonal one. Therefore every original coefficient, including every prescribed zero, is recoverable and no replacement pair or independent local endpoint germ is introduced.

### 3. U1 gives the complete two-ended normal form, not a prefix

Put

`S=mW`, `a=h mV`,
`gamma=gcd(W,r0,e_1,...,e_t)`,
`chi=gcd(gamma,s0)=gcd(r0,s0,e_1,...,e_t)`.

By reviewed U1 sections 2, 3 and 5 and the reviewed R7 deck-character selection, the same `G` has the unique form

`G = sum_(k=0)^(n chi) C_k [F^(k/(m chi))]_(t>=0,infinity)`
`  + sum_(j=1)^(n V) D_j [F^(j/(m V))]_(t<0,zero)`.

The top and bottom coefficients fix the two extreme constants; all other lower fractional modes and kernel constants remain. The residual is supported in the complete window

`-a-1 <= degree_t <= S-2`,

and the equivalent moment equations have every index

`j=-a,...,S-1`.

The Opus U1 review explicitly verifies the high and low completeness theorems and the unit-triangular residue pairing. Hence no finite prefix, generic-rank stratum or silently truncated row set replaces the full equation.

### 4. Composition and same-pair conclusion

Each transformation above is an explicit substitution with an explicit inverse marking. H6 reconstructs the source monomials; the R7 binomial inverse reconstructs the pretranslation coefficients; U1 is a normal-form equivalence for that same global Laurent pair and its complete residual. Therefore their composition takes the original B-attaining source witness to one point of `U_tr(c;m,n)` and reconstructs that marked source witness from a solution of the complete translated system.

No step after witness selection changes the polynomial counterexample being studied. In particular, the top vertex `T`, the actual starting corner, the positive endpoint and the forced translated polar endpoint are data of one source pair.

This proves the statement. QED.

## Evidence boundary

The source-witness existence/preparation is not reproved here. It is imported exactly through reviewed H6 section 1, whose independent review checks GGV v3 Proposition 4.7, Proposition 5.20, Corollary 5.21 and the starting-corner statements at their stated hypotheses for a B-attaining standard pair. Direct re-fetch of arXiv was attempted in this run but the web fetch service returned 503, so no new independent primary-source transcription is claimed.

This lemma proves neither H9 nor H10. It also does not admit the unregistered R8 assembly/R2 notes as repository theorems; they remain leads unless independently reviewed or replaced by the quoted GGV route.

## Falsifiers and controls

- `A0 != T`: retained; H6's off-top `(6,15)->(6,30)` control is compatible with the proof.
- Same-face `K1/K2`: refute the old original-chart endpoint prescription but both acquire the reviewed constant translated bottom, so they test rather than defeat this lemma.
- Completion `f+alpha*w`: fails the exact source inverse marks and therefore is not silently admitted.
- Finite-row hostile family and extreme-row control: all rows of the full residual window remain, so selected-row success is insufficient.
- Jacobian-zero compositions: remain in homogeneous endpoint spans but fail `kappa!=0`; this lemma does not exclude them by common-power data alone.
- Abhyankar control: no perfect-power conclusion is inferred from an eigenidentity alone; the common face is a separately supplied starting-corner input.

## FIRST GAP after this lemma

Audit the **front-end import** arrow in statement-faithful form: from existence of an arbitrary polynomial Keller counterexample to one B-attaining prepared standard witness, with B = minimum degree gcd (not degree sum), coprime `m,n>1`, rectangles, strict successor and the actual starting corner. Record exactly which parts are well-ordering, which are H6 author proof, and which are GGV QUOTED-CHECKED inputs. Then audit the final inverse theorem carrying all four identities.

## PERSISTENCE DECISION

FOLLOW THROUGH. Reason: the same-pair coordinate/normal-form chain is closed at the reviewed-source scope, while the two remaining assembly foundations to audit are upstream witness preparation and the downstream four-identity inverse suffix. Next executable step: build the minimal dependency ledger for those arrows and verify the final inverse transport.
