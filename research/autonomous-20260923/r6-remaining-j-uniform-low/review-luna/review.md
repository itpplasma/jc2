# Independent review: remaining (4,10), I=1 levels

23 September 2026. Fresh independent review of the frozen packet identified
in `../freeze.json` (base `9a1d5c937df1c6ef7fab93ac37c5d21e8663d9d5`, patch
SHA-256 `b4a438f96c6fbfcc5978b514b7cbc25a67b4607dfda49cf01e40966f86733629`).

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE.** The proof excludes the complete actual
irreducible A1-normalized Keller nonproper-divisor sector of coordinate
degrees `(4,10)`, intrinsic finite excess `I=1`, and literal first odd
infinity index `j in {11,15,17,19}`, with no normal-index bound. The key
new step is the signed `G=gcd(e,B) in {1,2}` obstruction. The conclusion is
an actual-source exclusion under the reviewed one-prime/smooth-normalizer
entrance; it is not an abstract-cover realization theorem or a JC2 proof.

## Reconstruction of the decisive argument

I checked the pinned R1 contact-unrestricted source extension, its Luna
review, the CAP-SI scope audit, Bridge B and its Luna review, C410 and its
independent review, the a17 companion argument and extension with their
Luna reviews, and the node-free exclusion and review. Their contracts cover
the same original finite normalizer and source, rather than an arbitrary
cover record: a finite multibranch point gives `mu=2e`, a distinct isolated
finite cusp `(2,2e-1)`, a smooth normalizer, and one residue-one missing
prime of index `e`. The cap and companion decomposition are taken in the
same original source `S^3`. C410 applies to this literal `q^{-1/10}`
parameter for `j>=5`, while the reviewed low-index result covers every odd
`a=20-j` in question at `e<=4`.

For the infinity branch, in the stated chart the first odd term of `Y(s)`
has exponent `10+j`. The characteristic sequence is `(6,10,10+j)`, and
the semigroup generators are `(6,10,30+j)`: cancellation of the leading
terms in `Y^3-X^5` gives valuation `30+j`. The conductor is
`2*10+(30+j)-6+1=45+j`, hence `delta_infinity=(45+j)/2`. Since the rational
degree-ten curve has total delta 36, its finite delta is `(27-j)/2`.
Subtracting the cusp contribution `e-1` and at least one unit at the
distinct multibranch point gives the table's ceilings `6,6,5,4` for
`j=11,15,17,19`; C410 also gives `e<=6`. These bounds leave exactly
`(j,e)=(11,5),(11,6),(15,5),(15,6),(17,5)` above the reviewed `e<=4`
result. The `j=19` row is thereby exhausted.

The signed cap calculation is consistent. With `a=20-j`,
`c_inf=8+(a-1)=27-j` and `B=2a-c_inf=13-j`. Thus the five rows have
`B=2,2,-2,-2,-4`, respectively. Bridge B defines `G=gcd(e,B)>0`,
`N=e/G`, and the signed `A_cap=B/G`; its primitive cap slope is
`A_cap m_M-N lambda`. Negative `A_cap` changes the slope coefficient but
the filling cone order is `|A_cap|`. Every use of a cone or of the
homology restriction respects that convention; the `|A_cap|=1` rows
introduce no cap cone. No `B=0` case is included.

For the small-G step I independently solve the displayed cable equation
`4b+2(t-1)+v=G-k`, with `0<=k<=G`, `t>=1`, `b>=0`, and the embedded-source
homology restrictions. If `G=1`, the signed cap cone has even order in
these rows, so `v=0`, and only `(k,t,v)=(1,1,0)` remains. The sole
companion receives all `2e` sheets and is an ordinary one-boundary
`T(2,5)` cover; the reviewed root obstruction excludes its even degree.
If `G=2`, the only triples are `(2,1,0),(1,1,1),(0,2,0)` (with the middle
one possibly removed by the cap cone). The first again gives an even-degree
ordinary cover. For the middle triple, the unique companion has
`L=3N`, `D=4N`, so `q=3r` with positive integral `r`; its Euler equation
requires `E=-2r`, outside `{10,5,2,-3}`. For the last triple, total outer
degree is `2N`; summing the reviewed bound `D_i<=5L_i/3` gives total
companion degree at most `10N/3<4N=2e`, contradicting the exact sheet
total.

The transferred companion facts do not depend on the sign of `A_cap`:
their raw companion is still `T(2,5)`, and each `Q_i` is a one-boundary
piece embedded in the same `S^3` after its retained leaves are filled.
Those leaves are regular because the actual longitude is
`h0=10m0+ell0` and the retained filling meridian meets the lifted fibre
once. The complete totals retain every outer component and every sheet.
The proof only uses necessary companion records; the checker’s finite
enumerations are corroborative and are not needed to establish the
universal small-G contradiction.

The actual-source split is exhaustive: a finite multibranch point invokes
the reviewed source entrance and the preceding cusp/delta plus cap
argument; if there is no finite multibranch point, the reviewed node-free
theorem applies. The three-dimensional normalization control has no
corresponding plane curve delta carrier or this source `S^3` boundary
decomposition, so the proof makes no dimension-free inference.

## Scope limits

This pass covers only the four stated literal indices and the actual
irreducible `I=1` source contract. It does not close other `(4,10)` levels,
generic infinity, `I>=2`, reducible support, or any other R6 class. The
finite arithmetic checker verifies its semigroup, Euler, and torus
translation calculations; its own header correctly disclaims the source
and topology premises. No checker output is used as a substitute for those
proofs.
