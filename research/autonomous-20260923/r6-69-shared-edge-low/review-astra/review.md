# Independent audit: degree (6,9), I=1 shared edges

23 September 2026. Fresh reviewer, not the author.

VERDICT: PASS
STATUS: INDEPENDENT-PASS-WITH-SCOPE
FIRST BAD BRIDGE: none in the claimed scope.

Reviewed scope: the original complete irreducible nonproper divisor of a plane polynomial Keller map, with birational polynomial normalization of degrees (6,9) and intrinsic I=1. Its normal index and literal infinity index cannot satisfy gcd(e,14-j)=1; the entire levels j=1,7,13,17 are excluded. Equations (0)–(5) are necessary in their stated cases. The j=2,e=3 control realizes the marked companion, not a simultaneous cable filling or a Keller source. No full (6,9) exclusion follows.

## Frozen inputs

Base `b22105bf2a23d66b7d0218c7e7dd5e04c1c677d1`, candidate patch SHA-256 `2898f9030d681ce5cfb603d0290aa6f48dbc996dbb4ec8e93bd079cea2a12dc2`, proof SHA-256 `582124fccf954d92cde66ad461a7e41d62bb844c5b0dfb399c3365ff189b9dec`. All candidate and dependency hashes in freeze.json and the candidate.patch digest matched. I read the load-bearing producer, composition review, CAP-SI and its review, Bridge B and its review, and the prior shared-edge and conditional homology arguments. I inspected checkout state and fetched origin; no authority, index, commit or push operation was performed. Hash identity is provenance, not proof evidence.

## Actual source entrance

The bb1 sections 1–2 conclusion is explicitly infinity-independent; bb2 passes that composition at every degree profile. It supplies smooth Y, precisely one omitted residue-one M=A1, mu=2e, e>=2, an isolated (2,2e-1) cusp and at least one finite multibranch point. Thus delta_fin>=e. CAP-SI is a separate, reviewed adapter from these SP1/SP3 premises and the actual-source C/126, C/201-202 setting to the common marked compactification/collar/cap. The old prime-consumer review's failed Theorem C source assertion is not needed: this candidate names the bb1/bb2 producer and the reviewed CAP-SI adapter explicitly. CAP-SI's review is general in m, not restricted to m=2; its cable step requires gcd(m,j)=1 and positive a for Bridge B.

Both latter requirements are supplied here without a general approximate-root positivity theorem. In the projective chart x=p/q=u^3 A0(u), z=u^9, normalize A0(0)=1 and put v=x^(1/3). Reversion gives z=v^9 times a unit whose first exponent outside 3Z is j with coefficient -3 times the original first such coefficient. Terms below it are in C[[v^3]], so subtracting a power series in x leaves characteristic exponent 9+j. Multiplicity three and gcd(3,9+j)=1 leave no later characteristic pair. Its delta is 8+j. The birational degree-nine rational closure has total delta 28, hence delta_fin=20-j and 2<=e<=20-j. Thus j<=17 and a=18-j>=1. Literal root separation and the same actual source S3 therefore lie within CAP-SI/Bridge B scope.

## Fibre orders and homology

At the actual splice torus the two vectors are hC=(18-j,3), h0=(6,1), with determinant j. The missing torus lattice has index e and gives hC order N=e/gcd(e,14-j). Centrality is used only in the connected distinguished cable orbit. Every point in this orbit has the same exact order. Bridge B's tree argument puts every counted companion edge in that orbit, so N divides each L_i. The actual common stabilizer lattice contains N hC and n_i h0. Its index L_i therefore divides N n_i j; with L_i=n_i q_i this is q_i|Nj. The proof never chooses independent lattices for the adjacent pieces.

For a connected submanifold of S3 bounded by t tori, H1 is free of rank t. This follows from Mayer–Vietoris for the piece and its complement together with the half-boundary rank bound. For an orientable Seifert piece with boundary, the rational rank is 2g+t, so g=0. Reducing its presentation modulo a prime shows that two exceptional orders divisible by that prime raise the mod-prime rank above t. Thus the inherited order-three cones number at most one. A nonzero cap order divisible by three forbids even that one. This restriction depends on divisibility of |A|, not on A's sign. When A=±1 there is no new cone. When B=0 the separate Bridge B van Kampen argument applies and forces genus and inherited cones to vanish; treating it as an ordinary Seifert cap would be invalid, and the candidate does not do so.

For m=3 the cable Euler equation is exactly 3(t-1)+2v=2G-k. The retained sheet budget is e, giving kN<=e, hence k<=G. On each companion the inherited orders divide 2 and 3; the same homology argument allows at most one of each. Restoring r regular leaves yields

    1-epsilon2/2-2epsilon3/3 = -(q+r)/6+r,

so 5r=q+E with E=6,3,2,-1. All companion sheets, including leaves, enter D=n(q+r), sum D=2e. No s>=5 companion inequality survives automatically at s=3, and none is imported.

For r=0, positivity of q forces q=1,E=-1. The central h0 is a full n-cycle, so the entire trefoil image lies in its cyclic centralizer. The image is transitive, hence that cyclic action has full order n; its meridian generates because the knot group abelianizes to Z. Longitude acts trivially. Since h0=m0^6, h0's being a full cycle forces gcd(n,6)=1, and hC=m0^(18-j) has exact order n/gcd(n,18-j). This proves (5), not just a parity constraint.

## Hand exclusions reconstructed

For G=1, the cable equation permits only k=0,t=1,v=1. If the cap forbids v=1 there is already a contradiction. Otherwise L=e,D=2e force q=r>0, and the companion equation gives 4q in {6,3,2,-1}, impossible. This argument needs no bound on e.

At j=13, B=1 gives G=1. At j=1 the ceiling leaves only e=13 after the G=1 exclusion. N=1 and q|j force q=1, hence every r=0. The sheet sums give k=13. Then 3(t-1)+2v=13 has no solution with v=0,1.

At j=7 only e=7 remains. q divides seven. The q=7 equation and D<=14 permit only r=2,n=1,D=9; q=1 gives ordinary companions. At most one nonordinary companion fits. Without one k=7 violates the cable equation modulo three. With one, D-L=2 gives k=5 and t=4,v=0. The other three ordinary degrees sum to five, but each is coprime to six and is consequently either one or at least five. Their sum is three or at least seven.

At j=17 only e=3 remains, with G=3,N=1,A=-1. The degree bound six removes q=17, leaving ordinary q=1. Since a=1, (5) forces n=1. Six companions are needed, k=3; their cable equation would read 15+2v=3. No sign of B or A was reversed.

## Independent behavioral oracle and marked control

The reviewer oracle does not repeat the author's star census. It enumerates actual transitive degree-three trefoil representations and finds six labelled representations with trivial regular fibre and meridian cycle lengths (2,1). It computes their longitude and cable permutations, then rejects the coefficient mutation 16->17. Separately it enumerates Hermite-normal lattices of index at most thirty and computes both fibre orders by membership, checking 9,144 shared-edge cases without filtering by the claimed determinant rule. It constructs cyclic ordinary-companion actions (52 checks), and checks the infinity delta count by numerical-semigroup reachability. All arithmetic is exact. This is finite corroboration of the structural lemmas; the all-index and four-level exclusions above are hand proofs. The author's oracle also reran successfully.

For the control, the order-two generator has one fixed base point and the order-three generator none, yielding a disk with one order-two cone after filling the singleton peripheral orbit. Its total space is a solid torus. On the other orbit the peripheral kernel is exactly <2m0,ell0>. Both (16,3) and (6,1) have order one in the index-two quotient, as claimed.

Minor wording correction: with the conventional positive trefoil generators [x]=3[m0], [y]=2[m0], the displayed word x^-1 y is a negative meridian; one can use x y^-1 for a positive meridian. In this degree-three control both words act as transpositions, and the resulting subgroup <2m0,ell0>, exact fibre orders and filling are unchanged. This does not affect (5) or any exclusion.

REPLACEMENT ARGUMENT: none needed for a load-bearing step.
CONDITIONAL SUFFIX THAT SURVIVES: all arithmetic implications also hold for abstract data satisfying the necessary equations; the converse realization is not asserted.
UNNECESSARY DEPENDENCIES: the full (4,14) exclusion and the failed old actual-source Theorem C; only their independently valid same-edge/homology mechanisms are useful comparisons.
NON-CLAIMS: no distinguished cable realization for the control, no simultaneous S3 filling, no algebraic-source realization, no closure of the other (6,9) levels, I>=2, or JC2.
REOPENING CONDITION: changed decisive proof bytes, an actual defect in an imported scoped theorem, or a weakened original-source/marked-edge contract. The plane-specific source sphere is absent from the three-dimensional normalization control.
