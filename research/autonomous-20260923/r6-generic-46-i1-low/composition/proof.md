# Entire generic-infinity (4,6), I=1 cell: reviewed-results composition

STATUS: AUTHOR-PROOF; fresh independent Luna composition review required.

CLAIM. An actual plane polynomial Keller map over C cannot have a nonempty
complete irreducible nonproper divisor C with normalization A1, birational
polynomial normalization degrees (4,6), generic infinity, and intrinsic
finite excess I=1. This includes both the multibranch and node-free cases.
It is not a proof of unrestricted JC2 or of all R6.

Carrier throughout: R=C[P,Q] inside S=C[x,y], Y the normalization of
Spec R in Frac S, and the actual X=Spec S open in Y. Lowercase p,q
parametrize C. No target curve or abstract end action replaces this source.
Exact source revisions and hashes are in freeze.json.

## 1. Exhaust the finite branches and bound the index

If every finite point of C is unibranch, apply the independently reviewed
`source-equality-04b870fa-astra/node-free-exclusion.md`, with its
`review-node-free-694ae756/review.md`. Its literal scope is a nonempty
complete irreducible actual Keller nonproper divisor normalized by A1 and
unibranch at every finite point. It imposes no coordinate-degree or infinity
condition. Thus this branch is excluded.

Otherwise the already reviewed source composition
`research/coord-20260922/bb1-r6-sp-producers/proof.md` sections 1--2,
audited in `bb2-r6-sp-composition-review/review.md`, gives

    mu=2e, e>=2, one missing prime M=A1, residue degree one,
    normal index e, smooth Y, Y minus M=X=A2,
    a unique cusp (2,2e-1), delta_cusp=e-1.

Every finite multibranch point has two smooth branches and contributes
at least one to delta. Therefore delta_fin>=e. The same packets' reviewed
section 3 supplies an elementary bound: the projective closure is rational
of degree six, so total delta is ten. At its unique infinity point the
orders of the affine projective coordinates p/q and 1/q are two and six,
so that branch has multiplicity two and delta_inf>=1. Consequently

    2<=e<=9.                                           (1)

The cited review additionally checks e>=3 using the repository's
QUOTED-CHECKED Domrina result. This composition does not need that external
lower bound: the bounded end census below already excludes e=2.
No special-infinity cusp cutoff is used.

## 2. The exact generic marked end meets the bounded census contract

Generic infinity is 2 p4 q5-3 p3 q6 !=0. In the literal corner u=q^(-1/6),
the first odd term of u^4 p has exponent j=1. The reviewed CAP-SI adapter
(`research/coord-20260922/w7r3-r6a-cap-si-scope-audit/proof.md`, with its
Opus review) applies: SP1/SP3 were supplied in Section 1, m=2, (r,s)=(2,3),
and gcd(m,j)=1. Its statement does not require j>1 despite its historical
special-infinity title. It supplies the actual cable

    J=C_(2,11)(T(2,3)), c_inf=14, B=8,

and the literal smooth one-prime residue-one marked-cap contract. The
actual normal-meridian and cap images are e m1 and -ell1-14m1. Retained
ends, preferred longitude, the cap and the source S3 are all in the same
compactification. The fresh Luna reviews of the parent e=5 proof and its
extension already reconstruct this source adapter at arbitrary e.

The actual unbranched end cover is transitive. One way to see this directly
from the marked-cap contract is to drill all retained end tubes and the
missing cap tube from the actual source S3: the remaining link exterior
is connected and is exactly the end covering exterior. Changing the
missing filling slope changes which solid torus is attached, not this
connected covering exterior. Its target meridian acts as one e-cycle and
mu-e retained fixed sheets, and its omitted longitude action is the actual
cap lattice action just displayed.

The reviewed bounded theorem
`C_20260922_SI_MPRIME2_BOUNDED_END_COVER_EXCLUSION` has exact scope

    all levels of the (4,6) and (4,10) two-pair ends;
    mu<=6 and 2<=e<mu, or mu in {7,8} and e<=4;
    the literal smooth one-prime residue-one marked-cap contract.

Its source is `SI-bridge-B/02-result.md` section 4.1, which explicitly
enumerates a2 in {1,3,5,7,9,11} for (4,6). Thus generic a2=11 is included;
the theorem is not restricted to j>=3. Its Luna review
`SI-bridge-B/review-luna-20260922/review.md`, under “Scope and
reproducibility corrections,” explicitly preserves this bounded theorem
after rejecting the separate universal Proposition 6.1 in the unknot case.
Only the preserved bounded exclusion is consumed here. The noted omitted
generated inputs concern three (4,10) levels, not the (4,6) level a2=11.

For e=2,3,4, equation mu=2e gives (mu,e)=(4,2),(6,3),(8,4), respectively.
Every one lies in the exact stated range. In particular the potentially
missed generic e=4 cell is the explicitly covered a2=11,mu=8,e=4 case.
Therefore all three are excluded, with no extension of the census range.

## 3. The remaining indices are already independently excluded

For e=5, the parent `proof.md` and `review-luna/review.md` exclude the
actual generic (4,6), I=1, multibranch source at mu=10. The proof keeps
the literal cable and its cap slope, and excludes its two possible cable
pieces by H1 torsion and the degree-ten trefoil-cover obstruction.

For e=6,7,8,9, `extension/proof.md` and its fresh `review-luna/review.md`
exclude exactly these same actual-source cells, with mu=2e. The e=6
two-companion degree budget, e=8 exact peripheral map, and odd-e argument
were independently reviewed. No new assumption about finite contacts or
ordinary cusps is introduced in those packets.

These cases exhaust (1). Together with Section 1's node-free branch they
prove the claim.

## 4. Evidence and scope boundary

This packet adds a source-pinned composition and the explicit generic
e=4 census applicability check, not a new computation or cover enumeration.
The pre-existing bounded review is reused at its unchanged scope; no run
of its census is claimed here. The invalid universal solid-torus formula,
the special-infinity cusp cutoff, and the ordinary generic cyclic-group
theorem are not premises.

The original-plane input is decisive: source Euler characteristic, the
finite normalization/open immersion, and the marked source S3. The
three-dimensional normalization control lacks this interface. Other degree
types, I>=2, reducible support, higher-depth ends and unrestricted JC2
remain outside this theorem. The already reviewed special-infinity (4,6)
I=1 theorem is compatible but unnecessary for the generic claim above;
its separate composition with this result would close the two exhaustive
infinity alternatives for the same degree frame.
