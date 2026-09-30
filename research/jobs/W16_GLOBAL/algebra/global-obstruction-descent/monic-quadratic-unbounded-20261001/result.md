# Monic quadratic output, unrestricted second normal degree

## Candidate and scope

Let T=C[u,c], A=u^2+a(c)u+b(c), B in T, and
J_(u,c)(A,B)=k u^m, k in C*, m>=1. Suppose the polynomial
map c -> (b(c),B(0,c)) is nonconstant. Then T is finite over
literal R=C[A,B]. There is no bound on deg_u B or coefficient degrees.
A constant nonzero leading coefficient of A is equivalent after rescaling.
No nonconstant coefficient is inverted. This is a proper U3 producer sector;
there is no actual-source selector into this sector and no proof of JC2.

## 1. Constant b

If b is constant and a is nonzero, evaluation of J at u=0 gives
 a(c) (B(0,c))'=0, so the critical line collapses, contrary to hypothesis.
If a=0 and b is constant, J=2u B_c=k u^m implies
 B=(k/2)u^(m-1)c+f(u).
Noncollapse forces m=1. Then u is integral from u^2=A-b, and
c=(2/k)(B-f(u)); hence T/R is finite. Below b is nonconstant.

## 2. All escaping branches

Write h=deg a, l=deg b>=1. If a=0, read h=-infinity.
For bounded target A=t and |c| large, u is a root of
 u^2+a(c)u+b(c)-t=0. No escape is possible with bounded c,
since this equation is monic in u. Put D=a^2-4b.
Along either root, away from the discriminant,
 dB/dc |_A=t = k u^m/(2u+a).                         (1)

If D is constant and a is nonconstant, A=(u+a/2)^2-D/4.
Both partial derivatives of A are divisible by u+a/2, so J is too.
The identity J=k u^m then forces a=0, a contradiction. Thus that
coalescent constant-discriminant case cannot occur.

If l>=2h, both roots have positive order at infinity, with leading
coefficient independent of t. Their orders are l/2 (if l>2h), or h
(if l=2h). Their denominator 2u+a has order at most that order.
Thus the right side of (1) has order >=0 because m>=1, and nonzero
leading coefficient independent of t. Integrating the Laurent-Puiseux
expansion of B gives a pole with a nonzero leading coefficient
independent of t. This excludes escape uniformly for t in compact sets.
The only case where the denominator's leading coefficient could depend
on t is constant D, already excluded when a is nonconstant; when a is
constant and b nonconstant D is nonconstant as well.

If l<2h, then h>=1. There is one large root u~-a(c);
(1) has order (m-1)h>=0 and nonzero constant leading coefficient,
so B has a pole on this branch, uniformly for bounded t.
There is one small root with a convergent expansion
 u_s(t,c)=(-a+a sqrt(1-4(b-t)/a^2))/2.
Its coefficients lie in C[t], its leading term is
 lambda c^tau, lambda=-b_l/a_h !=0, tau=l-h<h,
and the expansion is uniform on compact t sets for large |c|.
Consequently B(u_s(t,c),c) is in C[t]((c^-1)). Equation (1)
has leading order d=m(l-h)-h with nonzero constant coefficient.
If d>=0, B has a pole with constant leading coefficient.
If d=-1, the derivative would have a nonzero c^-1 term, impossible
for the derivative of a Laurent series. If d<=-2, B has no positive
powers of c and has a limit f(t) in C[t]. These conclusions follow
coefficientwise from (1): a positive B term differentiates to order>=0,
and its highest coefficient cannot be canceled. In the last case
therefore the nonproper-value set is exactly the graph B=f(A): every
point is attained as a limit on the small root, and all escapes have
been exhausted. Set C=B-f(A). Then J(A,C)=k u^m, literal R is preserved,
and C(u_s(t,c),c) has strictly negative c-order, uniformly on compact t.

## 3. Horizontal precursor forces C(0,c)=0

Assume the nonproper graph case. Fix t0 in C, and write v(c)=u_s(t0,c).
All expansions below are convergent Laurent-Puiseux series at c=infinity;
order means largest exponent of c. Expand the polynomial C at v:
 C(v+z,c)=sum_(i=0)^N d_i(c)z^i.
Here ord d_0<0. For z=xi c^(-h), A(v+z,c)=t0+(2v+a)z+z^2
has order<=0, and its limit is t0+a_h xi. The uniform conclusion in
Section 2 implies C(v+xi c^(-h),c) has strictly negative order, as a
series whose coefficients are polynomials in xi. Hence
 ord d_i - i h < 0 for every nonzero d_i, i>=1.
There is at least one such d_i, since otherwise C would be independent
of u and the Jacobian identity would be impossible here.
Let rho=min_(i>=1,d_i!=0) (-ord d_i/i). Then rho>-h.
Let psi(c,xi) be the finite truncation of v above exponent rho, followed
by the free term xi c^rho. If v has a term v_rho c^rho, let xi0=v_rho;
otherwise xi0=0. Then v=psi(c,xi0+terms of negative c-order).
By construction,
 A(psi,c)=p(xi)c^alpha+lower terms, alpha>0,
 C(psi,c)=q(xi)+lower terms, deg q>0.
Indeed alpha=h+rho if rho<h, alpha=2h if rho=h, and alpha=2rho
if rho>h, using v's order tau<h. The leading polynomials have
 p(xi0)=q(xi0)=0: along v, A=t0 and C has negative order.

Differentiate in (c,xi). Since psi_xi=c^rho,
 J_(u,c)(A,C)(psi,c)
   =c^(-rho)(A_xi C_c-A_c C_xi)
   =-alpha p(xi)q'(xi)c^(alpha-1-rho)+lower terms.       (2)
The first product is lower order because C_c has order< -1.
Thus the leading coefficient j(xi) of k psi(c,xi)^m is a nonzero
multiple of p(xi)q'(xi), and j(xi0)=0.
If psi had a nonzero term above rho, this leading coefficient would
be a nonzero constant, impossible. Therefore psi=xi c^rho and
j(xi)=k xi^m. Hence xi0=0. In particular C(0,c), obtained by xi=0,
has leading constant q(0)=0 and only negative-order terms. Since it
is a polynomial in c, C(0,c)=0 identically.

This reconstructs the horizontal-precursor determinant argument rather
than assuming applicability of Chau's Theorem 1.2 in these coordinates.

## 4. Cyclic covering leaves no affine-plane boundary

G=(A,C) is quasi-finite: a contracted curve must lie in J=0, which is
u=0, but G on that line is (b(c),0), with b nonconstant.
Over W=Spec C[A,C,C^-1], the absence of nonproper values makes G
proper, and its Jacobian is nonzero because u=0 maps into C=0.
Thus G^-1(W)->W is a connected finite etale cover of degree n.
(The open source is irreducible.) The topological fundamental group of
W(C)=C x C* is Z. Every connected degree-n cover is isomorphic over W
to (A,w)->(A,w^n), w!=0. Riemann existence makes this an algebraic
isomorphism, so the source function field extension is
 C(A,C) subset C(A,w), w^n=C.
The normalization Y of the whole target in this field is Spec C[A,w]:
this ring is integral over C[A,C] and integrally closed.
Since T is normal, its fraction field is this same extension, and every
normalization element integral over R belongs to T. The induced X=Spec T
->Y is birational and quasi-finite (its fibers lie in G's fibers).
Zariski's main theorem makes it an open immersion, since Y is normal.

An open immersion of the affine plane X into the affine plane Y must
be surjective. If its complement contained a divisor, an irreducible
polynomial cutting out that divisor on Y would restrict to a unit on X.
All units of T are constants; density contradicts that polynomial
being nonconstant. The complement therefore has codimension>=2.
Normality of Y then gives O(X)=O(Y) (regular functions extend across
codimension two). Since X and Y are affine, the open immersion is an
isomorphism. Hence G is finite, contradicting its asserted nonempty
nonproper graph. That case cannot occur. All cases give finiteness.

## Source and next frontier

The cover degree n here is [C(u,c):C(A,B)], not an actual-source degree
or e_M. No chart/source identification occurs. For an admitted chart,
finite T/R makes its reciprocal u integral over R and supplies the
existing forbidden-reciprocal contradiction. The remaining selector
is open: nothing forces a chart output to have constant leading
coefficient and degree two. Next distinct test: remove the monicity
hypothesis without localizing away its zeros; retain arbitrary second
degree and all coefficient degrees.

Primary external premise: J.S. Milne, Lectures on Etale Cohomology,
Theorem 21.3, printed p.130, https://www.jmilne.org/math/CourseNotes/LEC.pdf,
PDF SHA256 ac4f122f371d38a44c58c296b7dbf88081d89d2de2334070bff3606771c01077.
The algebraic Riemann existence theorem is used only on the smooth
variety W. Zariski's main theorem and extension across codimension two
are used on the explicitly normal affine plane Y.
