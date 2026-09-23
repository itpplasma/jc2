# Three or more marked Seifert caps cannot occur in a Stein trace

23 September 2026. Connector contribution; AUTHOR-PROOF, not independently reviewed.
Base read: `ec86ae62e6164044823bd934ef905a4466f1480e` (initial base `e0a0211c`).
Target: the smooth, residue-one, coprime-end subcell of FA/06 R3.
New result: an all-number-of-caps topological consumer, with a separate finite-family
source adapter in `source-adapter.md`. No affine-type A1-fibration is assumed.
The already committed `w7r2-r1-yside-fibration-cap` result bypasses the R1
fibration detour; it is not a result of this contribution.
No authoritative status or other worker's file is changed.

## 1. Exact topological contract

Let W be the oriented four-dimensional trace obtained by attaching k>=3
ordinary smooth 2-handles to the standard oriented B4 along an oriented
link K_1,...,K_k in its boundary S3. Assume:

(T1) These knots are fibres of ONE oriented Seifert fibration of this S3,
with orientable base, and are oriented in the positive fibre direction.
The multiplicity of K_i is a_i>=1 (a_i=1 means regular).

(T2) Write lambda_i for its positive meridian, ell_i for its preferred
zero-linking longitude, n_i in Z for its actual handle framing, and
m_i=ell_i+n_i lambda_i for the framed parallel. On its peripheral torus,
the positive regular-fibre class h satisfies the LITERAL signed equality

    h = a_i m_i - lambda_i.                              (1)

(T3) W embeds orientation-preservingly as a codimension-zero submanifold
of a Stein surface. Its handles need not form a Stein handle presentation.

**Theorem T.** Contracts (T1)--(T3) are incompatible.

This is a statement about an actual embedded trace, not about an abstract
intersection matrix, an outgoing homology sphere, or an unspecified filling.
In particular the coefficient -1 in (1) is indispensable.

## 2. Two regular attaching fibres give a sphere of square +2

Suppose K_i,K_j are regular. Let ell=lk(K_i,K_j), with the orientations
in (T1). A regular fibre on the boundary of a small neighbourhood of K_i
has linking number ell with K_i: move a distinct regular fibre along an
arc in the regular part of the Seifert base to a fibre near K_i. The arc
can avoid every other specified fibre and every exceptional point.
This isotopy never crosses K_i. Equivalently, all pairs of distinct
oriented regular fibres have the same linking number.

For a regular component, (1) says

    h = ell_i + (n_i-1) lambda_i.

Taking linking with K_i gives n_i-1=ell. Likewise n_j-1=ell. Thus the
actual two-component submatrix of the handle intersection form is

    [ ell+1   ell   ]
    [ ell     ell+1 ].                                   (2)

The preimage of an arc in the base joining the two regular points,
avoiding all other marked and exceptional points, is an embedded annulus
in S3 with boundary K_i union (-K_j). Push its interior into B4 and cap
its two boundary circles with the two handle cores. After rounding this
is an embedded sphere S in W, in the class v_i-v_j of the handle basis.
No mutual disjointness of all closed handle-basis surfaces is assumed.
The other handles do not interfere: the annulus avoided their attaching
knots, and its interior has been moved into B4.

Equation (2) gives

    S.S = (ell+1)+(ell+1)-2ell = 2.                       (3)

A closed sphere of positive square is impossible in a Stein surface by
Stein adjunction [F, Appendix, Theorem II]. Its class is nonzero already
because its square is 2. This argument uses neither the sign of ell nor
the value of c1, a determinant, an Euler-defect budget, or a knot genus.

## 3. The sole remaining pattern is three caps with two exceptional ones

A Seifert fibration of S3 with orientable base has at most two exceptional
fibres. If it has two, they are the two unknot cores of a genus-one
splitting, hence form a Hopf link, and their multiplicities are coprime;
see [AG, section 5.6.2] and the standard weighted-circle models there.
Orientation reversal allows either sign of their oriented linking.

Consequently, unless section 2 applies, k=3 and exactly two attaching
fibres K_1,K_2 are exceptional, of orders a,b>1. There are no further
exceptional fibres. Put epsilon=lk(K_1,K_2) in {+1,-1}.
A regular fibre in a neighbourhood of K_2 represents b times its core
there. It therefore links K_1 exactly epsilon*b times. Similarly a regular
fibre links K_2 epsilon*a times. Taking linking in (1) now forces

    a*n_1-1=epsilon*b,     b*n_2-1=epsilon*a,
    n_1=(1+epsilon*b)/a,   n_2=(1+epsilon*a)/b.            (4)

If epsilon=+1, an integral n_1 is strictly positive. Since K_1 is an
unknot, a disk pushed into B4 and capped with its handle core is an
embedded sphere of square n_1>0 in W. Again Stein adjunction forbids it.
If n_1 is nonintegral, the handle contract was already impossible.

If epsilon=-1, reorder so a<=b. Then

    -1 < (1-a)/b < 0.

Thus n_2 is not an integer, contradicting its status as an actual smooth
handle framing. These cases are exhaustive, proving Theorem T. QED.

## 4. Source consequence and exact review boundary

`source-adapter.md` gives an AUTHOR-level extension of the reviewed
one-/two-corner construction to any FINITE number k of smooth residue-one
missing primes on the SAME finite normalizer. It aims to supply (T1)--(T3)
for the complete irreducible coprime-end source; its decisive input is the
common marked slope h=a_i*m_i-lambda_i, not a separate A1-ruling of Y.

With that adapter, Theorem T excludes the k>=3 smooth residue-one subcell
of R3, without a bound on I, mu or k. Together with the existing scoped
one-prime and two-prime consumers this would remove every k at these
hypotheses. It does not cover singular Y, higher residue degrees, singular
missing curves, reducible support or nonprimitive/special infinity.

Fresh review must distinguish two questions: the proof of Theorem T under
(T1)--(T3), and whether the full source adapter supplies precisely those
signed, simultaneous interfaces. No independent review occurred here.
Do not promote the source corollary merely because the arithmetic passed.

## 5. Controls and executed checks

Changing (1) to h=m_i+lambda_i on two regular components gives n_i=ell-1
and sphere square -2, not +2. Thus an unmarked slope or a forgotten sign
destroys the decisive contradiction. Replacing S3 by a homology sphere
also destroys section 3: three exceptional orders are then possible.
For instance the formal orders (2,3,5) with product 30 give integral
numbers 1/a_i-30/a_i^2=(-7,-3,-1); integrality alone is not an S3 test.
This is only an arithmetic control, not a Keller source or a Stein trace.

Executed: `python3 check_algebra.py` (Python standard library, exact
Fractions). PASS: 201 regular-link framings and sign mutations; 10,000
exceptional-order pairs in both Hopf orientations; 8,636 finite cap
patterns with 3<=k<=8 and exceptional orders <=11; the (2,3,5) control.
The unbounded theorem is the proof above, not this finite enumeration.
The script certifies no collar, source marking, embedding or topology.

## References

[F] Franc Forstneric, *Stein domains in complex surfaces*, J. Geom. Anal.
13 (2003), 77--94, Appendix Theorem II, printed p.91, DOI
10.1007/BF02930998. Primary author PDF read, including the theorem and
proof: https://users.fmf.uni-lj.si/forstneric/papers/2003J.Geom.Anal.pdf
Only the positive-square sphere consequence is needed here.

[AG] Bernhard Albach and Hansjoerg Geiges, *Surfaces of section for Seifert
fibrations*, Arnold Math. J. 7 (2021), 573--597, section 5.6.2,
DOI 10.1007/s40598-021-00184-w. Primary published section read. Its
circle-action coordinates may label orders oppositely to axes; here a,b
always mean the multiplicities of K_1,K_2 themselves. Both orientations
are handled explicitly in (4).
