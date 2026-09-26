# Composition review: bb1-r6-sp-producers (SP1, SP3, SP4 for I=1 at any infinity type)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for the SP1/SP3/SP4 composition (producer s.1-2). Section 3 (3<=e<=9 for (4,6)) also passes; its e>=3 step is QC (Domrina 2000).
- CLAIM REVIEWED: F is an actual polynomial Keller map with mu>1. Its complete reduced nonproper divisor C is irreducible, has finite normalization A1, and has I=1, at any (n1,n2). Then N>=1, and SP1 (Y smooth, Y\X=M=A1, no isolated omissions), SP3 (one missing prime, f=1, a=e>=2) and SP4 hold, together with mu=2e and one (2,2e-1) cusp.
- STATUS: INDEPENDENT-PASS-WITH-SCOPE (reviewer). Scalar oracle is ECS: scalar_oracle.py and scalar_oracle.receipt.txt.
- BASE: dceb9de8. Candidate research/coord-20260922/bb1-r6-sp-producers/proof.md, sha256 d40881e8f44cda26, committed in 4b13d585 and unchanged since. Inputs were re-hashed at base: 01-source-extension.md 50f7eaac9a864824 and node-free-exclusion.md 44121edffac84f0a are equal to their review freezes. CAP-SI proof.md 20cbeb70aa677dd3 is equal to the review-opus freeze.
- CELL: FA/08-09 R6(a'), "SP1/SP3 producers at special infinity", I=1 part. This is CAP-SI FIRST GAP item (ii) and review-opus s.4 (iv).
- MECHANISM: an actual-source count at a multibranch point (01 s.2), then Kummer germs and cusp normalizer germs (01 s.3). The N=0 branch goes to NODE_FREE_EXCLUSION.
- DEPENDS-ON: review-luna-full-8037da93 s.1-2 (PASS-WITH-SCOPE for 01 s.1-3); review-node-free-694ae756 (PASS-WITH-SCOPE); review-source-index-663c97d4; review-global-line-51b82ecf s.A, s.C, s.D; C/126; C/201-202; C/287-288; C/31.
- CONTROLS: see s.4.
- FIRST GAP: none in this scope. Downstream, the gap is R6(b) for the (4,6) I=1 class. SP1/SP3 for I>=2 at special infinity and for reducible C stay OPEN.
- AUTHOR != REVIEWER: I wrote none of the reviewed files. No subagents were used.

## 1. Clause match: 01 s.1-3 against the Luna review and its inherited hypotheses

The Luna review freezes the same 01 bytes (50f7eaac...). Its scope is set by hypotheses, not by an infinity type: "under the reviewed actual-source/C126/C287 hypotheses and the independently reviewed local-cover input". I checked each hypothesis that scope inherits for a coprime or infinity dependence.
| input (who reviewed it) | hypotheses | degree or infinity frame? |
|---|---|---|
| C/126 (Luna PASS) | normal finite Y, X smooth and etale, no isolated omission, full SNC boundary, Z connected, H1(Z;Q)=0 | No. With X=A2, Z=S3. The tree argument uses A=phi*L_inf, which is nef and big, with no degrees. C/126:35 says "Neither step requires ... coprime-degree". |
| C/201-202 (Luna PASS) | open source, no isolated omission | No. "Infinity" there means the SOURCE line at infinity of P2. |
| C/287 s.2 with C/31 (C/288 PASS) | complete divisor, A1 components, connected mu-cover | No. C/287:116 records "arbitrary singularities and nonprimitive infinity". |
| source-index s.1-4 (IPWS) | C/126 + C/287 hypotheses, one connector frame | No. The one bound that mentions degrees, I<=min(deg)-1, is not used by 01. |
| cusp local cover (global-line review s.C) | mu=2e, one residue-one prime, n_cusp=1 | Local only. The "N>=1 ordinary nodes" in that review's scope enters only through the equality, and Luna s.1-2 re-covers the equality for arbitrary contacts. |
| BGV Thm 11.2(5) (global-line review s.A, QC) | affine normal Y containing A2 with irreducible complement | No. The review states: "No hypothesis ... about a coprime coordinate-degree pair". |
So the producer's s.1 table holds line by line. The 01 s.4 sentence that "special/noncoprime infinity ... not disposed of by (4)" is about the end-to-end exclusion, which needs SP2 and the cap. It does not restrict s.2-3, and the Luna review s.1 says so: "no unreviewed conclusion about ... special infinity is used".

## 2. Reconstruction of the decisive steps

I=1 gives J<=e-c<=e-1, so mu<=2e. A point with three or more branches would have n_y<0. If the cusp shares a point with a smooth branch, then mu=2e and Delta_y=0 there. Globally this forces J=e-1 and L=0, but at that point Delta_y=J=e-1>0. That is a contradiction for e>=2. (For e=1 there is no contradiction; see s.3.) A point with two smooth branches has Delta=0, which forces mu=2e, J=e-1, L=0 and c=sum f_j=1. So there is one prime with f=1 and a=e: this is SP3. At the cusp, n=2e-e-(e-1)=1. The local orbits there are {one retained singleton} and {the missing point's orbit, of size 2e-1>=3}. The orbits are transitive by the C/126 orbit-point correspondence, so the local group fixes exactly one sheet: this is SP4.
Germs: (7) for contacts (Luna s.2) and (8) at the cusp (global-line s.C). Together with the etale points they cover Y, so Y is smooth. BGV gives M=A1, and v=1 follows. Then X=A2 and M is the only missing prime, so Y\M=X. This is SP1.
N=0: the node-free review audits exactly the statement "complete irreducible, A1 normalization, unibranch at every finite point => impossible". It is proved via Palka's Theorem A. The review names "coprime coordinate-degree frames" as unused. The two branches are exhaustive and match on hypotheses, so the composition is valid.
The producer does NOT use Theorem R, SP2, the cap, or Lemma A'. The producer's s.2 line on gcd(2,j)=1 is a consumer remark, and it is correct: j is odd by definition when m'=2.

## 3. Independent oracle (ECS)

scalar_oracle.py brute-forces the scalar system (1)-(3)+(2) for mu<=24. It ranges over every multiset of (a_j,f_j), every L*, every placement of the cusp with 0-3 smooth branches, and every smooth b in 2..4, and it requires N>=1. The code path is separate from check_slack_one.py and check_46_i1.py. Result: 13 survivors. Every survivor with e>=2 (11 of them) has P=((e,1),), mu=2e, J=e-1, L*=0, an isolated cusp, n_cusp=1, and no point with b>=3. The only violator is (mu,e)=(2,1) with the cusp sharing a point with a smooth branch. It is removed only by the topological e>=2 step (01 s.1, reviewed in Luna s.1). This confirms that step is load-bearing and is present. The oracle checks the scalar arithmetic only, not the germ identifications.
(4,6) bound, checked by hand. The closure has degree 6 and is rational, so total delta is 10. The single place at infinity has multiplicity n2-n1=2, so delta_inf>=1. On the finite part, delta_fin>=(e-1)+1. Hence e<=9. mu=4 is excluded by Domrina 2000 (registry row 194, QC), so e>=3.

## 4. Controls (the line where each fails)

- C*xC: X is not A2. Then Z is not S3, so C/126 fails at H1(Z;Q)=0, and (3) fails at chi=1. BGV fails too.
- Danielewski A2->Y_(l+1): the target is not A2 and there is no complete curve C, so the class hypothesis fails. C/287 is not available.
- Fold cusp W=(z^3+wz,w): this is a germ with no actual global source. (1)-(3) do not apply, and the claim's hypothesis line fails.
- Briancon: there is no mate, so there is no F, Y or C. It fails at the hypothesis.
- 3D control (docs/control-normalization.md): the nonproper set is a surface. The plane meridian generation used for e>=2, the C/126 plumbing tree, Palka's plane-curve theorem and BGV are all dimension-two inputs, so it fails at 01 s.1 and at N=0.
- RK maps: Omega != C2. SP1 (Y\M=A2) and (3) fail.

## 5. Scope and non-claims

The pass covers SP1, SP3 and SP4 for an irreducible, A1-normalized, complete C with I=1 and mu>1, at every (n1,n2).
It does NOT cover the following:
- the marked cap or the contract (that is CAP-SI, reviewed separately);
- R6(b), R6(c) or depth>=2;
- I>=2;
- reducible C;
- any exclusion.
The consequence "the (4,6) I=1 class needs only R6(b)" matches the FIRST GAP list of CAP-SI review-opus: (ii) is now discharged at I=1, and (iii) does not apply at m'=2. It is a routing statement, not an exclusion. JC2 remains OPEN.
Non-blocking wording repair: the producer's fold-cusp control line ("chi(C x C*)=0") is unclear. The better statement is that the germ has no actual global source, so (3) does not apply.
