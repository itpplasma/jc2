# Pure-beta frontier: affine generator coefficients and polynomial eigenfunctions

26 September 2026. AUTHOR PROOFS; fresh independent mathematical review required.
Initial read base: 0b62bdd06bbef09d59d1842c19a86410c2ec3a44. Before publication,
main advanced to 8377b8d098e3caa6385d73af59ab4787dab9aefb; concurrent work is
preserved. Consumer: W16_SCOPE_ASSEMBLY, with exact coefficient consequences
for W16_INTEGRALITY. No authoritative graph promotion or JC2 conclusion.

This continues pure-beta-euler-frontier.md. It does NOT try to prove that
every surviving Euler field has trivial rational constants: the previous
next-strip control has a rational first integral. The new obstruction uses
POLYNOMIAL eigenfunctions and all equilibria of the complete field.

## 1. Field theorem: no degree bound on the other two coefficient functions

Fix an integer n>=2, epsilon=(-1)^n, coprime integers h,k>=2, and

    tau=h+k,  t=tau/(n-1)>0,  sigma=hk>0,
    Z=x*y^n,  G=x^2*y^n-epsilon*x.

Let a,b,f be complex polynomials in y and put

    H=f(y)+a(y)*G+b(y)*Z,
    V=U partial_x+W partial_y,
    U=n*t*x+H_y,            W=-t*y-H_x.                 (1)

Then div(V)=tau. The theorem excludes polynomial P,Q in C[x,y] satisfying

    V(P)=hP,  V(Q)=kQ,  J(P,Q)=kappa in C*.             (2)

under ANY of these sufficient conditions:

* a(0)=0, with arbitrary degree of a,b,f;
* deg a<=1, with arbitrary degree of b,f;
* a(0)!=0, a squarefree of degree m>=2, and 3m<=n,
  again with arbitrary degree of b,f.

The first two are proved in Sections 3-5. The third follows in Section 7
from the same exact elimination. No reality of the coefficients of a,b,f
is assumed. Positivity and integrality apply to the eigenweights only.

This is a field/eigenpair theorem: chart membership is not an extra premise
of its proof. The source-chart corollary in Section 6 supplies the actual
field (1) from one unchanged admitted source. A freely chosen field satisfying
some necessary conditions is not a Keller pair.

## 2. Universal elimination identity and its complete low coefficients

Write

    A(y)=a(y)*y^n,
    B(y)=b(y)*y^n-epsilon*a(y),
    q(y)=B(y)+t*y,
    U=A'*x^2+(q'+tau)*x+f',   W=-2*A*x-q.               (3)

Whenever A(y)!=0, the equation W=0 gives x_*=-q/(2A). Define

    F=(n*a+y*a')*q^2-2*a*y*q*(q'+tau)
                         +4*a^2*y^(n+1)*f'.            (4)

Direct polynomial differentiation gives

    U(x_*,y)=F/(4*a^2*y^(n+1)),
    det(DV)(x_*,y)=F'/(2*a*y)
                  -((n+1)/(2*a*y^2)+a'/(a^2*y))*F.    (5)

For example, first set E=A'*q^2-2*A*q*(q'+tau)+4*A^2*f'. Then
U(x_*,y)=E/(4A^2), det(DV)(x_*,y)=E'/(2A)-A'E/A^2, and E=y^(n-1)F.
These identities include every polynomial coefficient; no fixed prefix is
substituted for the full eigenfunction or Jacobian equations.

At each equilibrium, differentiating (2) and using the invertible source
Jacobian makes DV similar to diag(h,k). Hence every equilibrium has
DETERMINANT sigma. A zero r of F with r*a(r)!=0 therefore obeys

    F'(r)=2*sigma*a(r)*r != 0.                           (6)

Put T=n*a-y*a'. The exact full expansion of (4) is

    F=T*(a^2-t^2*y^2)
      +y^(n+1)*(4*a^2*f'+2*epsilon*a^2*b'
                              -2*t*(T*b+a*y*b'))
      -y^(2n)*(T*b^2+2*a*y*b*b').                        (7)

In particular

    F == (n*a-y*a')*(a^2-t^2*y^2) mod y^(n+1).          (8)

This is valid for all polynomial b and f. It would fail with arbitrary
negative powers in those functions. We use the low coefficients only AFTER
proving a global bound on the degree of this exact equilibrium polynomial.
It is not a finite-jet exclusion of P,Q.

For a=a0+a1*y the four coefficients of the polynomial on the right of (8) are

    f0=n*a0^3,
    f1=(3n-1)*a0^2*a1,
    f2=a0*((3n-2)*a1^2-n*t^2),
    f3=(n-1)*a1*(a1^2-t^2).                             (9)

Here f0,f1,f2 are actual coefficients of F for every n>=2. The f3 formula
is an actual coefficient of F only for n>=3; n=2 is treated separately.

## 3. All a with a(0)=0: a polynomial-eigenfunction obstruction

Set a1=a'(0). On the original affine line y=0 the complete field restricts to

    V|_(y=0)=(beta*x+f'(0))*partial_x,
    beta=n*t-epsilon*a1,   gamma=epsilon*a1-t,
    beta+gamma=tau.                                     (10)

If beta=0, a polynomial eigenfunction of nonzero weight restricts to zero
on this line: a constant derivation has no nonzero polynomial eigenfunction
with nonzero eigenvalue, including the zero derivation. Both restrictions
would vanish, contradicting J(P,Q)!=0 along the line.

If beta!=0, p=(-f'(0)/beta,0) is an equilibrium. At p the lower-left entry
of DV is zero and the diagonal entries are beta,gamma. Thus (2) forces

    {beta,gamma}={h,k}.                                 (11)

They are distinct positive coprime integers >=2. In particular a1!=0;
a1=0 would give the negative eigenvalue -t.

Use the integer monomial weight wt(x)=-n, wt(y)=1. Finite polynomials still
have a least weight; no positive-grading assumption is needed. The weight-zero
part of the derivation is

    V0=x*(beta+(n+1)*a1*z)*partial_x
       +y*(gamma-2*a1*z)*partial_y,  z=x*y^n.            (12)

Every other part STRICTLY RAISES this weight. Indeed a term a_j*y^j*G
with j>=2 shifts the derivation weight by j-1; a term b_j*y^j*Z shifts it by
j+n-1; and a nonconstant f_j*y^j shifts it by j+n-1. The constant f term
has zero Hamiltonian derivation. All shifts are positive.

Let R be the nonzero polynomial among P,Q with eigenvalue gamma. Its least
weight part R_delta must satisfy V0(R_delta)=gamma*R_delta. Write it in the
Laurent ring as

    R_delta=y^delta*r(z),   r in C[z],

where every monomial z^i corresponds to the actual polynomial monomial
x^i*y^(n*i+delta), so i>=0 and n*i+delta>=0. If i0 is its first nonzero
index, the coefficient at that index in the eigen-equation gives

    beta*i0+gamma*(n*i0+delta)=gamma.

Positivity and the nonintegrality of gamma/beta (coprime weights >=2) force
i0=0 and delta=1. Thus R_delta=y*r(z), r(0)!=0. But

    V0(z)=(n-1)*a1*z*(epsilon-z),

so the full weight-zero eigen-equation reduces to

    (n-1)*(epsilon-z)*r'(z)-2*r(z)=0.                   (13)

For a nonzero polynomial of degree N>=0, its highest coefficient in (13) is
multiplied by -((n-1)N+2), which is nonzero. Contradiction.

This proof covers arbitrary higher coefficients of a,b,f. It neither
assumes absence of rational first integrals nor invokes an affine-line
injectivity theorem. It proves directly that the required polynomial
gamma-eigenfunction cannot exist.

## 4. Nonzero constant a, now with arbitrary polynomial b and f

Let a=a0!=0. Then F(0)=n*a0^3!=0 and [y^2]F=-n*a0*t^2!=0 by (8).
Thus deg F>=2, and every zero of F is away from A=0. By (6) all roots
are simple, and over C

    F divides F'-2*sigma*a0*y.                          (14)

The right side has smaller degree than F and must vanish identically.
Comparing the y coefficient gives sigma=-n*t^2, contrary to sigma>0.
The case a=0 was already included in Section 3. This extends the earlier
constant-generator theorem to arbitrary polynomial b, not only constant b.

## 5. Nonconstant affine a: every exceptional locus is retained

Let a=a0+a1*y with a0*a1!=0, and r=-a0/a1. If q(r)=0, the line y=r is
invariant. Its tangential coefficient U(x,r) is quadratic in x, with
leading coefficient A'(r)=a1*r^n!=0. A quadratic derivation on C[x] has
no nonzero polynomial eigenfunction of nonzero eigenvalue: compare the
highest degree of U(x,r)*p'(x) with that of lambda*p(x). Constants also
vanish. Both P,Q would therefore vanish identically on y=r, contradicting
their nonzero Jacobian. Consequently q(r)!=0.

Now F(0)=n*a0^3!=0 and, directly from (4),

    F(r)=r*a1*q(r)^2!=0.

Every root of F gives a genuine equilibrium with A!=0. By (6), F is
squarefree and

    F divides F'-2*sigma*a*y.                           (15)

If deg F>=4, divisibility forces F'=2*sigma*a*y, which itself would make
F cubic. Thus deg F<=3. The cubic case also forces this derivative identity
and hence F'(0)=0, contradicting the NONZERO f1 in (9). Therefore deg F<=2.
This bound concerns the exact complete field, not the degree of P or Q.

### n>=3

Equation (9) now forces f3=0, hence a1^2=t^2. It follows that
f2=2*(n-1)*a0*t^2!=0, so F is quadratic. In (15) the quotient is a constant.
Comparing its constant and leading coefficients yields

    f1*f2+2*sigma*a1*f0=0,
    sigma=-(n-1)*(3n-1)*t^2/n < 0.

This contradicts sigma=hk>0. Only t and the spectral weights have been
ordered; arbitrary complex a0,a1 have been canceled through nonzero factors.

### n=2, quadratic F

One must NOT use the f3 formula here. Instead the three actual low
coefficients are f0=2a0^3, f1=5a0^2a1, f2=a0*(4a1^2-2t^2).
If f2!=0, comparing all coefficients of (15) with its constant quotient gives

    20*a1^2-10*t^2+4*sigma=0,
     9*a1^2+ 8*t^2+4*sigma=0.

Hence a1^2=18t^2/11 and sigma=-125t^2/22<0, impossible.

### n=2, linear or constant F

If f2=0, then a1^2=t^2/2. Since f1!=0, F is linear, with zero
r0=-2a0/(5a1). Equation (6) gives

    125*a1^2+12*sigma=0,
    sigma=-125*t^2/24<0.

The constant case is impossible because f1!=0. This completes every stratum
and the affine-a part of the field theorem.

## 6. Actual pure-beta source consequence: ell >= q_chart+2

For the same original source suppose the actually admitted chart is

    x=u^(-n),   y=u^(n+1)*c-u,   n=q_chart>=2,  e=1,
    P,Q in I_n=C[x,y] intersect C[u,c] inside C(u,c).

The displayed embedding has constant coordinate Jacobian -n and faithfully
embeds C(x,y) in its degree-n Kummer extension. The source Euler field
V(P)=hP,V(Q)=kQ lifts polynomially, because the pulled-back output Jacobian
is the nonzero constant -n*kappa. The reference divergence-one field

    D0=(n*x partial_x-y partial_y)/(n-1)

lifts to (-u partial_u+n*c partial_c)/(n-1). Thus V-tau*D0 has a polynomial
Hamiltonian H on the source. Its pulled-back differential is polynomial
on the chart; a negative u-power in its finite Laurent expression would
survive differentiation in characteristic zero. Consequently H belongs to I_n.
These are the exact source-potential arguments of pure-beta-euler-frontier.md
Sections 2-3, reusing neither a cover inverse nor an abstract ring isomorphism.

The complete strip lemma there says that for deg_y H<2n,

    H=f(y)+a(y)*G+b(y)*Z,
    deg a,deg b<=deg_y H-n.

For the only strip needed here, deg_y H<=n+1<2n, a,b are affine. To see
completeness directly, in H=sum h_j(x)y^j only the residue pairs j=r,n+r
(r=0,1) can cancel negative u-powers in the c^0 chart coefficient.
For x^m y^(n+r), the necessary companion is
-epsilon*x^(m-1)y^r. Their c^1 coefficient is
n*(-1)^(n+r-1)*u^(2n+r-n*m), which is a forbidden uncancelable pole for
m>=3. The surviving pairs generate y^r G,y^r Z and powers of y. Residues
with no upper partner have constant h_j. Conversely these generators are
polynomial in both charts. No source monomials have been dropped.

If deg_y U<=n, then H_y=U-n*t*x has y-degree <=n and hence deg_y H<=n+1.
The field theorem contradicts the required polynomial eigenpair. Therefore

    deg_y U >= n+1.                                      (16)

Under the separately stated SAME-source common-leading-form contract

    deg_y P=dh, deg_y Q=dk,
    lc_y P=alpha*r^h, lc_y Q=beta*r^k,
    w=deg_y(Q^h-(beta^h/alpha^k)*P^k),
    ell=w-d*(hk-h-k),  deg_y U=ell-1,

we obtain

    ell >= q_chart+2.                                    (17)

Thus the pure q=2,e=1 source must have ell>=4; pure q=3,e=1 must have
ell>=5. This strengthens the preceding bound by one complete degree strip,
with no P,Q-degree cutoff. It does NOT apply to q=3 mixed beta by analogy.
It applies to an actual chart of a singleton or multiprime source alike;
it does not prove that every source has the pure-beta e=1 chart.

## 7. A further squarefree-a obstruction and the next exact residual

Let a(0)!=0 and a be squarefree of degree m>=2. At each root r of a,
q(r)=0 would again give an invariant line with a quadratic tangent field,
so it is impossible under (2). Therefore every F root avoids 0 and the
roots of a; (6) gives (15), now with deg a=m. Degree comparison implies

    deg F <= m+2.                                       (18)

If 3m<=n, the coefficient of y^(3m) in F is still fixed by (8), and equals
(n-m)*lc(a)^3!=0. But 3m>m+2 for m>=2. This contradicts (18), proving the
third sufficient condition in Section 1.

For other squarefree a, (4), (7), (15), and (18) give a precise next
polynomial parameter system. Every coefficient of F above m+2 must vanish,
and the actual low coefficients in (8) must match. Keep the actual b,f
and any degree restrictions supplied by source membership. Do not infer
universal incompatibility from the existence of this finite field relation.
Repeated roots of a require their own treatment: at such a root a'=0 can
produce an automatic eliminant factor even when there is NO equilibrium.
One must remove or account for those factors before using (15).

For the complete strip deg_y H<2n, every remaining quadratic-x possibility
therefore has a(0)!=0 and deg a>=2; some of these are further excluded by
Section 7. For q=2, this entire strip is excluded, and deg_y H>=4 remains.
At and above 2n, additional intersection monomials beyond the quadratic-x
presentation can occur and must NOT be discarded.

## 8. Rational-integrable control, checks, and review boundaries

The preceding next-strip control has a=a1*y, b=f=0, a1=epsilon*(k+t), and

    V=x*(h+(n+1)*a1*z) partial_x+y*(k-2*a1*z) partial_y,
    z=x*y^n.

Its recorded rational first integral survives unchanged. Section 3 nevertheless
excludes the necessary polynomial eigenfunction of weight k. For n=2,3,
y/(epsilon-z)^(2/(n-1)) is a rational k-eigenfunction, not a polynomial.
For every n>=2 its formal expansion requires an infinite nonzero tail.
Thus nontrivial rational constants are not a reason to admit a polynomial
Keller eigenpair or to abandon the polynomial-spectrum obstruction.

check_pure_beta_affine.py verifies the generic eliminant and determinant
identities, the complete arbitrary-a,b,f expansion, all affine low
coefficients, the exceptional q=2 equations, the weight-zero operator,
strict weight increase of nonlinear perturbations, and hostile rational
first-integral/eigenfunction controls. Its finite examples do not prove
universal source coverage, independently review this proof, or construct a
hypothetical Keller pair. No external theorem is a premise of this proof.

Review obligations: (i) complete field/source bridge and strip membership;
(ii) weighted minimum argument with negative x-weight and coprime positive
eigenvalues; (iii) every root excluded from the rational equilibrium chart;
(iv) squarefreeness and divisibility before the degree bound; (v) n=2 as a
separate branch; (vi) squarefree versus repeated a in Section 7. Reopen only
the failed implication or stratum. Preserve the older lower-strip theorem.

The existing q2-pure-beta-field-transfer owner should review and consume this
candidate before further low-strip work. Higher potentials, mixed beta,
e>1, and source-quantified coverage remain open. There is no parent W16,
literal reciprocal integrality, or unrestricted JC2 conclusion here.
