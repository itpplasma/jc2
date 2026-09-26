# R6(a'): SP1 and SP3 at special infinity for I=1, including the (4,6) class

- CLAIM: Let F be an actual polynomial Keller map, mu>1, whose complete reduced nonproper divisor C is irreducible with normalization A1 and I=1, at ANY infinity type (in particular (n1,n2)=(m'r,m's), m'>=2, e.g. (4,6)). Then C has a multibranch point, and the source has mu=2e, d=e, exactly one missing prime M, residue degree f=1 (SP3), normal index e, Y smooth, M=A1, Y\M=A2 (SP1), SP4, and a unique finite cusp of type (2,2e-1). For the (4,6) class also 3<=e<=9. Consequence: FA/08 R6(a') first gap (ii) closes; the (4,6) I=1 class needs only R6(b).
- STATUS: AUTHOR-PROOF (clause match of two frozen IPWS reviews, s.1-2, plus an elementary bound, s.3). Needs a fresh composition check. Sanity computation ECS (check_46_i1.py, receipt.txt).
- BASE: 15837cbd (task started at ecc349be; no input file changed in between). Inputs by SHA-256 prefix: 01-source-extension.md 50f7eaac9a864824 and node-free-exclusion.md 44121edffac84f0a. Both equal the frozen bytes of their Luna reviews.
- CELL: FA/08 s.2 R6, item (a'), "producers of SP1 and SP3 at special infinity"; w7r3-r6a FIRST GAP (ii). Checkpoint: SP3 for the I=1 (4,6) class.
- MECHANISM: source counting at a multibranch point (01 s.2), not a central fibre. The assigned mechanism (Seifert-piece centre replacing the knot-group centre in Theorem R) is NOT needed for I=1 and was not used. It is still needed for I>=2 at special infinity.
- DEPENDS-ON: R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md s.1-3 (review-luna-full-8037da93 s.1-2: PASS-WITH-SCOPE, "no unreviewed conclusion about ... special infinity is used"); source-equality s.1-4 (review-source-index-663c97d4, IPWS); global-line-reduction (review-global-line-51b82ecf, PASS; BGV Thm 11.2(5) QC); NODE_FREE_EXCLUSION (review-node-free-694ae756, IPWS, "any m', r" in the registry); C/126, C/31, C/201-202, C/287-288.
- CONSUMER: CAP-SI (w7r3-r6a-cap-si-scope-audit, IPWS: SP1+SP3 give the literal marked-cap contract at special infinity), Lemma A' (gcd(m',j)=1, automatic for m'=2), and then SI_CHART_TRACE / SI_BRIDGE_B / SI_B0 / SI_NONZERO_B_ZERO_EDGE.
- CONTROL C*xC (punctured plane): X is not A2, so chi(X)=0 and the Euler identity (3) fails (s.1, line "mu-1=e+J-L"). BGV (M=A1) also fails.
- CONTROL Danielewski A2->Y_(l+1): the target is not A2 and the nonproper set is a point, not a curve C. Fails at the setup (C a curve with A1 normalization, s.1).
- CONTROL fold cusp W=(z^3+wz,w): only a local germ. Its global completion violates budget (B)=(3) (chi(C x C*)=0). Fails at (3).
- CONTROL Briancon: no Keller mate, so no F, no Y and no C. Fails at the hypothesis line of CLAIM.
- CONTROL 3D (docs/control-normalization.md): the nonproper set is a surface. There is no plane-branch meridian generation (source-equality s.2) and no I. Fails at (2)-(3).
- CONTROL RK maps: Omega != C2. Fails SP1 (Y\M=A2) and the Euler identity (3).
- FIRST GAP: for the (4,6) I=1 class: R6(b), the B!=0 edge relation, now with the extra source data mu=2e, 3<=e<=9 and one (2,2e-1) cusp. For SP1/SP3 at special infinity in general: I>=2 (R4/R5 there) and reducible C (R7).

## 0. Setting and what is new

FA/08 s.2 R6 leaves open whether the SP1/SP3 producer 01-source-extension.md s.2-3 is coprime-free for the I=1 (4,6) class. CAP-SI (IPWS) proves the marked-cap contract at special infinity GIVEN SP1 and SP3. Its review (review-opus s.4 (iv)) did not audit the producer.
New here: (a) a line-by-line check that no step of the producer, or of its reviewed inputs, uses the coordinate degrees or the infinity type (s.1). (b) The composition with the node-free exclusion, which removes the N=0 branch that the producer does not treat (s.2). (c) The bound 3<=e<=9 for (4,6) (s.3).

## 1. The producer is coprime-free and infinity-free (clause audit)

I is intrinsic: I=sum over finite analytic branches of (mult-1), and it equals deg gcd(p',q') (source-equality s.4). It is defined without any coordinate-degree frame.
Every step of 01 s.2-3, with the input it uses and whether degrees or infinity enter:
| step (01 line) | input | degrees / infinity used? |
|---|---|---|
| (1) e=sum a_j f_j, J=sum(a_j-1)f_j, c=sum f_j (33-37) | transverse disk at a generic point of C (source-equality s.1) | no |
| (2) n_y=mu-b_y e-Delta_y, local defects (40-42) | C/126 branch separation, local index surplus (source-equality s.2-3) | no. C/126 line 35: "Neither step requires ... coprime-degree ..." |
| (3) mu-1=e+IJ-L (47) | Euler identity (B) of C/287 s.2: chi(A2)=1, and C31 strata | no. It uses only X=A2 and the complete divisor |
| e>=2 (55-60) | normal generation by smooth meridians plus irreducibility | no |
| s.2 equality: mu<=2e, b_y<=2, cusp isolated, mu=2e, c=1 (66-88) | (1)-(3) | no |
| (7) Kummer germs at a two-smooth-branch point (98-120) | C/126 plus finite normal extension uniqueness | no (local) |
| (8) cusp germ, (9) v=1 (122-145) | local-normalizer; BGV Thm 11.2(5) via global-line-reduction s.2 | no. global-line-reduction lines 86-87: "does NOT need a coprime ... pair ... or an infinity cap" |
| SP4 (147-149) | cusp local group | no |
The only coprime appearance in source-equality s.1-4 is the side bound (4.2) ("In the assigned irreducible coprime frame"). 01 does not use it. The Luna review of 01 (s.1) states: "No unreviewed conclusion about universal R1, higher I, reducible support, or special infinity is used here." So 01 line 26 ("no coprime coordinate degree hypothesis") is confirmed at the level of its reviewed inputs.

## 2. Composition: SP1 and SP3 for every I=1 source

Let F be as in CLAIM. There are two cases.
N=0 (every finite point of C unibranch). NODE_FREE_EXCLUSION (IPWS) excludes this source for every infinity type. Its audited claim is: "a nonempty complete irreducible nonproper divisor of an actual polynomial Keller map cannot have normalization A1 and be unibranch at every finite point". This carries no degree hypothesis. Its proof moves C to {U^n=V^m} by Lin-Zaidenberg/Palka, so the original (n1,n2) are never used.
N>=1. Then 01 s.2 applies verbatim, and its hypothesis "at least one finite multibranch point" holds. We get:
  mu=2e, d=e, J=e-1, L=0, c=sum_j f_j=1.
So there is one missing prime M with f=1: this is SP3. Its normal index is a=e>=2. Every multibranch point has exactly two smooth branches and n_y=0. The unique multiplicity-two branch is an isolated cusp with n_cusp=1.
01 s.3 then gives smooth germs over every finite point, so Y is smooth, and v=1, so the cusp has type (2,2e-1) and delta_cusp=e-1. BGV then gives M=A1, and Y\M=X=A2 because M is the only missing prime. Together these are SP1. SP4 holds as well.
So every I=1 source that survives the node-free exclusion satisfies SP1 and SP3, whatever its type at infinity. For the (4,6) class (m'=2, (r,s)=(2,3)) this is the checkpoint. Its cable end has j odd, since j is the least exponent of A0 not divisible by m'=2. So gcd(m',j)=1, and Lemma A' of CAP-SI applies (IPWS). CAP-SI's other inputs (C/201-202, C/126, a birational A1 normalization) are part of this setting.
Scope caveat: this is a clause match of separately frozen reviews, as in FA/08 s.3. No fresh reviewer has checked the composition.

## 3. Bound for (4,6), I=1: 3<=e<=9, mu=2e in {6,...,18}

Let delta_fin be the total finite delta of C.
(i) delta_fin >= delta_cusp+1 = e: there is at least one multibranch point, and each contributes at least 1.
(ii) The projective closure of C has degree max(4,6)=6. The parametrization is birational, a generic line meets C in 6 points, and C is rational. So the total delta is 10.
The unique point at infinity has multiplicity 6-4=2, so its delta is at least 1. Hence delta_fin<=9 and e<=9.
(iii) mu=2e=4 is excluded by Domrina 2000 (QC, AUDIT-DOM00-T1), so e>=3.
Sharper, but only with the Abhyankar-Moh semigroup theorem, which is not QC in this repository: delta_fin=#gaps<4,6,delta2> with delta2 odd <=11, so e<=7.
This bound restricts R6(b) for the class to finitely many (mu,e). It excludes nothing by itself: the W/SI-bridge-B cover census covers only mu<=8 and is COND.

## 4. Sanity computation (not a proof input)

check_46_i1.py, receipt.txt (under 5 s, exact sympy plus 40-digit roots). The curve is p=t^4-2t^2, q=t^6+t^3.
It has I=deg gcd(p',q')=1 and a (2,3) cusp at t=0. The resultant gives 5 off-diagonal double-point pairs (N>=1).
Oracle A: #gaps<4,6,delta2> with delta2=9 from the approximate-root reduction, giving delta_fin=6.
Oracle B: 1 (cusp) + 5 pairs = 6. The two agree.
This curve would need e-1=delta_cusp=1, that is mu=4, which Domrina excludes. So no Keller source has this curve as C. That illustrates s.3 but proves nothing beyond it.

## 5. Non-claims

This file proves no R6(b), R6(c) or deeper cable (gcd(m',j)>1, which is impossible for m'=2 but open for composite m'). It gives no SP1 or SP3 for I>=2 or for reducible C, excludes no class, changes no graph status, and does not prove JC2.
Theorem R and the proposed Seifert-piece centre were not needed here. Their first real use at special infinity is I>=2, where 01 s.2 fails because mu<=1+e+IJ no longer forces c=1.
