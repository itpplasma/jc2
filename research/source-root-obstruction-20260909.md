# Source-minimal Keller pairs and the cyclic-root obstruction

9 September 2026. Author derivation; no independent review or promotion.
JC2 remains open. This attempt does not exclude an actual Keller pair at
minimum source scale and does not construct an inverse.

The full Jacobian equations give a finite expression whose selected
expansion at infinity has degree two. The expression belongs to a cyclic
extension of the source field. In the nondividing case it necessarily has
nontrivial conjugates, most of which retain degree `deg P + deg Q`.
Consequently this expression cannot supply a polynomial source reduction.
Taking its trace returns a target shear of the original degree. These are
exact obstructions for the hypothetical actual Keller pair, rather than
examples obtained by dropping its Jacobian equation.

## The actual polynomial setup

Let `S=C[x,y]`, `L=C(x,y)`, and write the Jacobian bracket as `{ , }`.
Assume an actual pair satisfies

\[
 \{P,Q\}=\kappa\in\mathbb C^*,\qquad
 m=\deg P=Kd,\quad n=\deg Q=Ke,\quad
 \gcd(d,e)=1,\quad 1<d<e.
 \tag{1}
\]

Choose the pair in its source orbit so that `K` is minimal. Every operation
below that changes the source polynomial ring is identified explicitly.
Neither polynomial degree nor the cyclic-root index below is the generic
degree of the actual Keller extension.

Write

\[
 P_m=H^r,\qquad \deg H=k,
 \tag{2}
\]

where scalars have been absorbed into `H`, and `r` is maximal. Thus `H` is
not a proper power. The inherited leading proportionality gives

\[
 Q_n=cH^\ell,\quad c\ne0,\qquad
 r=hd,\quad \ell=he,\quad K=hk
 \tag{3}
\]

for an integer `h>=1`. In particular `r>1` and `r` does not divide `ell`.
The next calculation uses all homogeneous Jacobian equations down to the
nonzero constant term.

## The first inhomogeneous coefficient

Use the completion whose elements are sums of homogeneous rational
functions in `S[H^{-1}]`, with integer degrees bounded above. In this
completion the binomial expansion defines

\[
 z=H\left(1+\frac{P-P_m}{P_m}\right)^{1/r},
 \qquad z^r=P,\qquad \deg_\infty z=k.
 \tag{4}
\]

Here `deg_infty` is the largest homogeneous degree of this selected
expansion. It agrees with ordinary degree on `S`; it is not a bound on
all conjugates of an algebraic element.

For completeness, the cancellation used below follows from an elementary
centralizer calculation. If a nonzero rational homogeneous function `V`
has degree `s` and `{H^r,V}=0`, Euler's identity in the chart `y=tx`
gives `V^k=c_0 H^s`. At every linear factor of `H`, valuations therefore
satisfy `k v(V)=s v(H)`. The multiplicities of the factors of `H` have
greatest common divisor one, by maximality in (2). Hence `k|s`, and
`V=c_1 H^{s/k}`.

Start with `Q`. Suppose the current remainder has degree `s>2-m`. Its
Jacobian with `P` is still `kappa`, so its highest homogeneous term
commutes with `P_m`. The preceding calculation permits subtraction of a
constant multiple of `z^{s/k}`. The degree decreases by at least one.
After finitely many such subtractions, one obtains a Laurent polynomial
in one symbol,

\[
 \Lambda(z)=\sum_{j\in I}c_jz^j,\qquad
 (2-m)/k<j\le\ell,\qquad c_\ell=c,
 \tag{5}
\]

such that

\[
 \mathcal R=Q-\Lambda(z),\qquad
 \deg_\infty\mathcal R=2-m,\qquad
 \{P,\mathcal R\}=\kappa.
 \tag{6}
\]

Equality of the degree in (6) is forced: a smaller degree would make the
Jacobian have negative degree. This finite subtraction is a calculation
in the completion, not a sequence of polynomial automorphisms.

Multiplication by `P` gives

\[
 \Theta=P\mathcal R
       =PQ-\Phi(z),\qquad
 \Phi(z)=\sum_{j\in I}c_jz^{r+j},
 \tag{7}
\]

and the exact identities

\[
 \deg_\infty\Theta=2,\qquad
 \{P,\Theta\}=\kappa P.
 \tag{8}
\]

Every exponent in `Phi` is positive: `k(r+j)>2`. Thus (7) is a finite
polynomial expression on the cyclic cover, even when (5) had negative
powers.

Let `Theta_2` denote the leading homogeneous part of the selected
expansion. Equation (8) gives

\[
 \{P_m,\Theta_2\}=\kappa P_m.
 \tag{9}
\]

Although initially rational, `Theta_2` has no poles. To see this at a
linear factor, take that factor as `x`, let its multiplicity in `P_m` be
`a>0`, and suppose `Theta_2` has a pole of order `b>0`. The leading
terms along `x=0` have the form

\[
 P_m=x^a(\alpha y^{m-a}+O(x)),\qquad
 \Theta_2=x^{-b}(\beta y^{b+2}+O(x)),
 \quad \alpha\beta\ne0.
\]

Their bracket has `x`-order `a-b-1`, with nonzero coefficient
`alpha beta (2a+bm)`. The right side of (9) has order `a`, a
contradiction. All possible denominator factors belong to `H`, so
`Theta_2` is a homogeneous quadratic polynomial.

The linear vector field `{ ,Theta_2}` has trace zero and has `P_m` as an
eigenvector with nonzero eigenvalue `kappa`. Its matrix cannot be
nilpotent. Diagonalizing it, with a determinant-one linear source change,
gives

\[
 P_m=A x^a y^b,\quad a+b=m,\quad a\ne b,\qquad
 \Theta_2=\frac{\kappa}{a-b}xy.
 \tag{10}
\]

Indeed the eigenvalues on degree-`m` monomials are distinct, so only one
monomial can occur. This recovers the classical two-point and unequal
exponent restriction. It is not claimed as new mathematics or as a
contradiction.

## The minimum consumes the positive Newton boundary

The one external reduction used here is Abhyankar's
[Theorem (18.13)](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr57.pdf),
under its characteristic-zero and nonzero constant-Jacobian hypotheses.
For a positive weight with unequal entries, a nonmonomial leading form
has the specified triangular-coordinate form, and the corresponding
source change strictly lowers ordinary degree. The exact source is
recorded below.

This yields a useful description of the minimum in (1). In the linear
coordinates (10), suppose a support point of `P` has first exponent
larger than `a`. Increase the first positive weight from one until the
first tie with `(a,b)`. The resulting leading form is nonmonomial, its
weight entries are unequal, and Abhyankar's triangular change lowers
`deg P`. The inherited source-ratio theorem then lowers `K`, contrary to
the chosen minimum. The same argument applies to the second exponent.
Therefore

\[
 \operatorname{supp}P\subseteq[0,a]\times[0,b].
 \tag{11}
\]

Neither `a` nor `b` can vanish: (11) would make `P` a nonlinear
polynomial in one variable, whose derivative cannot divide a nonzero
constant Jacobian. Thus `a,b>0`. Weighted-ratio invariance similarly
places `Q` in the rectangle with northeast corner
`(ae/d,be/d)`. These corner coordinates are integers, so `d|a,b`.

Consequently the remaining source-minimal case has two positive unequal
corner exponents, and

\[
 r=\gcd(a,b),\qquad
 k=(a+b)/r\ge3.
 \tag{12}
\]

This is the classical rectangular reduction. It exhausts the positive
Newton boundary in this argument; it does not remove the polynomial
coefficients inside the rectangle.

## The quadratic expression cannot descend

The cyclic cover in (7) is an actual algebraic change of field. The
Keller condition makes `P` squarefree: a repeated irreducible factor of
`P` would divide both `P_x` and `P_y`, and hence divide `kappa`.
Eisenstein at any irreducible factor of `P` now proves that `z^r-P` is
irreducible over `L`. In particular

\[
 \widetilde S=S[z]/(z^r-P)
 \quad\hbox{is finite free of rank }r\hbox{ over }S,
 \qquad [L(z):L]=r.
 \tag{13}
\]

The derivation `{P, }` extends with `{P,z}=0`. Thus (8) holds in this
finite algebra, and `Theta` is integral over `S`. Integrality supplies
no membership in `L`.

For `zeta` in the group of `r`th roots of unity, the deck conjugate is

\[
 \Theta_\zeta
 =PQ-\sum_{j\in I}c_j\zeta^jz^{r+j}.
 \tag{14}
\]

The term with `j=ell` has the same degree `m+n` as `PQ`; every other
term has smaller degree. Therefore

\[
 \zeta^\ell\ne1
 \quad\Longrightarrow\quad
 \deg_\infty\Theta_\zeta=m+n,
 \tag{15}
\]

with leading term `(1-zeta^ell)P_m Q_n`. Exactly
`r-gcd(r,ell)=h(d-1)` conjugates satisfy (15). The selected conjugate
has degree two, so

\[
 \boxed{\Theta\notin L.}
 \tag{16}
\]

This conclusion uses the actual nondividing degree ratio; there is no
exceptional choice of lower coefficients that makes this numerator
rational. In particular it cannot lie in `S`, in the actual finite
normalization contained in `L`, or in the image of a polynomial source
coordinate under a source automorphism.

Averaging has an equally explicit outcome. Since `j>-r`, a multiple
of `r` in the range (5) is nonnegative. Hence

\[
 \frac{\operatorname{Tr}_{L(z)/L}(\Theta)}{rP}
 =Q-\sum_{\substack{j\in I\\r\mid j}}c_jP^{j/r}.
 \tag{17}
\]

The polynomial subtracted on the right has degree strictly below `n`,
because `r` does not divide `ell`. The degree remains `n`, and the
trace itself has degree `m+n`. This repair returns an ordinary target
shear without a degree decrease.

The norm cannot retain the quadratic bound either. Every conjugate
satisfies `{P,Theta_zeta}=kappa P`, which forces its selected expansion
to have degree at least two. Multiplication adds these degrees, giving

\[
 \deg\operatorname{Norm}_{L(z)/L}(\Theta)
 \ge h(d-1)(m+n)+2h.
 \tag{18}
\]

The norm is in `S` because it is integral and belongs to `L`. Equation
(18) identifies the degree paid by this descent.

Replacing `z` by a polynomial approximation does not provide a source
coordinate either. Any polynomial with leading form `H` in (12) has two
distinct linear factors at infinity. A polynomial coordinate of the
plane has leading form equal to a power of one linear form, as follows
from the reduced affine/triangular word for an actual automorphism.
Thus lower terms cannot turn this approximate root into a source
coordinate. The [Jung theorem](https://arxiv.org/pdf/math/0408077v1)
used here is only about actual automorphisms, with the primary source
already checked in the project.

## The exact remaining obstruction

The first false inference in the attempted reduction is

\[
 \Theta\text{ integral over }S,
 \quad\deg_\infty\Theta=2
 \quad\Longrightarrow\quad
 \Theta\text{ is a quadratic polynomial in }x,y.
 \tag{19}
\]

Equations (13)--(16) disprove that inference within the hypothetical
actual Keller pair: the chosen expression necessarily lies outside the
source field. Trace, norm, and a polynomial approximate root have the
specific failures (17), (18), and the two-factor obstruction above.
Source minimality controls none of the other deck branches.

The full coefficient problem remains present. Writing
`P=sum P_i` and `Theta=sum_(s<=2) Theta_s`, its exact recurrence is

\[
 \sum_{i=0}^{\min(t,m)}
 \{P_{m-i},\Theta_{2-t+i}\}
 =\begin{cases}
   \kappa P_{m-t},&0\le t\le m,\\
   0,&t>m.
  \end{cases}
 \tag{20}
\]

The right side at `t=0` permits the pole-removal proof of (10).
At subsequent diagonals the other brackets occur, so that proof does
not force the remaining rational homogeneous coefficients to be
polynomial. Moreover, (16) proves that they cannot all be removed from
this expression.

An exclusion still has to show that finite polynomial `P,Q` with the
rectangles (11) cannot realize the one-branch cancellation (7)--(10).
The calculation above does not do so. The finite set of subtractions
ends because homogeneous degrees decrease, but the resulting element
cannot be used as the next polynomial source coordinate. No bound on
`K`, `d`, or `e`, no new finite reduction to unrestricted inversion, and
none of the four polynomial inverse identities is obtained.

## Primary provenance

- S. S. Abhyankar, *Lectures on Expansion Techniques in Algebraic
  Geometry*, notes by Balwant Singh, TIFR, 1977,
  [institutional PDF](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr57.pdf).
  Theorem (18.13), PDF pages 141--142, and Theorem (19.2), PDF pages
  144--145, were read. Theorem (18.13)'s statement was also visually
  checked; its page displays 131 and the older margin number 138.
  The notation page defines its scalar symbol to mean a nonzero field
  element. Its positive-weight triangular reduction is the quoted
  input for (11). The two-point conclusion recovered in (10) is
  classical. Download SHA256:
  `a05e3055e7236b93dc3caed4b8b2ba1b656793d7134b576db819ab100607ca1c`.

- J. A. Guccione, J. J. Guccione, and C. Valqui, *A System of Polynomial
  Equations Related to the Jacobian Conjecture*,
  [arXiv:1406.0886v3](https://arxiv.org/pdf/1406.0886v3), 7 April 2024.
  Theorem 1.9, pages 4--6, records the corresponding finite fractional
  expansion through the inhomogeneous order. It was read after the
  derivation of (4)--(10), and establishes the historical comparison.
  Theorem 2.3 and Corollary 2.4, pages 10--12, concern fixed-degree
  coefficient systems under their stated coprimality hypothesis; they
  supply no all-degree termination premise here.

- Nguyen Van Chau, *A Simple Proof of Jung's Theorem on Polynomial
  Automorphisms of C2*,
  [arXiv:math/0408077v1](https://arxiv.org/pdf/math/0408077v1), 5 August
  2004, page 1. Its generation theorem was reread. Together with the
  reduced-word argument already in `docs/target-coordinate-minimum.md`,
  it gives the one-linear-factor property of an actual polynomial
  coordinate used after (18).

The calculations were written from the displayed polynomial identities;
no external proof prose, code, or formalization was imported. No
historical novelty is asserted for the cyclic-root obstruction. No
finite-degree classification, numerical experiment, or independent audit
is being used as proof of unrestricted JC2.

