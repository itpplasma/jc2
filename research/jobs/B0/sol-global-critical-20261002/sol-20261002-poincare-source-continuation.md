# Poincare spectrum continuation: exact actual-source infinity obstruction

2 October 2026. Exact source-adapter no-go and unbounded actual-pair control.
No arbitrary-field selector or mu=1 theorem. Independent review pending;
controller owns promotion. No shared state, commits, pushes, clusters, hosts,
finite profile search, completeness inference, or Riemann-Hurwitz reduction.

## Freeze and primary read depth

HEAD `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`; full staged plus unstaged
`git diff --binary HEAD` SHA-256:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Untracked input read: euler-family/sol-20261002-continuation-primitive-audit.md,
SHA-256 `33f4d9d1d191951ab983b7fc34c76a342ee26a217c5fe8a255f8be01b0c6ebaf`.
Mathematical contract SHA-256:
`9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.

A local literature filename search found no matching primary PDF. The sibling
primary-source worker supplied the following existing temporary copies;
this worker did not download duplicate versions. Direct read depths:

- Bostan, Cheze, Cluzeau, Weil, version dated 10 October 2013, printed
  page 7 Definition 12 and Theorem 13, plus the defining field in the
  introduction. PDF SHA-256
  `70bdc450ef5a5556d308d7d7f0bbcb8c5d0e959b787b072b8febcb0191b48180`.
  [Primary PDF](https://www.math.univ-toulouse.fr/~cheze/BoChClWe13_web.pdf).
- Poincare, 1891 article, read in the 1934 Oeuvres III reprint, printed
  pages 38--40 and 54--56 (latter PDF pages 64--66). Reprint SHA-256
  `3abc0152fe412f33d7f07bf28b95b2934ebe5a46372740eda624bff2518b51bf`.
  [Primary reprint](https://henripoincarepapers.univ-nantes.fr/chp/hp-pdf/hp1934oe.pdf).
  The sibling independently matched the original printed pages 165--166
  and 186--188, original PDF pages 5--6 and 26--28. Original SHA-256
  `42cab7b403d9dd71f944225421d8a5bfc7a9cf563fb8e8a80c604edbeae777a8`.
  [Original article](https://henripoincarepapers.univ-nantes.fr/chp/hp-pdf/hp1891rp.pdf).

Temporary PDF paths: /tmp/jc2-BoChClWe13_web.pdf and /tmp/jc2-hp1934oe.pdf.
Archival placement under literature is left to the controller because the
assigned durable-write scope permits this result file only. The proofs below
of the actual-source control and lengths are reconstructed independently.

## 1. Exact theorem convention and first missing source adapter

Let the ACTUAL Keller pair satisfy J(P,Q)=kappa!=0, and take coprime
integers 1<r<s. Set I=Q^r/P^s and

    E=r P D_P+s Q D_Q,
    E(P)=rP, E(Q)=sQ, div(E)=r+s.

Use the newly audited premise ker(E:C(x,y)->C(x,y))=C(I); I is primitive,
and its geometric generic fiber is integral. The complete affine zero set
is precisely P=Q=0, consisting generically of mu positive r,s nodes.
There is no other affine zero of the saturated field. None of these
premises removes projective infinity singularities.

The modern spectrum for reduced F/G of degree N is the set of target
values where a complete member is reducible, OR its affine degree drops
below N. Applied to F=Q^r,G=P^s, it includes the two marked values 0 and
infinity, since r,s>1 and both P,Q are nonconstant. It is not empty.
Theorem 13 gives |sigma(F,G)|<=d(d+1)/2+1 for a coprime degree-d field
with non-composite integral. It has no no-saddle hypothesis and gives no
relation to mu by itself. A degree bound is not a node bound.

Poincare's saddle theorem has a different convention. Throughout the
argument he assumes that ALL d^2+d+1 PROJECTIVE singular points are
distinct. His types 1--4 of remarkable members contain at least two
distinct homogeneous factors and require a saddle outside the nodes;
their count is bounded by the COMPLETE projective saddle count. Type 5,
a pure power of one irreducible homogeneous factor, is excluded from that
count. Whole multiple members are handled separately. His saddle has a
negative real rational eigenratio; positive nodes are not saddles.
The historical equal-eigenvalue term 'dicritique' must not be substituted
for modern dicriticality or used to exclude positive r,s basepoints.

Therefore the first unsupported adapter is either verification of the
original global distinctness hypothesis plus control of ALL infinity
saddles, or a replacement theorem retaining their degenerate corrections.
Affine absence of saddles supplies neither. The unqualified historical
sentence |sigma|<=d^2 in the modern paper cannot be applied literally with
its Definition 12: the actual pair P=x,Q=y gives d=1, primitive
I=y^r/x^s, and sigma={0,infinity}, hence |sigma|=2>1. Theorem 13 gives 2
and passes this control. The original types 1--4 count also passes.

## 2. Uniform actual Keller family showing the global premise fails

For every integer k>=2 set

    P=x, Q=y+x^k, J(P,Q)=1,
    E=r x partial_x+[s y+(s-rk)x^k] partial_y.

This is an actual polynomial automorphism pair, with mu=1, a primitive
I=Q^r/P^s, divergence r+s, exactly one finite zero, and eigenvalues r,s.
Write t=s-rk. It is nonzero: coprimality and r>1 forbid s=rk. The affine
field components are coprime; its degree is exactly k. Thus this example
retains the entire actual pair, rather than an abstract integrable field.

In homogeneous coordinates [X:Y:Z], its saturated foliation is defined by

    omega = -[s Y Z^k+t X^k Z] dX + r X Z^k dY
            +[(s-r)XY Z^(k-1)+t X^(k+1)] dZ.

Each coefficient has degree k+1 and contraction with the radial field is
zero. There is no common polynomial factor: any common factor divides
X Z by the dY coefficient, while the other two coefficients exclude both
X and Z. This is the ACTUAL saturated degree-k projective foliation.

At infinity in the X=1 chart, with w=Y/X,z=Z/X, the form is

    r z^k dw+[(s-r)w z^(k-1)+t] dz.

At z=0 its dz coefficient is t!=0, so there are no singularities in this
chart. The entire remaining infinity support is q=[0:1:0]. In the Y=1
chart u=X/Y,z=Z/Y a defining form, up to a scalar, is

    f du+g dz,
    f=z[s z^(k-1)+t u^k],
    g=u[(r-s)z^(k-1)-t u^k].

At q all terms have degree at least k>=2; its linear part vanishes. Its
zero is isolated: for u,z nonzero the two bracket equations contradict
each other, since their sum gives r z^(k-1)=0; on either axis only q
remains. This accounts for EVERY infinity singular point in this model.

## 3. Complete local zero conservation, including the infinity correction

Compute the local scheme length at q by intersection multiplicity:
write A=s z^(k-1)+t u^k and B=(r-s)z^(k-1)-t u^k. There are no common
curve factors between zA and uB. Additivity gives exactly

    I_q(zA,uB)=I(z,u)+I(z,B)+I(A,u)+I(A,B)
             =1+k+(k-1)+k(k-1)=k^2+k.

The first three terms follow by restricting to the appropriate coordinate
axis. For the last, (A,B)=(z^(k-1),u^k), since r,s,t are nonzero. Its
Artinian basis has k(k-1) monomials. Thus the affine origin contributes
length 1, and the COMPLETE infinity correction contributes k^2+k.
The sum is exactly k^2+k+1; all of it lies on only two support points.
In particular the hypothesis that all k^2+k+1 points are distinct fails
on this actual source for every k>=2. Nondegenerate affine zeros cannot
be substituted for the global hypothesis. Blowing up q requires a new
adapter and new singularity bookkeeping; it does not silently repair the
stated theorem on the original plane model.

## 4. The complete projective pencil also retains partial repetitions

Choose the unbounded subfamily k=s ell+1, ell>=1. Then kr>s and the
primitive pencil has total degree N=kr. Its reduced homogeneous pair is

    F_h=(Y Z^(k-1)+X^k)^r,
    G_h=X^s Z^(kr-s).

There is no common factor and no fixed infinity component. The marked
infinity member has TWO distinct repeated components, X and Z, with
multiplicities s and kr-s, but

    gcd(s,kr-s)=gcd(s,k)=1.

It is a partially repeated COMPLETE PROJECTIVE member, though its
complete affine member is just x^s. The Z factor is required by
homogenization and cannot be discarded in a projective saddle argument.
Their intersection is precisely the retained degenerate infinity point q.
The zero member is the pure power of the irreducible projective closure
of y+x^k=0. Generic members Q^r-aP^s (a!=0) are irreducible because the
polynomial automorphism carries them to v^r-a u^s. Their degree is kr.
Consequently the modern spectrum in this control is exactly {0,infinity}.

This is not an all-positive mu>1 falsifier and proves no inverse theorem.
It is an exact fullpair obstruction to transferring affine repeated-fiber
or no-saddle statements into complete homogeneous members while dropping
infinity. It also shows why absence of extra AFFINE whole multiple fibers
does not identify all PROJECTIVE whole-fiber gcds after homogenization.

## 5. Scoped outcome

Rejected adapter: actual Keller primitivity plus positive affine basezeros
=> all projective singular points distinct or no projective saddle budget.
The complete actual-pair family above violates distinctness and exhibits
unbounded infinity zero-scheme length and projective partial repetition,
even with mu=1. The modern spectrum degree bound survives but supplies no
mu bound. The historical saddle count survives only with its original
global hypothesis, complete infinity support, and exclusion of type 5.

Exact open producer: a fullpair infinity theorem bounding or allocating
these degenerate/projective corrections in a way that forces mu=1. Neither
affine saturation nor spectrum finiteness provides that inequality. No
single-field completeness claim or previously refuted escape argument is
used or revived here.
