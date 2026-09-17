# Full (2,3) exclusion on every square-free surface with at least three roots

16 September 2026. AUTHOR-PROOF; independent review pending.
This is a complete sector theorem with arbitrary finite negative tails.
It is NOT unrestricted JC2, NOT exclusion of all weights, and NOT exclusion
of the original two-root surface. It supersedes the surviving multiplicity
sector in notes 01-02 by using two previously uncombined coefficient rows.

## Theorem

Let T be any square-free complex polynomial of degree at least three, and
B_T=C[q,w,r]/(q^2r-T(w)), with bracket {q,w}=q^2, {q,r}=T', {w,r}=2qr.
There are NO F,G in B_T with constant nonzero bracket and maximal weights
(2,3) for wt(q,w,r)=(1,0,-2).

More generally, on a square-free T of degree at least two, every hypothetical
(2,3) pair has SQUARE-FREE leading root R. Hence T has degree exactly two,
and its marked scalar polynomial D is affine-Chebyshev. R may be a
nonzero constant. No bound on any coefficient degree or tail length occurs.

## 1. What is consumed from note 01

Its saturation and high-row calculation, with actual polynomiality and
Chau's stated theorem supplying the only external input, give legal
normalization

    A=qR+a(w),
    F=A^2+B,
    G=A^3+(3/2)AB+C,
    B=b(w)+sum_(j>=1)q^-j b_j(w),
    C=sum_(j>=1)q^-j c_j(w).                              (1)

The sums are finite; B,C are actual B_T elements. In particular every
coefficient is polynomial in w and T^ceil(j/2)|b_j,c_j. R!=0 and

    gcd(R,T)=1.

The formal parameter H=sqrt(F) is used solely for coefficient extraction.
It is not asserted to be rational, polynomial, or a coordinate. Replacing
q by (A-a)/R in (1), the implicit recursion for A in H^-1 divides only
by 2; its coefficients are polynomial in w. The exact bracket yields

    Ghat=H^3+g_1(w)H^-1+g_2(w)H^-2+g_3(w)H^-3+...,
    g_1=-3gamma/8, g_2=0, g_3'=kappa R/2, gamma!=0.        (2)

Nonzero gamma is essential. It follows from immersion of the actual
complete surface lines w=alpha,r=0 at roots alpha of T, not an assumed
genericity condition. One may scale gamma to 1, but it is retained below.
After that scaling D=-8g_3 has D'=-4kappa R and marks all roots of T R over
{+1,-1}, as proved in note 01.

## 2. The new exact congruence modulo R^2

Put t=H^-1. Expansion of the exact identity A^2+B=H^2 gives

    (A-a)^-1=t+a t^2+(a^2+b/2)t^3+O(t^4).

Consequently, after substitution into B,C,

    B=b+R b_1 t+(a R b_1+R^2 b_2)t^2+O(t^3),
    C=R c_1 t+(aR c_1+R^2 c_2)t^2
       +((a^2+b/2)R c_1+2aR^2 c_2+R^3 c_3)t^3+O(t^4).

The other exact identity is

    G=A(H^2+B/2)+C
      =H^3-(3/8)B^2 H^-1-(1/8)B^3 H^-3+C+O(H^-4).

Here B is the series above; its dependence on H is explicitly retained.
Thus

    g_1=R c_1-3b^2/8,
    g_2=aR c_1+R^2 c_2-3bR b_1/4,
    g_3=(a^2+b/2)R c_1+2aR^2c_2+R^3c_3
           -3R^2 b_1^2/8-3abR b_1/4-3bR^2b_2/4-b^3/8.  (3)

Define the polynomial

    K=a c_2+R c_3-3b_1^2/8-3b b_2/4.

Direct polynomial subtraction, WITHOUT division by R, gives

    g_3-(b^3-3gamma b)/16-R^2 K
       =a g_2+(b/2)(g_1+3gamma/8).                       (4)

Using (2) in (3)-(4) proves

    R c_1=3(b^2-gamma)/8,
    g_3=(b^3-3gamma b)/16+R^2 K.                        (5)

This is a consequence of the full mate equation at specific orders, not
a sufficient condition for a mate or an argument that finite jets imply
polynomiality. Every higher tail remains arbitrary; it simply cannot
contribute to these particular coefficients.

## 3. Repeated-root contradiction

Suppose R has a root alpha of multiplicity m>=2. The first equation in
(5) implies ord_alpha(b^2-gamma)>=m. Since gamma!=0, b(alpha)!=0, and
therefore ord_alpha b'>=m-1. Differentiate the second equation in (5):

    g_3'=3(b^2-gamma)b'/16+(R^2K)'.                     (6)

Both summands have order at least 2m-1, including all cancellation and
zero-coefficient strata. Hence ord_alpha(g_3')>=2m-1.
But the full bracket equation (2) gives ord_alpha(g_3')=m, because
kappa!=0. For m>=2, 2m-1>m. This is a contradiction. Thus R is square-free.
The argument also allows constant b or K=0; their orders are infinite
where appropriate, never smaller than the displayed bounds.

## 4. Exact global count closes the whole sector for deg T>=3

Scale gamma to 1 as in note 01. With N=deg R+1, D=-8g_3 has degree N.
At each of the N-1 distinct roots of R, D^2-1 has a double zero. All other
zeros are simple. There are exactly

    2N-2(N-1)=2

such simple zeros, also when R is constant and N=1. But every distinct root
of T is such a simple zero, since D takes +/-1 there and gcd(R,T)=1.
Therefore deg T<=2. This contradicts the theorem's assumption deg T>=3.

For deg T=2 this argument instead recovers the exact Chebyshev stratum of
note 01. It does not exclude that stratum or prove that any F,G realize it.

## 5. Application to all new k=2 polynomial lifts

The boundary branch at 22d4f70d076d5e85e0618c957a982adfb118cffd constructs
surfaces

    q^2 r=w(w^d+c^d), d>=2, c!=0,

and proves every plane polynomial mate of a lifted first coordinate
descends to the surface. The theorem above excludes the ENTIRE maximal-
weight-(2,3) sector of every one of these surfaces, including the cubic
q^2 r=w(w^2+4/9). No repeated-root alternative remains in this sector.
A mate of a different maximal weight is not excluded by calling it
'reducible': the required legal degree-reduction theorem is still absent.

## 6. Essential controls and unresolved global implication

Nonzero gamma is load-bearing. On the rational Poisson field C(q,w), put
R=3w^2/2, F=q^2R^2-2w, G=q^3R^3-3qwR+q^-1. Exact differentiation gives
{F,G}=-2, but R has a double root and gamma=0. There is no contradiction:
the coefficient 1 of q^-1 in G is not divisible by any nonconstant T,
so it is not an element of the required surface algebra. It is also a
control against deducing square-freeness from the local symplectic equation
alone without the two-root immersion argument producing gamma!=0.

For the two-root surface, Chebyshev scalar data persist. The explicit
truncated-pair control in note 01 has nonconstant bracket even though it
satisfies the scalar marked conditions. No finite tail solution is asserted.

The remaining JC2 gap is NOT 'repeat this finite check at higher degree'.
It is the unsupplied global reduction from arbitrary plane Keller pairs
to a proved sector. Within the original two-root producer, even maximal
weights (2,3) still require finite-tail termination in its Chebyshev stratum;
neither that termination nor reduction of other weights is proved here.

## 7. Verification

verify_squarefree.py independently expands the actual implicit A-series,
checks the full polynomial syzygy (4) without division, checks valuation
orders with independent repeated-root specializations, verifies the exact
rational gamma-zero control, and retains the sharp Chebyshev count. The
unbounded proof is sections 1-4, not the finite test range. No independent
review or whole-repository gate is claimed.
