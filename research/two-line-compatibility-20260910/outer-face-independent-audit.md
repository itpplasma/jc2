VERDICT: PASS
REVIEWED SCOPE: Sections 1–2 of outer-face-elimination.md: positive-weight eigenform classification and rectangle containment for an actual polynomial Keller pair with the stated ordinary monomial top forms and a,b,p,q>0. Section 3's radical coefficient consequence also follows at exactly its stated strength. Author speculation and any interior-elimination extension are outside scope.
FIRST BAD BRIDGE: none.

FROZEN INPUTS:
fcf9045c55670265c8ae4a278ba3f61e63a96d910becc0599701ae5ded1e012e /tmp/jc2-two-line-20260910/outer-face-elimination.md
da54ae34d407174f7f92748386c0ddc39834a50365877e6a112086020cb8fe3f /Users/ert/proj/jc2/research/tail-compatibility-20260910/positive-weight-reduction.md
The positive-weight rational-slice and pole-removal theorem in the latter §§1–2 is an already-reviewed premise; this audit checks faithful use of that premise.

EVIDENCE:
1. At t=1 the corner is the unique ordinary highest-degree support point in each polynomial by hypothesis. For a point (i,j) above a corner (A,B), the tie threshold t=(A-i)/(j-B) is finite and >1 because i+j<A+B. The minimum threshold over both finite supports is rational and attained. At that threshold no support point can beat either corner, and every distinct point tied with its corner must have j>B and i<A. Thus each exposed edge has its old corner as its largest-x endpoint, without presupposing which polynomial first develops an edge.

2. Clearing the positive rational weight to coprime positive integers (u,v), v>u, gives leading weights D=p(ua+vb), M=q(ua+vb). Their bracket has weight D+M-u-v>0, so its leading coefficient vanishes because the actual full bracket is a nonzero constant. This is an application to the original pair, not a truncated remainder.

3. The forced common root can be derived directly: weighted Euler and [f,g]=0 give D f dg=M g df. Hence d(g^D/f^M)=0, and this rational function is constant in characteristic zero. Unique factorization makes the irreducible multiplicity vectors proportional. Dividing their common primitive multiplicity vector produces a polynomial H with primitive multiplicities and positive integer powers f=alpha H^p', g=beta H^q'. This does not need gcd(p,q)=1. If one face is a monomial, H and therefore the other face are monomials. Consequently the first genuine edge occurs simultaneously in both leading forms.

4. The previously reviewed theorem applies to these actual weighted leading powers and supplies polynomial S of weight u+v with [S,H]=lambda H, lambda!=0. For coprime u,v>1, S=Axy and fixed-weight monomials have distinct Hamiltonian eigenvalues, forcing H to be a monomial, impossible for a genuine edge.

5. For u=1,v>=2, the only monomials of weight v+1 are xy and x^(v+1). If the xy coefficient A vanishes, the Hamiltonian is B(v+1)x^v partial_y, a locally nilpotent derivation. A nonzero polynomial cannot be a nonzero-eigenvalue eigenvector of a locally nilpotent derivation, so A!=0. The exact grading-preserving shear Y=y+(B/A)x^v has determinant one and S=AxY. The eigenvalues A(s-r) are distinct on r+vs=constant, hence H=Cx^rY^s with r!=s. A genuine edge requires B/A!=0 and s>0; its largest-x endpoint is (r+vs,0), and the largest-x endpoint of every positive power still has y=0. No cancellation can remove that endpoint because its coefficient is nonzero. This contradicts the old corner (ap,bp), whose y-coordinate is positive.

6. Exchanging x and y gives the identical contradiction for points to the right of a corner. All supports therefore lie in the stated rectangles. The argument has no iteration, no minimal counterexample choice, no coefficient truncation, and no reapplication to a non-Keller remainder. Pointwise division by A is justified and is not represented as a polynomial normalization over a coefficient scheme.

7. With rational monic top forms fixed, all exterior coefficient functions vanish at every complex point of the full coefficient ideal. Nullstellensatz gives radical membership over C; faithful flatness Q->C contracts the corresponding power membership to the rational polynomial ideal. This supplies neither a uniform exponent nor explicit cofactors nor ordinary ideal membership, exactly as stated in the candidate.

REPLACEMENT ARGUMENT: none required.
UNNECESSARY DEPENDENCIES: coprimality of the original p,q, minimality, and any induction on degree or support.
NON-CLAIMS: No elimination of southwest/interior coefficients, no unrestricted JC2 theorem, no bound on coefficient nilpotency, and no certificate construction is established by this rectangle theorem. Balanced a=b may already be excluded by the ordinary-weight premise, but it does not invalidate the conditional rectangle statement.
REOPENING CONDITION: A stronger interior-elimination claim requires a separate new argument; changes to the weighted-slice premise or top-form hypotheses require rechecking the adapter.
