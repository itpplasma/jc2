# Algebraic end levels and source-pinned dependency scope

## A. Every special (4,6) level is inside the reviewed census

This removes the otherwise unnecessary appeal to a general approximate-root
positivity theorem. Scale the leading coefficients to one, translate t so
that p has no cubic term, and subtract constants. Relation (1) says that q
then has no quintic term. Write

    p=t^4+a t^2+b t,
    q=t^6+d t^4+v t^3+f t^2+g t.

Let s(t) be the branch at infinity of p(s)=p(t) with s~-t. Set U=t+s,
V=ts. The divided difference of p is

    Dp=U^3-2UV+aU+b.

If b=0, s=-t exactly and q(t)-q(s)=2v t^3+2g t. Birationality prevents
v=g=0. Thus the first odd exponent beta of q in w=p^(1/4) is 3 or 1.
If b!=0, U~-b/(2t^2) and V=(U^3+aU+b)/(2U). Substituting into
Dq=(q(t)-q(s))/(t-s) gives Dq=R(U)/(4U), where

    R(U)=-U^6-2aU^4+2(v-b)U^3
       +(3a^2-4ad+4f)U^2
       +(6ab-2av-4bd+4g)U+3b^2-2bv.                    (A1)

If R(0)!=0, its order k at U=0 is zero. If R(0)=0, v=3b/2 and the
coefficient of U^3 is b!=0. Hence k is always one of 0,1,2,3.
Since t-s~2t and U has order t^-2, q(t)-q(s) has leading exponent
beta=3-2k in {3,1,-1,-3}. In the w-coordinate this difference is precisely
q(w)-q(-w); no coefficients from other root branches enter.

For completeness, the conversion to CAP-SI's literal u=q^(-1/6) frame is
j=6-beta. To see it without assuming a Puiseux formula, write
q(w)=E(w^2)+c w^beta+lower odd powers, E(w^2)=w^6(1+O(w^-2)).
The coordinate z=E(w^2)^(1/6) is an odd invertible Laurent change w->z.
In z, q=z^6+c' z^beta+lower terms, c'!=0. Solving for z in the coordinate
q^(1/6) gives a first symmetry-breaking relative correction of order
q^((beta-6)/6). Since p=w^4 is an even Laurent series in z, with leading
term z^4, its first odd relative correction has exponent 6-beta and a
nonzero coefficient. Thus j is 3,5,7 or 9.

The reviewed CAP-SI Lemma A' identifies the actual labelled end as
C_(2,a)(T(2,3)), a=12-j. Therefore a is 9,7,5 or 3, respectively. All
are among the census's a in {1,3,5,7,9,11}; neither an omitted level nor
an unproved negative-cable case is being passed to the consumer.

## B. Exact sources consumed

The paths below are relative to the repository root. `pin.json` records
their Git blobs and SHA-256 hashes at the frozen base. Review titles and
verdicts are read at their scoped sections, not inferred from filenames.

1. `research/frontier-prompts-20260921/R1-TUBE/source-equality-04b870fa-astra/proof.md`,
   sections 1--4, and `../review-source-index-663c97d4/review.md`:
   the actual-source identities (3), with all missing unramified cycles,
   arbitrary local residue degrees and complete retained markings included.
   The normalizing curve's degree at infinity is absent from these statements.
2. `research/frontier-prompts-20260921/R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md`,
   sections 1--3, and `review-luna-full-8037da93/review.md`, sections 1--2:
   I=1 with a multibranch point gives (4), smooth Y, sole residue-one M=A1,
   and cusp (2,2e-1), allowing every finite smooth-branch contact order.
   Its section 1 explicitly imposes no coprime coordinate-degree hypothesis.
   The full review's FAIL applies to the then-missing cap entrance and an
   unrelated no-multibranch composition, not to this passed source entrance.
3. `research/coord-20260922/w7r3-r6a-cap-si-scope-audit/proof.md` and
   `review-opus/review.md`: under SP1/SP3, C/201--202 and C/126, supplies
   the actual marked cap and end without SP2. Lemma A' requires gcd(m',j)=1,
   true here because m'=2 and j odd. The inherited conditions 2<=r<s and
   a>0 both hold, by (r,s)=(2,3) and Appendix A. We use its corrected
   moving-disk isotopy statement; no SP4' or e|k claim is imported.
4. `research/unblock-round-20260920/torsion/workers-20260921/SI-bridge-B/02-result.md`,
   section 4, and `review-luna-20260922/review.md`, especially
   "Exact repair and surviving suffix" and "Scope and reproducibility
   corrections": the complete bounded end-cover exclusion is preserved
   after rejection of Proposition 6.1. The missing generated (4,10) files
   are outside this claim. Every (4,6) level is present. Its review and
   graph node explicitly retain the degree-eight, e<=4 census scope.
5. `research/frontier-global-20260920/C/201-actual-keller-source-interface.md`,
   `202-luna-review-actual-keller-source.md`, `126-luna-review-t123-branch-separation.md`,
   `287-intersecting-union-source-core-budget.md`, and
   `288-luna-review-intersecting-union-source-core-budget.md` are the
   explicit actual-source boundaries inherited by the source-index proof.

The source entrance can also use the later independently reviewed cyclic
surplus theorem (L=0 implies smooth Y), but it is not an additional
dependency of this packet. No unreviewed w8--w11 claim is consumed.

The end action is transitive for the actual source: a generic vertical
fibre generates the affine complement group by the usual section and
van Kampen construction, and the fibre may be chosen with arbitrarily
large first coordinate. Its loops then lie outside a large target ball.
The exterior retracts to the link exterior, so the actual end inclusion
surjects onto the affine complement group. The original complement cover
is connected. This is also reconstructed in section 1 of the original
`one-smooth-prime-cap.md`; no central-fibre consequence is needed here.

## C. Independent behavioral oracle and controls

The new theorem is the algebraic proof in section 1, not the finite list
of examples. `check.py` uses symmetric divided differences rather than
the formal q=H(p) coefficient comparison. For
p=t^2+A t^3+B t^4 and q=c3*t^3+c4*t^4+(3*A*c6/(2*B))*t^5+c6*t^6,
it eliminates V=ts from Dp and Dq in U=t+s. At A*B*c6!=0, the local
branch Dp=0 is smooth, U has order two in t, and type (2,N), N>=9 would
force the resultant's U coefficients of orders 1,2,3 to vanish. The
exact saturated ideal of these equations is the unit ideal. This gives
an independent algebraic obstruction in the non-even case.

The script additionally checks affine parameter invariance of (1), the
identity (A1), its exact order ceiling, and rational controls via common
field gcd and the full divided-difference resultant in the second
parameter. The controls have no other preimage of (0,0), so the local
resultant order is the branch conductor N-1 for the displayed type (2,N).

| Control | Role |
|---|---|
| p=t^2+t^3+t^4, q=t^4+2t^5+(4/3)t^6 | Birational, special infinity, cusp (2,7): the e<=4 bound is sharp |
| Same p, q=t^4+2t^5+(7/3)t^6 | Birational cusp (2,9), fails (1): dropping special infinity is invalid |
| p=t^2+t^4, q=t^4+(4/3)t^6 | Special and locally even, field degree two: dropping birationality is invalid |
| p=t^3+t^4, q=t^2+(3/2)t^5+t^6 | Special, birational, cusp (2,3): order-three case |
| p=t^4, q=t^2+t^3+t^6 | Special, birational, cusp (2,5): order-four case |

The pre-existing complete end census is consumed at its unchanged reviewed
scope. It was not rerun here and no new computational review of it is claimed.
The first meaningful checkpoint is closed at author level: the full
special-infinity (4,6), I=1 multibranch source cell. The remaining R6
clauses, including depth>=2 and I>=2, retain their original open status.
