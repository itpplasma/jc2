# Monomial parameter descent and a complete affine-normal producer

30 September 2026. Controller author; independent review pending.
Existing job W16_GLOBAL/algebra/global-obstruction-descent; consumer
W16_SCOPE_ASSEMBLY; universal target U3. No JC2 claim or promotion.

## Claim and scope

Let A,B in C[u,c] satisfy J_(u,c)(A,B)=k*u^(e-1), k!=0, e>=1.
Let R=C[A,B], F0=C(c), and

  n=[F0(u):F0(A,B)].

This is the generic u-parametrization degree, NOT [C(u,c):Frac(R)],
source field degree mu, pole q, residue degree f or chart stabilizer g.
The Jacobian makes R a polynomial ring and at least one component varies
with u, so n is a finite positive integer.

Theorem 1. n divides e. There are COMPLETE polynomials Abar,Bbar in
C[v,c] with A=Abar(u^n,c), B=Bbar(u^n,c), and

  J_(v,c)(Abar,Bbar)=(k/n)*v^(e/n-1).

Their generic v-parametrization is birational. The literal ring R is
unchanged under its displayed embedding in C[u,c]. Moreover

  u integral over R <=> v=u^n integral over R,
  C[u,c] finite over R <=> C[v,c] finite over R.

Theorem 2. If deg_u A<=1 and c -> (A(0,c),B(0,c)) is nonconstant,
then C[u,c] is finite over R. Degrees of coefficients, e, and the other
component are unrestricted. After the descent of Theorem 1, the same
conclusion holds whenever either component has u-degree n or zero.
A polynomial target automorphism may precede this test: it preserves R,
n, nonconstancy, and the power-Jacobian condition up to a constant.

Actual-source consequence: an admitted chart of a hypothetical plane
Keller source cannot have any target polynomial coordinate of u-degree
zero or n. Every target automorphism therefore leaves both component
u-degrees at least 2n. This is a conditional class exclusion, not admission
of that class for every chart. The primitive residual n=1 with both degrees
at least two remains open. No source or missing prime is discarded.

Globality: kind theorem; claim all nonprimitive generic normal parameters
have the displayed monomial descent, and all affine-normal chart pairs
with noncollapsed boundary produce literal-R integrality; quantifiers all
complex polynomial pairs with the exact full power Jacobian, arbitrary
coefficient/output degrees and every admitted source chart; gain a strict
e decrease for n>1 and a complete integrality producer for the named class;
failure loss of polynomial coefficients, collapsed boundary, or missing
source/cover embedding invalidates the corresponding implication.

## 1. Polynomial Luroth and the exact descent

Use the polynomial form of Luroth over F0: an intermediate field generated
by nonconstant polynomials in u is F0(h), h in F0[u], and its polynomial
members form F0[h]. Explanation: ordinary Luroth gives a rational field;
the unique place above infinity of F0[Z], for a component Z nonconstant
in u, has residue F0 (it is the
restriction of u=infinity), so choose a rational coordinate with only a
simple pole there. Its pullback has no finite pole and is a polynomial.
A and B have no other poles on this rational curve, hence belong to F0[h].
Make h monic and h(0)=0; deg_u h=n. Write A=p(c,h), B=q(c,h), allowing
rational c-coefficients only during this field argument. Differentiating
also those coefficients gives the exact chain rule

  J_(u,c)(A,B)=h_u*(p_h*q_c-p_c*q_h).

The h_c terms cancel. Thus h_u divides k*u^(e-1) in F0[u]. In
characteristic zero, monicity and h(0)=0 force h=u^n. Consequently all
u-exponents of A,B are multiples of n; their original polynomial
c-coefficients are unchanged. The chain rule now reads

  n*u^(n-1)*J_(v,c)(Abar,Bbar)(u^n,c)=k*u^(e-1).

It proves n|e and the claimed Jacobian. By the definition of h the
parametrization over F0 is now birational. For integrality, v=u^n and u
is integral over R[v] by Z^n-v; transitivity gives both directions.
For finiteness, C[u,c] is finite over C[v,c]; conversely C[v,c] is an
R-submodule of a finite R-module, and R is Noetherian.

## 2. A component independent of u

If A=a(c), then -a'(c)*B_u=k*u^(e-1). Comparing coefficients forces
a' to be a nonzero constant. Integration gives

  B=-(k/(e*a'))*u^e+b(c).

Thus c belongs to R and u satisfies a monic equation over R. This
case is finite without needing the noncollapsed-boundary hypothesis.

## 3. Reduce the affine-u case without changing R

Write A=alpha(c)*u+b(c), alpha!=0, and m=e-1. Let j=deg_u B.
For each j>m its leading coefficient beta_j obeys

  alpha*beta_j'-j*alpha'*beta_j=0.

Hence beta_j=C*alpha^j, C in C, and replacing B by B-C*A^j
strictly lowers j while preserving R and J. There are finitely many steps.
When m>=1, the resulting B has j=m, and its top coefficient beta satisfies

  alpha*beta'-m*alpha'*beta=k.                 (L)

If alpha has degree a>=1, a leading comparison shows either
m*a=deg(beta), or a+deg(beta)=1. In the former case subtract C*A^m
again to make deg(beta)<m*a; (L) is unchanged. Its nonzero leading
coefficient now has degree a+deg(beta)-1, so a=1 and beta is constant.
Thus alpha is constant or linear. For m=0, reduction leaves B=B(c),
and alpha*B'=k forces alpha constant and B affine; the map is an
automorphism. It remains to prove finiteness for m>=1.

## 4. Constant alpha

Use coordinates (A,c) on the source. Then

  (B_c)|A=k*alpha^(-m-1)*(A-b(c))^m.

If b is nonconstant of degree ell, integration makes B a degree
m*ell+1 polynomial in c with a nonzero CONSTANT leading coefficient.
It gives a monic equation for c over R; then u=(A-b(c))/alpha is
integral too. If b is constant, integration gives
B=(k/alpha)*u^m*c+d(A), so u=0 maps to a point. The noncollapsed
hypothesis removes exactly this alternative.

## 5. Linear alpha: full polynomial finiteness certificates

An affine change of c, with k rescaled accordingly, makes alpha=c.
Subtract b(0) from A. Write b(c)=c*h(c) and put z=u+h(c).
This is a polynomial SOURCE coordinate change; A=c*z. The exact
Jacobian equation becomes

  (c*partial_c-z*partial_v)B=k*(z-h(c))^m.     (E)

The coefficient of z^0*c^0 on the left is zero; therefore h(0)=0.
The kernel of the displayed derivation is C[c*z]=C[A]. Subtract
that polynomial part from B; this preserves R. For the remaining B,
a monomial z^i*c^j has coefficient given by division of the corresponding
right-hand coefficient by j-i. Resonant terms with j=i must vanish
since B actually solves (E); none is silently inverted.

If h=0, this gives B=-(k/m)*z^m, up to the removed target polynomial,
and u=0 maps to a point. Otherwise let ell=deg h>=1. Then B has
- a pure z^m term with coefficient -k/m;
- a pure c^(m*ell) term with coefficient k*(-h_ell)^m/(m*ell);
- every other term z^i*c^j satisfying 0<=i<=m and
  0<=j<=(m-i)*ell.

Substitute z=A/c into B and multiply B(A/c,c)-B_target by c^m.
This is a polynomial with highest c-degree m*(ell+1) and nonzero
CONSTANT leading coefficient from the indicated pure c term; all i>0
terms have strictly smaller degree. Thus c is integral over R.
Independently substitute c=A/z and multiply by z^(m*ell). The pure
z^m term gives highest degree m*(ell+1), again with nonzero constant
leading coefficient; all other terms have smaller degree. Thus z is
integral over R. So u=z-h(c) is integral, and the complete source
C[u,c] is finite over R. No localization is used in the conclusions.

## 6. Return to the actual plane

For an admitted chart retain the embedding of the unchanged S=C[x,y],
R=C[P,Q], into E=C(u,c), with u^q=1/x and
J_(u,c)(P(lambda),Q(lambda))=k*u^(e-1). The critical-line image is
nonconstant because it is the actual finite normalizer's missing prime
mapping to a target curve. Apply the two theorems to these complete
chart polynomials. A finite chart gives a monic equation for u over the
literal R, hence for 1/x=u^q. It is also an equation over S. Normality
of S in L=C(x,y) would force 1/x into S, a contradiction.

The descent ring C[v,c] lies in E; it is NOT identified with the original
source S or L. All other missing primes remain untouched. Only the one
produced reciprocal is used. The explicit residual is n=1 with both
component normal degrees >=2 after any target automorphism. Neither
coverage of the excluded class nor that residual has been proved.
