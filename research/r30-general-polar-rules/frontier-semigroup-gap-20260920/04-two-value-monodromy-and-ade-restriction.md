# Two critical values restrict the maximal-gap ratios to A, E6 and E8

20 September 2026. **AUTHOR-PROOF CANDIDATE; independent review required.**
This continues `03-maximal-gap-and-two-nodal-fibres.md` (e85faa59).
Concurrent work was read through `309c73e0ede975cd91299e2e1c9460498bae5dc6`,
including `maximal-gap-target-algebra-normal-form.md`. That note correctly
shows that, once the weight-zero target pencil has been obtained, further
polynomial target multipliers do not fill the same semigroup gaps. The
argument here changes object to the monodromy of that ACTUAL target pencil.

No independent review, repository gate, or unrestricted JC2 proof is
claimed. The two-critical-value restriction on singularities is classical;
the contribution claimed here is its explicit adapter to note03, not a
novel ADE classification. See the precise prior-art/read-depth note below.

## 1. Exact result and applicability

Retain all source hypotheses of note03: coprime r,s>1, a primitive
nonmonomial common highest polynomial H of positive signed weight D,
J(P,Q)=kappa!=0, and

    b-a=(rs-r-s)D.

The target polynomial W constructed there has positive target weighted
leading part V^r-beta^r U^s (weights wt(U)=r, wt(V)=s). All lower terms
have target weight strictly below rs. It has exactly two critical values,
each fibre with g0=(r-1)(s-1)/2 ordinary nodes, and no other critical points.
All these are conclusions of the UNREVIEWED note03, not newly assumed
certified facts about every Keller map.

**Theorem.** Under these hypotheses,

    1/r+1/s>1/2.                                        (1.1)

Consequently, up to exchanging r,s, only

    (2,2k+1), k>=1;       (3,4);       (3,5)             (1.2)

remain. In particular the primitive maximal-gap sectors (3,7), (4,5)
and all other coprime pairs outside (1.2) are excluded. This says nothing
about nonmaximal gaps or proper-power common highest polynomials unless
a separate adapter first supplies the hypotheses.

The proof below isolates the standard Milnor/Seifert inputs and supplies
the remaining linear algebra. It does not use a real form of W, assume
that all its critical points are real, or equate a synthetic Hurwitz
record with an original polynomial source.

## 2. From the global polynomial to a nearby Morse perturbation

Put

    W_tau(U,V)=tau^(rs) W(U/tau^r,V/tau^s), tau!=0.

Every coefficient of a strictly lower target term tends to zero as tau
approaches zero, while the leading part is unchanged. Thus W_tau tends
to W_0=V^r-beta^r U^s in all derivatives on a fixed small ball.
The finite critical points of W_tau are exactly the coordinate-scaled
critical points of W. They are Morse, remain in two groups of g0, and
all tend to the origin; their two critical values are multiplied by
tau^(rs). There are exactly mu=(r-1)(s-1) of them.

Choose a Milnor ball and a Milnor tube for W_0 first. For sufficiently
small nonzero tau, boundary transversality persists and all the displayed
critical points lie inside the ball. The perturbed fibre is the Milnor
fibre of W_0, with a Lefschetz description having mu Morse critical
points and only TWO critical values. This is the standard nearby
morsification setting, not an assertion about a coordinate change on the
original source C[x,y]. The weighted scaling occurs in the target pencil.

The Milnor fibre of W_0 has genus g0 and one boundary component because
r,s are coprime. Its homological monodromy is semisimple of finite order:
the weighted rotation (U,V)->(exp(2pi i/s)U,exp(2pi i/r)V) realizes it
and its rs-th power is the identity. Only its action on homology is
needed; no claim of boundary-pointwise finite-order monodromy is made.

## 3. Two groups of vanishing cycles force a definite Seifert form

Choose paths from a common regular value to the two critical values.
The g0 vanishing cycles over either value can be realized disjointly,
since its Morse points have disjoint Milnor neighbourhoods and the cycles
are transported along the same path. A small separation of values within
each group supplies a distinguished system of all mu vanishing cycles,
ordered with the first group followed by the second. These cycles form
a basis of the first homology of the Milnor fibre.

The standard distinguished-basis Seifert rule gives, up to one overall
orientation sign, the triangular matrix

    L = [ I  A ]
        [ 0  I ],                                       (3.1)

where A is a real (indeed integral) g0 by g0 matrix. Disjointness inside
each group makes the off-diagonal entries within its diagonal block zero;
the diagonal entries of individual Morse vanishing cycles are one in
this convention. The intersection form is L-L^t and the homological
monodromy is conjugate to (L^t)^(-1)L or its inverse, depending on the
choice of loop orientation. Both choices have the same properties used
below.

For every singular value sigma of A, an orthogonal singular-value
change of basis reduces that monodromy to a block conjugate to

    [ 1      sigma       ]
    [ -sigma 1-sigma^2   ].                              (3.2)

Its eigenvalues have product one and sum 2-sigma^2. If sigma>2, they
are not both of modulus one. If sigma=2, the block has a nonzero
nilpotent part at eigenvalue -1 and is not semisimple. Finite-order
semisimple monodromy therefore forces EVERY sigma<2. It follows that

    L+L^t = [ 2I  A  ]
            [ A^t 2I ]

is positive definite. Thus the symmetrized Seifert form of the (r,s)
torus knot is definite, up to global orientation sign.

This is not the invalid general claim that finitely many distinct
critical values give independent transported relations. Independence here
comes from a complete Milnor distinguished basis, with all mu critical
points in a fixed Milnor tube. The two groups were supplied by note03's
complete critical-point budget.

## 4. Direct calculation of the torus-knot definiteness threshold

For n>=2 let Lambda_n be the (n-1) by (n-1) matrix with diagonal entries
one, superdiagonal entries minus one, and all other entries zero. The
Milnor Seifert form for V^r-beta^r U^s is, up to orientation and basis,

    Lambda_r tensor Lambda_s.

This is the standard sum/product calculation for the one-variable powers;
its exact classical input is specified in section 7. It is a Seifert-form
statement for this actual Milnor fibre, not a generic polynomial-map
classification.

Put C_n=Lambda_n+Lambda_n^t and K_n=Lambda_n-Lambda_n^t. The symmetric
matrix C_n has diagonal 2 and neighbouring entries -1; it is positive
definite (its quadratic form is the sum of consecutive squared
differences with both endpoint values zero). Define the real skew matrix

    A_n=C_n^(-1/2) K_n C_n^(-1/2).

The symmetrized tensor Seifert form is congruent over R to

    (1/2)(I tensor I + A_r tensor A_s).                 (4.1)

The eigenvalues of A_n are i*cot(j*pi/n), 1<=j<n, up to ordering/sign.
Here is a direct derivation rather than a numerical spectrum claim.
The generalized equation K_n v=lambda C_n v, with v_0=v_n=0, reads

    (1+lambda)v_(j-1)-2lambda v_j+(lambda-1)v_(j+1)=0.

The characteristic roots are 1 and rho=(lambda+1)/(lambda-1). The endpoint
conditions give rho^n=1, rho!=1. Hence
lambda=(rho+1)/(rho-1)=-i cot(j*pi/n), yielding the stated spectrum.

Thus the least eigenvalue in (4.1) is

    (1/2)(1-cot(pi/r)cot(pi/s)).                         (4.2)

If this quantity is nonpositive, the symmetrized tensor cannot be
positive definite. Nor could it be negative definite: its original
matrix has positive diagonal and hence positive trace. Conversely (4.2)
positive makes all its eigenvalues positive. Therefore definiteness is
equivalent to cot(pi/r)cot(pi/s)<1, namely (1.1).

Combining this with section 3 proves the theorem. Enumerating the coprime
integers with r,s>1 and 1/r+1/s>1/2 gives precisely (1.2). These are the
binomial simple plane singularities of types A_(2k), E6 and E8; the name
is not needed for the inequality or the enumeration.

## 5. The surviving target pencils are genuine: an explicit E6 control

The conclusion cannot be strengthened by claiming that two maximally
nodal fibres themselves never exist. Besides the V^2-Chebyshev_(2k+1)(U)
controls in note03, take alpha in C with alpha^4=1728 and put

    W_E6(U,V)=V^3+U^4+alpha V U^2-3V-(alpha^3/24)U^2.   (5.1)

Its leading target weights are (wt U,wt V)=(3,4), corresponding to
(r,s)=(3,4). There are exactly six Morse critical points, three at value
2 and three at value -2.

Indeed W_U=2U(2U^2+alpha V-alpha^3/24). At U=0, W_V=3V^2-3, giving
V=+/-1 and values -/+2. The Hessians are nonsingular because
(alpha^2/24)^2=3, so alpha V-alpha^3/24 never vanishes there.
For U!=0 put U^2=-(alpha V-alpha^3/24)/2. The restriction is

    V^3-3V-(alpha V-alpha^3/24)^2/4.

After V=z+alpha^2/12 this equals z^3-3z: the constant is
alpha^6/6912-alpha^2/4=0. Thus z=+/-1, each with two distinct nonzero
values of U, gives the other four points at -/+2. Nonsingularity follows
from W_UU=8U^2 and the second derivative 6z of the reduced polynomial.

Both exceptional fibres are irreducible with one place at infinity and
three nodes, so their normalizations have genus zero by note03's
pole-order/delta count. Equation (5.1) is a TARGET PENCIL CONTROL only.
It supplies neither P,Q in the original source nor a polynomial Keller
counterexample. The full original-source realization remains the problem.

## 6. Exact impact on the research frontier

Under the primitive maximal-gap hypotheses we now have

    original polynomial Keller pair
       -> finite polynomial target cancellations
       -> two maximally nodal rational target fibres
       -> two-value morsification of V^r-beta^r U^s
       -> definite Seifert form
       -> (r,s) in the list (1.2).

The first three steps were supplied by notes01--03. The last restriction
is a classical singularity-theoretic consequence with its adapter proved
here. It eliminates whole coprime-ratio families, not bounded source
degrees. Arbitrary lower signed-weight source terms remain present.

Still OPEN: the original-source extension problem for the A/E6/E8 target
pencils; other numerical-semigroup gaps; nonintegral (b-a)/D; proper-power
H; and arbitrary positive-essential boundary charts not covered by this
signed-face hypothesis. The concurrent target-normal-form theorem means
that repeating the same cancelled-multiplier search after T has weight
zero cannot remove these remaining cases.

## 7. Imports, read depth, and review obligations

Classical inputs: Milnor stability under sufficiently small perturbation;
a distinguished vanishing-cycle basis for a complete morsification;
Picard--Lefschetz/Seifert triangularity and monodromy; and the tensor
Seifert form of the sum of two one-variable powers. Sections 2--4 state
exactly where each is used. The finite-order monodromy, block-matrix
restriction and cotangent threshold are derived explicitly.

Primary sources read:

* N. A'Campo and P. Portilla Cuadrado, *Plane curve singularities via
  divides*, arXiv:2503.10424v1, sections 2, 5 and 7. In particular section
  7 displays triangular Seifert blocks and T=(S^t)^(-1)S. The paper's
  divide-specific real constructions are NOT imposed on the complex W;
  the general distinguished-basis theorem is the import above.
* L. Kauffman and E. Ogasa, *Brieskorn submanifolds, local moves on knots,
  and knot products*, arXiv:1504.01229v5, Definition 5.3, the description
  of the two-variable torus knot, and Note 6.9. The displayed Lambda
  matrices and product formula were checked in the PDF images on printed
  pages 22 and 25. Theorem 5.4 has q>=3 and is NOT applied to q=2; the
  one-dimensional case uses the product statement, which explicitly
  includes empty knots/one-dimensional links.

https://arxiv.org/html/2503.10424v1
https://arxiv.org/pdf/1504.01229

Prior-art warning: Durfee's *Fifteen characterizations of rational double
points and simple critical points*, L'Enseignement Math. 25 (1979),
conditions B6 and B9, reports A'Campo's classical two-critical-value
characterization and the reciprocal-weight test. Those exact pages were
read, but the original 1974 ICM article was not obtained in this run.
This note does NOT claim that characterization as newly discovered, nor
use an unread original as a reconstructed proof. The special binomial
case needed here is the written matrix argument in sections 2--4.

Fresh independent review must check the complete Milnor-tube adapter,
the grouped distinguished basis, signs and invariance of the Seifert
form, the precise two-variable product input, and the cotangent spectrum.
It must also audit note03's earlier source-to-pencil theorem. No finite
matrix experiment or review of a downstream inequality replaces those
hypotheses. No review or repository gate is reported as executed here.
