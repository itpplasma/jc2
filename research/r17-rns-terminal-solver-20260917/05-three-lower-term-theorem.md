# Three lower monomials: arbitrary-exponent exclusion with a repeated exception

Status: AUTHOR-PROOF, independent review pending. Terminal verdict OPEN.
This is the symbolic generalization attempted after the six Q[c] module
certificates. The proof does not infer an unbounded statement from those runs.

Prediction before the new checker: the eliminant below always produces an
actual affine critical point, except for the displayed repeated-factor case.
That case is deliberately a noncritical polynomial and must be excluded by
the literal U2 source-line lemma instead. All zero coefficient strata remain.

## 1. Mixed-term theorem and its precise exception

Let a,b>=2, `1<=d<=b`, `1<=i<=a`, `1<=j<=b`, `(i,j)!=(a,b)`, and c in C.
The polynomial

    P=x+y^d+x^a*y^b+c*x^i*y^j                       (1)

has no polynomial Keller mate of any degree. Apart from

    d=b, a even, i=a/2, j=b, c=+/-2,                (2)

the proof produces an affine critical point. In (2),

    P=x+y^b*(x^(a/2)+/-1)^2,                        (3)

and there is instead a constant vertical fibre.

If c=0, use the elementary critical-point calculation in section 5 below.
Assume c!=0 for the remaining derivation.

## 2. Exact elimination on the original torus

Put `D=a*j-b*i`. First assume D!=0, and use t=y^d/x only to parametrize
nonzero original points. This is not a source-coordinate replacement.
For a critical point, the two gradient equations are equivalent to

    x^(a-1)*y^b = (i*d*t-j)/D,
    x^(i-1)*y^j = (b-a*d*t)/(c*D).                   (4)

Indeed P_x=1+a*X+c*i*Y and (y/x)*P_y=d*t+b*X+c*j*Y.
Set

    N=d*(a-1)+b, M=d*(i-1)+j,
    g=gcd(N,M), n=N/g, m=M/g,
    h=((a-1)*j-b*(i-1))/g.

The rectangle bounds give `1<=M<N`; thus `1<=m<n`, and h is an integer
because `g*h=(a-1)*M-(i-1)*N`. On setting x=y^d/t, (4) becomes

    y^N=t^(a-1)*(i*d*t-j)/D=:A(t),
    y^M=t^(i-1)*(b-a*d*t)/(c*D)=:B(t).               (5)

The exact compatibility condition is A(t)^m=B(t)^n, using the REDUCED
exponents n,m. Using unreduced N,M alone would introduce extra root-of-unity
components and would not suffice. Write `C=c^n*D^(n-m)!=0`. The resulting
Laurent polynomial is

    C*t^h*(i*d*t-j)^m-(b-a*d*t)^n=0.                (6)

An admissible root must avoid `0`, `t1=j/(i*d)`, and `t2=b/(a*d)`. The latter
are distinct because D!=0. At either t1 or t2, the other summand in (6) is
nonzero. We now prove an admissible root exists except exactly (2).

### h<0

Multiply (6) by t^(-h). Its nonzero constant is C*(-j)^m. Its degree is n-h,
strictly greater than m. It is nonconstant and none of its roots is forbidden.

### h=0

The degree is n>m. If t=0 is a root, substitution of C*(-j)^m=b^n into its
derivative, and the identity `b*m=j*n`, give

    F'(0)=n*d*b^(n-1)*(a-i) != 0.                    (7)

Here i=a would force j=b, contrary to the removed top corner. Therefore zero
can account for at most one root. Since n>=2, at least one admissible root
remains, even in this special parameter stratum.

### h>0

The value at zero is -b^n, a unit. Unequal degrees h+m and n already make (6)
nonconstant. If the degrees agree, h>=2 makes its derivative at zero nonzero;
m>=2 makes its derivative at t1 nonzero. Thus a constant is possible only if

    h=m=1, n=2.

From N=2M and `(a-1)M-(i-1)N=M` one obtains i=a/2 and j=(b+d)/2. Vanishing
of both the quadratic and linear coefficients of (6) then forces j=b, hence
d=b, and `C=2*a*b`. Since D=ab/2, this is exactly c^2=4. This is (2), with
F=-b^2 rather than a spurious critical point. In all other cases (6) is
nonconstant, and every root avoids the forbidden set.

### Lifting the admitted root is exact

For an admitted t, A(t) and B(t) in (5) are nonzero and satisfy A^m=B^n.
Choose integers e,f with e*n+f*m=1. Then Z=A^e*B^f satisfies Z^n=A and Z^m=B.
Choose any g-th root y of Z and set x=y^d/t. These are nonzero complex
numbers satisfying BOTH equations (5), hence the actual native gradient
equations (4). The constructed point is finite, so it contradicts any
constant nonzero polynomial Jacobian.

## 3. D=0 is retained, not divided out

When a*j=b*i, the two logarithmic gradient equations give
`b*x-a*d*y^d=0`. Set x=(a*d/b)*y^d. Then P_x is

    1+a*(a*d/b)^(a-1)*y^N+c*i*(a*d/b)^(i-1)*y^M.    (8)

Because N>M>=1, this polynomial has nonzero constant and nonzero leading
coefficient. It has a nonzero root. The displayed logarithmic identity then
makes P_y vanish too. This exhausts the zero-D stratum for every c.

## 4. The repeated exception uses U2 at its literal scope

For (3), choose a root alpha of x^(a/2)+/-1. The original polynomial has
`P(alpha,y)=alpha` for every y, while its y-degree is b>0. Thus all its
positive-y coefficient polynomials have a common root alpha.

This is precisely the source-line lemma in integrated U2 continuation
`02-arbitrary-mixed-subring-classification.md`, section 2: a polynomial
component of positive y-degree admitting a polynomial Keller mate cannot
have such a common root. Its proof is an exact least-weight argument and
does not require the broader surface-extension theorem. No assertion about
arbitrary rectangular coverage is imported. The lemma has its recorded
AUTHOR-PROOF status; this composition awaits independent review as well.

The exceptional P is actually noncritical: P_y can vanish only at y=0 or
at a root of the repeated factor, and P_x=1 on both loci. This is a hostile
control against replacing the mate obstruction by universal criticality.

## 5. Axis perturbations and zero coefficients

For any nonconstant polynomial G, `P=x+G(y)+x^a*y^b`, a,b>=2, has a torus
critical point. The equations are solved by

    x=(a/b)*y*G'(y),
    y^(a+b-1)*G'(y)^(a-1)+b^(a-1)/a^a=0.            (9)

The second polynomial is nonconstant with nonzero constant. Its roots have
y!=0 and G'(y)!=0, so x is defined and nonzero. Direct substitution verifies
both derivatives. If G is constant, use the fixed-P theorem of note 02.
This handles c=0 and every extra pure-y monomial, including cancellation of
the designated y^d term.

For an extra pure-x term c*x^i with c!=0,i>=2 and d>=2, use y=0 and a root
of `1+c*i*x^(i-1)`. If d=1, exchange x and y and use (9). A perturbation
that cancels the x coefficient leaves either a zero gradient at the origin
(d>=2) or the exchanged fixed-P no-mate family (d=1). Constants are legal
target translations. Thus no zero/axis stratum is omitted.

## 6. Nonunit linear coefficients and the complete sparse consequence

For `P=x^a*y^b+alpha*x+beta*y^d+c*x^i*y^j`, alpha,beta!=0, normalization to
(1) is explicit. Set N=d(a-1)+b, choose nonzero rho with
`rho^N=alpha^a/beta^(a-1)`, and put

    tau=beta*rho^d, sigma=tau/alpha,
    P_new(x,y)=P(sigma*x,rho*y)/tau.

These are invertible scalar source/target maps preserving the rectangles.
The top, x and y^d coefficients become one; c is merely replaced by another
complex scalar. Zero alpha or beta is treated by choosing an actual nonzero
linear coefficient and by the source-line cases, not by this normalization.

Consequently a polynomial with northeast monomial x^a*y^b, a,b>=2, and at
most THREE nonconstant lower monomials has no polynomial Keller mate:

* Without a linear term it is critical at the origin.
* Choose a nonzero linear term, exchange axes if necessary, and call it
  alpha*x. If there is no pure-y lower term, P(0,y) is constant and the
  actual U2 source-line lemma applies.
* Otherwise select a pure-y term beta*y^d. There is at most one additional
  lower monomial. Sections 1-6 exhaust its mixed, axis and zero strata.

Apply this argument separately to both components of RNS (rescaling its
nonzero top coefficient if necessary). Any survivor must have at least FOUR
nonconstant lower monomials in each component after constant translations.
This is an unbounded support obstruction with unrestricted mate degree. It
does not reduce arbitrary larger supports to three monomials.

## First remaining gap

With two or more independent extra mixed monomials, (4) contains additional
unknown monomial values. The single-variable binomial compatibility (6) no
longer describes the whole critical system. Its admissible-root count and
unique repeated exception cannot be assumed. Nor does an arbitrary RNS
component acquire a constant source-line fibre. A proof of one of these
missing structural implications, preserving every rank/repeated-root stratum,
would be a next step toward the universal target. None is supplied here.
