# Fixed original P: whole-operator residues and a completed homogeneous sector

2026-09-16. AUTHOR-PROOF; independent review pending.
Neither theorem below covers the entire mixed-weight H6 family. No novelty
priority is claimed for these elementary scoped classifications.

## 1. A native boundary obstruction, including every positive-weight deformation

**Theorem P1-RES.** Let F(X,Z) be any complex polynomial and put

    P(x,y)=F(x,xy), f(Z)=F(0,Z).

If f is nonconstant, there is NO Q in C(x,y) with J(P,Q)=kappa in C*.
In particular the entire polynomial-Q operator, of any finite support, has
a source obstruction. All coefficients of F, not just its lowest face, are
retained. Multiple roots of f at special values are allowed.

Proof. Put p=P and K=C(p). The original generic P-fibre in the birational
chart X=x, Z=xy has equation F(X,Z)=p; the original area form is

    dx wedge dy = dX wedge dZ / X.

Over an algebraic closure of K, take any root zeta of f(Z)-p. It is nonzero
and simple: p is transcendental over C, so it is neither f(0) nor a critical
value of f. At (X,Z)=(0,zeta), the implicit formal expansion Z=Z(X),
Z(0)=zeta, is uniquely determined by F(X,Z(X))=p; F_Z is a unit there.
This is a place of the ORIGINAL generic fibre. It is missing from the affine
source because y=Z/X has a pole while zeta!=0. It is not a point of a
homogeneous substitute for that fibre.

For any rational Q, expressed in X,Z, restriction to this place is a Laurent
series with finite principal part. Along F=p, the complete chain rule gives

    J_xy(P,Q)=-X*F_Z(X,Z(X))*dQ/dX.

Hence a mate would require

    dQ = -kappa*dX/(X*F_Z(X,Z(X))).

The right side has residue -kappa/f'(zeta), which is nonzero. The derivative
of a Laurent series sum a_j X^j has residue zero, since its possible X^-1
coefficient is 0*a_0. This contradicts rationality of Q. QED.

This is not generic coefficient reasoning: first FIX every complex coefficient
of F, then use the actual generic value of its map P. The same argument works
for each such F. No special complex stratum is discarded.

## 2. An explicit dual of ALL native columns, without choosing a root

Let d=deg f and b_d=lc(f). Work in the finite etale K-algebra

    E=K[zeta]/(f(zeta)-p).

Every operation below is over K for this fixed original P. Define
Z(X)=zeta+sum_(n>=1) z_n X^n in E[[X]] recursively by

    z_n= -[X^n] F(X,Z_<n(X)) / f'(zeta).

The inverse of f'(zeta) exists because f(Z)-p is squarefree over K. For each
native monomial x^i*y^j define

    lambda_P(x^i*y^j)=0                                      if i>j,
    lambda_P(x^i*y^j)=b_d*Trace_(E/K)( zeta^(d-1)
                *[X^(j-i)] Z(X)^j/F_Z(X,Z(X)) )              if i<=j.  (1)

This is finite for every monomial and so defines a K-valued C-linear functional
on the ENTIRE polynomial ring. It does not require a bound on Q.

**Corollary P1-DUAL.** lambda_P(J(P,Q))=0 for every polynomial Q, and
lambda_P(1)=1.

Proof. Formula (1) is -b_d times the trace of zeta^(d-1) times the residue
of Q-independent H*(-dX/(X F_Z)) at all the retained places. For H=J(P,Q)
this differential equals dQ and all residues vanish individually. For H=1,
Lagrange interpolation on the simple roots of f-p gives

    b_d*Trace(zeta^(d-1)/f'(zeta))=1.

Indeed compare coefficients of Z^(d-1) in the interpolation formula for
Z^(d-1). This proves both identities. QED.

For any fixed complete native Q-support, put lambda on ALL Jacobian rows and
zero on the extra source-mark rows. It annihilates the entire matrix and its
value on the affine source is kappa. Clear the finitely many denominators in
p to get a polynomial-cofactor identity. They are rational-function denominators
in the actual P-value, not a generic-rank localization in the F-coefficient
parameter space. Alternatively a complex p0 avoiding their finite zero set
gives an ordinary complex covector. For rational F and suitable rational p0,
the exported finite covector is rational.

The same full chart multiplier/inverse-binomial transport as note 01 applies:
for a translated Jacobian row indexed by (i,b), use

    ell_raw[(i,b)]=-lambda_P((x-1)^i*y^b)/h0.

The complete affine marks remain present with zero dual weight.

The nonconstant-f guard is essential even for the rational conclusion:
for P=x*p(xy), one has J(P,xy)=P, hence J(P,xy/P)=1. Here F(0,Z)=0,
so P1-RES does not apply. This retains the R12-03 rational-mate control.

### Closed formula for an unbounded native family

For P=a*x+(xy)^m, a!=0, m>=1, formula (1) becomes

    lambda(x^i*y^j)=0 unless i<=j and m divides j,
    lambda(x^i*y^j)=(-a)^(j-i)*p^(j/m-(j-i))
                         *binom((j+1-m)/m,j-i) otherwise.   (2)

Derive it from Z(X)=zeta*(1-a*X/p)^(1/m), zeta^m=p, followed by the
trace. Thus (2), not a finite experiment, defines an all-degree dual.
For m>=2 these P have NO affine critical points: P_y=m*x^m*y^(m-1)
and P_x=a+m*x^(m-1)*y^m cannot both vanish. The obstruction is genuinely
at retained finite-Z boundary points, not just an affine gradient test.

## 3. Exact native guard and why it fails on the remaining H6 family

The hypothesis P in C[x,xy] means EVERY native monomial x^i*y^j has i>=j.
The weight-zero polynomial must contain a nonconstant diagonal monomial.
The checker refuses inputs with even one i<j term; it never drops that term.
R12-03/03 section 8 records that the actual prepared H6 source has both signs
of i-j, including a nonzero corner (mU,mV) with U<V. Thus P1-RES is NOT
a universal H9/H10 obstruction and supplies no general different bound to P2.

A route-changing native completion control is, for any d>=1,

    Q=x+y, P=x+(x+y)^(2d), J(P,Q)=1.

Its weight-zero face is binom(2d,d)*(xy)^d. Its full negative-weight part
is essential; deleting it would put the remaining polynomial in P1-RES's
excluded class. The original pair is an automorphism, with

    x=r-s^(2d), y=s-r+s^(2d).

All four inverse identities hold. This is not an H6 terminal record, but it
forbids extending the residue theorem to mixed weight by forgetting those
coefficients. The next section follows this obstruction through a complete,
unbounded ORIGINAL-polynomial sector instead of stopping at that failure.

## 4. Complete all-complex classification for P=x+H_d(x,y)

**Theorem P1-HOM.** Let H_d be a nonzero homogeneous complex polynomial of
any degree d>=2 and let P=x+H_d. There exists a polynomial Q with
J(P,Q)=kappa in C* iff

    H_d=c*(y-a*x)^d, c in C*, a in C.                   (3)

Every such Keller pair is a polynomial automorphism, and all four inverse
identities are given below. There is no degree bound on Q. This statement
covers every complex coefficient stratum of this restricted family.

Proof. Write H_d=x^d h(y/x), where h is a nonzero polynomial of degree e<=d.
If h is constant, P_y=0 and P_x=1+d*h*x^(d-1) has a complex zero, impossible
for a Keller component.

Suppose h has at least two distinct roots. Put g=gcd(h,h') and b=h'/g.
Then b is nonconstant and gcd(b,h)=1: at a root of h of multiplicity l,
h' and g have exactly multiplicity l-1, so b does not vanish there. Choose
zeta with b(zeta)=0, hence h'(zeta)=0 and h(zeta)!=0. Choose nonzero t with

    d*h(zeta)*t^(d-1)=-1.

At (x,y)=(t,t*zeta), homogeneity gives

    P_y=t^(d-1)*h'(zeta)=0,
    P_x=1+t^(d-1)*(d*h(zeta)-zeta*h'(zeta))=0.

Thus no mate exists. This argument includes repeated roots of h and h'.
An algebraic certificate is the nonzero finite algebra
C[zeta,t]/(b(zeta), d*h(zeta)*t^(d-1)+1). Invertibility of h modulo b
makes it finite free of rank d-1 over the nonzero algebra C[zeta]/(b),
so it has a complex point.

It remains that h has exactly one distinct root, so

    H_d=c*x^k*(y-a*x)^e, e>=1, k=d-e>=0.

The source shear X=x, Y=y-a*x has determinant one. If k=1, the point X=0
with 1+c*Y^e=0 is a critical point of P. If k>=2, the complete native
Hamiltonian argument in section 5 excludes EVERY polynomial Q. Hence k=0,
which is exactly (3).

Conversely, set Y=y-a*x. For (3), the map (P,Y) has polynomial inverse
x=P-c*Y^d, y=Y+a*x, and J(P,Y)=1. In these coordinates any solution is

    Q=kappa*Y+v(P), v in C[P],

because J(P,-) is differentiation with respect to Y. Consequently define

    Y0=(s-v(r))/kappa,
    g1(r,s)=r-c*Y0^d,
    g2(r,s)=Y0+a*g1(r,s).

Direct substitution gives separately g1(P,Q)=x, g2(P,Q)=y,
P(g1,g2)=r and Q(g1,g2)=s. QED.

This is a completed degree-one implication on the stated homogeneous-plus-
linear family, not a proof that an arbitrary H6 P belongs to it.

## 5. The missing one-root branch: eliminate Q with all common-power modes

Let P=X+c*X^k*Y^e, c!=0, k>=2, e>=1, and write r=k-1, g=gcd(e,r).
Use the EXACT grading w(X)=e, w(Y)=-r. Both terms of P have weight e, so
J(P,-) raises weight by r. A constant source can only come from Q's weight
-r part, and every monomial of that part has the form

    Q_(-r)=Y*v(z), z=X^(r/g)*Y^(e/g), v in C[z].

Direct native differentiation gives

    J(P,Y*v(z)) = (1+c*z^g)*v+(e/g)*z*(1+c*z^g)*v'
                                      +c*r*z^g*v.

For deg v=l>=0, its highest coefficient is multiplied by
c*(k+(e/g)*l), and its degree becomes l+g>=1. This nonzero leading pivot
cannot cancel to a nonzero constant. Other Q weights have different output
weights and cannot help. This proves exclusion for the complete polynomial
Q, retaining all common-power modes rather than assuming they vanish.

An explicit complete-native dual is zero except on monomials X^(r*n)*Y^(e*n),
where its value is

    ell_n=(-1/c)^n * product_(j=0)^(n-1) (1+e*j)/(k+e*j), ell_0=1.

The recurrence (1+e*n)*ell_n+c*(k+e*n)*ell_(n+1)=0 proves annihilation
of every source-weight column; all other weights get zero. Thus the result
also exports actual all-column polynomial obstruction coefficients.

## 6. Machine exports, finite evidence, and the remaining universal arrow

obstruction.json specifies guarded native families, their all-degree dual
formulas, and an exact rational covector for P=x+(xy)^2 on the COMPLETE
Q rectangle 0<=i,j<=3. The finite certificate is independently replayed
by replay_certificate.py using only standard-library Fraction arithmetic, an
AST polynomial parser and direct native differentiation. Its verifier requires
every domain column and target row, including zero rows, and rejects five
deliberate corruptions. It is not advertised beyond its guard.
check_fibre.py uses formal implicit expansion and trace in Q[zeta]/(f-p0)
as one oracle, direct native Jacobians as another, and the independent closed
formula (2) as a third. Theorem P1-HOM is proved above, not inferred from
its finite calibrations.

None of the guards is supplied by the general mixed-weight H6 front end.
In the actual remaining family, negative native weights can move/remove the
logarithmic boundary points, and extra nonhomogeneous source terms defeat the
homogeneous critical-point classification. No proof here controls those
changes through all radial rows. No universal H9/H10 implication is closed.
No nonautomorphic Keller pair is constructed.

The primary finite-type scope remains: for each fixed COMPLETE record algebra
R_sigma with all named units adjoined, absence of complex points after kappa
localization implies that localization is zero, hence kappa^N_sigma in I_sigma
for some finite record-dependent N_sigma. This follows from Hilbert
Nullstellensatz (Stacks Project, Theorem 10.34.1, tag 00FV), since a nonzero
finite-type C-algebra has a complex maximal point. No uniform exponent across
unbounded labels is needed. The missing input is still actual emptiness on
EVERY relevant complete record, not the recovery of such an exponent.
