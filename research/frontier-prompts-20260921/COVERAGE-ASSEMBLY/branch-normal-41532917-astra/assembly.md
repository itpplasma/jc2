# Unrestricted source entry, legal degree descent, and conditional terminal assembly

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF / pending fresh review.
This is NOT a proof of unrestricted JC2. `proof.md` supplies new scoped
source obstructions; the universal producer in Section 5 remains OPEN.

## 1. Arbitrary Keller input and the exact nonproper set

Start with ANY P,Q in C[x,y], J(P,Q)=kappa in C*. The differential has rank
two everywhere, so F=(P,Q) is dominant, etale and quasi-finite. In
particular P,Q are algebraically independent, R=C[P,Q] is a polynomial
ring, and L=C(x,y) is finite over K=C(P,Q). Its degree mu is not either
coordinate degree. Let A be the integral closure of R in L. It is finite
because finitely generated complex algebras are Nagata. Also A subset S:
every element of A is integral over S and lies in Frac(S), and S is normal.
The normalization form of Zariski's Main Theorem identifies the original
X=Spec(S) as an open subset of Y=Spec(A), with F=pi|X.

The closed complement M has no isolated irreducible component. Indeed,
near a hypothetical isolated missing point choose a normal affine open W
avoiding the other missing components. Then X intersect W=W\{point} is
affine: intersections of two affine opens in a separated scheme are affine.
Normality extends functions across the missing codimension-two point,
so both affines have the same coordinate ring. Their inclusion would be an
isomorphism, a contradiction. Thus M is empty or a union of prime divisors.

Precisely D=pi(M) is the nonproper set. Off the closed set pi(M), the open
source equals the finite normalization, so F is finite. Conversely if F is
proper over a target open W, quasi-finiteness makes X_W finite over W.
It is normal with the same function field L, hence is the full normalization
Y_W. Therefore M has no point over W. This proves the equality, rather than
assuming a nonproper-divisor purity theorem. Finite maps preserve the
dimension of each prime image. Consequently D, if nonempty, is a pure
reduced curve, and every component is dominated by at least one missing
prime. Also X and Y agree over A2\D. This fills the exposition caveat
in C202 without requiring a Chebyshev or other target-family hypothesis.

## 2. Every actual component normalization is A1 (G0 repair)

Here is the source-boundary input of C201/C202/C126, including why it does
not presuppose the target normalization assertion being established.
Resolve the rational extension P2_source --> P2_target by point blowups
over the source line at infinity, leaving X unchanged. Use the FULL reduced
SNC boundary E of the resulting smooth projective S. Its plumbing boundary
is S3: it starts as the circle bundle of degree one over the infinity line;
point blowups on the full boundary preserve the outer three-manifold.
Stein factorization identifies the middle surface with the normalization
of target P2 in L; its affine part is Y. The birational factor is an
isomorphism over X, by the open immersion and connected fibres over a
normal surface. All finite missing exceptional curves belong to E.

C126 reconstructs the consequences of this exact interface. For clarity:
H1(boundary(E);Q)=0 forces E to be a rational tree. The support E_infinity
of the nef and big divisor phi^*(target infinity) is connected. Indeed,
disjoint nonzero pieces would have nonnegative self-intersections by
nefness, contradicting the Hodge index theorem (a zero-square piece would
lie in the negative-definite orthogonal complement of a big nef class).
A strict transform of a missing prime is rational and meets E_infinity
by the projection formula; in a tree it meets it at exactly one point.
Its affine normalization is therefore A1. Two finite missing analytic
branches meeting would give a second path between their strict transforms,
through a connected resolution fibre, and hence a cycle. This also gives
the finite missing-branch separation used in `proof.md`.

Now fix a component C_i of D. Choose a missing prime M_j dominating it,
and normalize M_j. Its affine normalization is A1 by the preceding result.
The finite map A1->C_i factors through C_i^nu: elements integral over
C[C_i] lie in the normal ring C[t]. This factor map is finite, since the
same finite module generators over C[C_i] generate over the intermediate
ring C[C_i^nu]. It is dominant and surjective.

Extend to the smooth projective completions P1->Cbar_i. It is a nonconstant
finite separable morphism. Riemann--Hurwitz gives

    -2 = n(2g(Cbar_i)-2)+deg(Ram),        deg(Ram)>=0,

so g(Cbar_i)=0. The affine curve C_i^nu is not projective, so its complement
in Cbar_i is nonempty. Every preimage of a removed point lies at the single
point infinity of P1. Surjectivity therefore makes the removed set exactly
one point. Thus C_i^nu is isomorphic to A1.

Its map to A2 has polynomial coordinates (p_i,q_i) and is FINITE AND
BIRATIONAL onto C_i. Intermediate polynomial parametrizations with a
nontrivial right factor are not substituted for it. Each component has one
normalization place over projective infinity. No assertion about distinct
components having independent/common infinity points, generic contacts,
or Puiseux levels is needed by our obstructions: keep the original germs
and their actual interactions. Stronger leading-profile statements in the
Chau registry are not used or silently extended here.

## 3. Legal removal of the irreducible r=1 degree wall

Assume for this paragraph that D is COMPLETE and irreducible, with its
actual normalization (p(t),q(t)). If one coordinate is constant,
birationality forces the other to have degree one. Otherwise swap the two
target coordinates when needed to arrange m=deg p <= n=deg q.
If m divides n, put k=n/m and c=lc(q)/lc(p)^k. The polynomial automorphism

    Theta(U,V)=(U,V-c U^k),   Theta^{-1}(U,V)=(U,V+c U^k)

strictly decreases the degree of q. Apply it to the ENTIRE F and D, not
just to a notation for the component. Repeat, interspersing swaps.
The nonnegative integer max(0,deg p)+max(0,deg q) strictly decreases at
every shear, including a constant or zero-coordinate endpoint. Thus the
process terminates. It ends with a graph/line boundary or with

    m<n,  m does not divide n;
    g=gcd(m,n), r=m/g>=2, s=n/g>r, gcd(r,s)=1.                       (3.1)

This removes an independent irreducible r=1 residual. It does NOT prove
that g=1 or remove special infinity. Example: (t^2,t^4+t^3) becomes
(t^2,t^3), whereas (t^4+t,(t^4+t)^3+t^6+1) becomes degrees (4,6).
A terminal degree-one coordinate, say p=a t+b, gives the explicit graph
V=q((U-b)/a); subtracting that polynomial straightens it to a line.
For a complete line the source Euler ledger gives d=1 and its meridian
fixes this retained sheet. The line-complement group is Z generated by
that meridian; connected transitivity then forces mu=1.

All infinity orders and profiles must be RECOMPUTED after a shear. The
example used against an r=1 extension of C146 is not a falsifier of this
lawful descent: it is a falsifier of applying that generic-infinity
conclusion while keeping an invalid degree/profile interface. No bound on
the original source degrees, no finite template list and no arbitrary
noncoprime-to-coprime reduction is asserted by this descent.

For a reducible D one target automorphism acts on ALL its components.
Different components cannot be reduced by different target changes and then
combined as if their supports and contacts were unchanged. Our local and
Euler theorems need no such reduction for reducible sources.

## 4. Exact coordinate transport and the four identities after degree one

More generally let alpha and beta be specified polynomial automorphisms of
target and source, and Ftilde=alpha o F o beta (beta takes new source
coordinates to original source coordinates). The Jacobian remains a
nonzero constant. Dtilde=alpha(D), the generic field degree is mu, and the
integral closures are identified by the induced field and ring isomorphisms.
Over corresponding complement basepoints the map beta identifies sheet
carriers. Retained/missing data, local groups and connectors transport
through these SAME isomorphisms. Polynomial automorphisms are proper, so
nonproperness transports exactly. Projective infinity is related through
resolutions of their birational extensions, not presumed literally fixed.

If Gtilde is a two-sided polynomial inverse, set G=beta o Gtilde o alpha.
Then G o F=beta o id o beta^{-1}=id and F o G=alpha^{-1} o id o alpha=id.
For our target shears beta=id, and all displayed inverses are explicit.
Diagonal rescalings used to make p,q monic have the obvious reciprocal
scalings and the same transport rule.

The EMPTY nonproper case is also closed: F is proper quasi-finite, hence
finite etale; its analytification is a connected finite covering of the
simply connected complex plane C2. Thus mu=1.

For ANY Keller F, suppose a producer proves mu=1. Since R is normal its
normalization in L=K is R itself, so X is an open subset of Y=A2. If a
missing divisor remained, its irreducible equation f(U,V) would be nowhere
zero on X. The polynomial f(P,Q) would be a unit of C[x,y], hence constant.
The injectivity C[U,V]->C[x,y] then forces f constant, a contradiction.
There are no isolated omissions by Section 1. Thus X=Y and x,y lie in R.
Choose their polynomial representatives A(U,V),B(U,V). This proves
SEPARATELY

    A(P(x,y),Q(x,y))=x,
    B(P(x,y),Q(x,y))=y.                                              (4.1)

The polynomial H(U,V)=P(A(U,V),B(U,V))-U pulls back to zero by (4.1).
The same injectivity gives H=0. Applying the identical argument to
Q(A(U,V),B(U,V))-V gives, separately,

    P(A(U,V),B(U,V))=U,
    Q(A(U,V),B(U,V))=V.                                              (4.2)

This is polynomial descent and absence of omitted points, not rational or
formal inversion. Degree one itself is NOT proved universally here.

## 5. Coverage and conditional assembly without a circular source adapter

Sections 1--2 send every arbitrary Keller source into one exact class:
empty D, or complete finite reduced D with A1 component normalizations,
actual finite normalization, original mu-sheet action and all finite/infinity
data retained. No ordinary-singularity or coordinate-gcd assumption enters.

Within nonempty D, `proof.md` supplies its all-finite-branch loss ledger and
common-sheet consumer. It also EXCLUDES the single-center multibranch classes
of Theorem 4/Corollary 5. Each source outside them must satisfy the quantified
external-defect bound, rather than merely being given another case label.
Irreducible degree data admit the finite legal reduction of Section 3;
reducible data remain simultaneous. This exhausts our SOURCE ENTRY, not a
classification of all sources satisfying a currently known closing producer.

A sufficient universal continuation would be: for every remaining actual
source of mu>1, either give an applicable independently reviewed complete-
support exclusion, or construct a selected branch-normal family in the exact
Section 4 tube frames of `proof.md` that acts transitively. Theorem 3 then
contradicts it. Alternatively a complete-source full-local-group producer
may use C284, C287, C300 or Fable's new aligned consumer at its own exact
scope. These are alternative sufficient interfaces, not presumed equivalent.

That universal continuation is OPEN. In particular, a result at the deepest
special-infinity level does not cover intermediate levels; C298's adapter
requires its actual protected space and a separate useful-direction/group
producer. A complete irreducible theorem cannot be applied componentwise to
an intersecting complete union. Canonical R1 does not ensure projection
ramification saturation: the newly incoming R1-TUBE (4,5) A6 control
explicitly disproves that shortcut. Its unibranch curve is different from
our multibranch rigid calibration and is not excluded by our single-center
multibranch corollary.

The source entry uses only Keller etaleness, actual normalization, the
whole-plane source boundary, and reviewed local counting. It never assumes
that the source has the required generating family. Consequently the
conditional terminal suffix has no circular use of 'actual Keller source'
to smuggle in the open contradiction. All author proofs need fresh review.

## 6. Primary classical imports checked in this session

Primary HTML statements and applicable hypotheses were read, not inferred
from abstracts. These are classical inputs, not novelty claims.

* Stacks Project, Section 37.43, tag 02LQ, normalization version of Zariski's
  Main Theorem: separated quasi-finite morphism and relative normalization;
  applies to the dominant normal finite-type source and its finite function
  field extension. https://stacks.math.columbia.edu/tag/02LQ
* Stacks, Lemma 29.54.14, tag 0AVK, finiteness of relative normalization
  over a Nagata base, with reduced finite-type source and finitely generated
  generic field extension; Section 10.162, tag 032E, supplies Nagata for
  finite-type complex rings. https://stacks.math.columbia.edu/tag/0AVK
  https://stacks.math.columbia.edu/tag/032E
* Stacks, Section 53.2, tag 0BXX, smooth projective curves and their function
  fields, supplies extension to projective completions;
  https://stacks.math.columbia.edu/tag/0BXX
* Stacks, Section 53.12, tag 0C1B, Lemma 53.12.2 and Riemann--Hurwitz:
  smooth proper curves, finite separable morphism, characteristic zero.
  https://stacks.math.columbia.edu/tag/0C1B

The source-boundary and retained-tube inputs are the repository proofs
listed in `proof.md`, not additional unverified citations. No Chau common-
infinity or Hattori/Oka--Sakamoto theorem is newly imported into our proofs.
Novelty beyond this repository's coverage task remains UNRESOLVED.
