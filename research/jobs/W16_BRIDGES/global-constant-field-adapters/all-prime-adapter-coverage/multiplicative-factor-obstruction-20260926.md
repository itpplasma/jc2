# The singleton matrix target is a multiplicative factor, not another unit block

26 September 2026. AUTHOR PROOF AND SCOPE REPAIR; independent review required.
Consumer W16_SCOPE_ASSEMBLY, existing all-prime-adapter-coverage owner.
Inputs: actual Keller source R=C[P,Q] subset S=C[x,y], fields K subset L,
finite normalization A, Y=Spec A, X=Spec S open in Y. No replacement source.

## 1. The source-diagonal split is an ALGEBRA product

There is a natural finite S-algebra

    C=A tensor_R S,
    epsilon:C->S, a tensor s |-> a*s.

The associated section X->Y times_(Spec R) X is closed since Y->Spec R is
finite/separated. Its image is also open: in the open subscheme
X times_(Spec R) X it is the diagonal of the etale map X->Spec R.
The diagonal of an unramified map is open. Thus

    C = S x C_off                                       (1)

as S-ALGEBRAS, not just as free modules. A is finite locally free over R
(normal surface plus regular two-dimensional base, as in the original
packet), so C_off is finite locally free over S of rank mu-1. It is normal,
because C is etale over A and A is normal; it need not be etale over S.

Every missing-boundary ideal b extends to

    b tensor_R S = S x J_off                            (2)

inside (1). Its projection to S is S because bS=S. This applies to all r,
not only the singleton. The existing module split is the underlying
module of (1)-(2), and loses the multiplication on C_off.

Primary facts checked in Stacks, tags 024T and 02G3: sections of separated
maps are closed, and diagonals of unramified maps are open. The restriction
to the actual source open is essential; Y->Spec R need not be unramified.

## 2. What a second rank-one algebra factor means exactly

The S-algebra homomorphisms C->S correspond bijectively to Aut_K(L).
Indeed such a homomorphism restricts to an R-algebra map A->S. After
inverting R minus zero it maps the field L into L and fixes K; hence it
is injective. A finite-dimensional K-linear injection L->L is surjective,
so this is a K-automorphism. Conversely every K-automorphism preserves A,
the integral closure of R in L, and therefore gives A->A->S.

Each associated section is an open-and-closed S factor. For the section
from sigma, its image in Y is sigma(X) or sigma^(-1)(X), according to the
contravariant convention; the finite map is etale there because it is
etale on X. The argument of section 1 applies there. Consequently a
SECOND rank-one S-ALGEBRA factor of C is exactly a nonidentity
K-automorphism of L. A second unit block in a presentation matrix does
not imply this.

## 3. Singleton sources have no such second algebra factor

Assume Y minus X is exactly one prime M. Its normal ramification index e
must be >=2 for a hypothetical noninverse. Otherwise the finite map
Y->A2 is unramified in codimension one: it is already etale on X.
Purity of branch locus (Stacks 0BMB, finite normal source and regular target)
makes it etale everywhere. A connected finite etale cover of complex A2
has degree one. This gives the existing terminal inverse conclusion,
contrary to the hypothetical noninverse.

Since e>=2, M is now the unique ramified prime of Y->A2. Every sigma in
Aut_K(L) preserves the ramification locus and therefore M and its complement
X. Thus it restricts to a polynomial automorphism of S over R.

The group G=Aut_K(L) is finite. Its action on X is free: if a nonidentity
element fixes a point, the local inverse theorem for the etale map F makes
it the identity in an analytic neighborhood (F o sigma=F), hence everywhere.
A free finite algebraic action has an affine quotient X/G and is a finite
covering in the complex topology. Euler characteristic gives

    1=chi(C^2)=|G|*chi(X/G).

The rightmost characteristic is an integer; therefore |G|=1. We have proved

    r=1 and noninverse => Aut_K(L)=1
                       => C_off has no S-algebra character.           (3)

The same argument applies whenever the complete missing boundary is
exactly the codimension-one ramification support. It does NOT assume
all missing primes are ramified in general. A nonidentity field symmetry
in the general case must fail to preserve the actual source open.

The no-free-finite-action fact in characteristic zero is also recorded
by Fleischmann--Woodcock, Mathematical Proceedings of the Cambridge
Philosophical Society 165 (2018), 109-135, DOI 10.1017/S0305004117000317;
only its primary abstract was checked. The Euler argument above supplies
the proof needed here without importing its positive-characteristic results.

## 4. Why the two differentiated matrix equations are insufficient

For any polynomial matrices MN=NM=h I and any derivation delta, the identity

    (delta M)N+M(delta N)=delta(h) I                     (4)

follows by differentiation. It imposes no new condition on the polynomial
entries. In particular, differentiating target-coordinate matrices is NOT
proof that the unique field derivations extend as regular connections to A,
to its boundary ideal, or to C_off. Such extension is extra mathematics.

There is a sharp module-versus-algebra control valid even at total rank 5.
Set S=C[X,Y], B=S[T]/(T^4-X), C=S x B and J=S x (T). Both C and J are free
S-modules of rank 5, C is normal, and J->C factors multiplication by h=X.
In appropriate module bases its matrices are

    M=diag(1,X,1,1,1), N=diag(X,1,X,X,X), MN=NM=X I_5.

All equations (4) hold for BOTH partial_X and partial_Y. There are four
unit module blocks. Nevertheless B has no S-algebra character: it would
send T to a polynomial t with t^4=X, impossible by the X-adic valuation.
The residual field derivation satisfies partial_X T=1/(4T^3), which has
an actual ramification pole. This distinguishes entrywise derivatives
from a regular connection.

This is a countercontrol to the weakened matrix/differentiation inference,
NOT a Keller source or an example of the complete R subset A subset S
contract. In particular it does not refute a source-specific producer of
a second algebra character.

## 5. Exact equations that a successful matrix attack must actually solve

Choose an S-basis e_i of C_off and retain its full multiplication tensor:

    1=sum_i u_i e_i,       e_i e_j=sum_k c_(ij)^k e_k.

A second algebra factor is equivalent to polynomials t_i in S satisfying

    sum_i u_i t_i=1,
    sum_k c_(ij)^k t_k=t_i*t_j       for EVERY i,j.      (5)

These are unit and multiplicativity equations, not only rank or linear
compatibility conditions. In the singleton case (3) makes a source-derived
solution to (5) a genuine contradiction. Differentiating (5) is legitimate
only while keeping its quadratic equations and their same algebra tensor.

This supplies the missing precise consumer for the proposed second-factor
strategy. It does NOT construct a solution of (5). In particular a further
unimodular row of the matrix M, by itself, cannot be reported as that solution.
A useful next result must force multiplicativity from a NEW actual-source
constraint, or derive a forbidden pole using the actual multiplication and
ramification connection. The automatic identities (4) alone are exhausted.

References checked as primary HTML: https://stacks.math.columbia.edu/tag/024T ;
https://stacks.math.columbia.edu/tag/02G3 ;
https://stacks.math.columbia.edu/tag/0BMB . No global graph node is promoted.
