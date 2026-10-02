# q=1: an unrestricted coupled-gap adapter and counted regular edge centres

2 October 2026. AUTHOR PROOF; FRESH INDEPENDENT REVIEW PENDING.
Base read: a85f42fba21617d29fa86724766b9cb65f26665a.
Consumer: B0_NEW_GLOBAL_INPUT. Existing job: q1-whole-source-sol-20261002/coupled-adapter.
No canonical mathematical status is promoted by this packet.

## 0. Scope and actual gain

Keep one actual polynomial Keller pair P,Q in S=C[x,y], J(P,Q)=kappa!=0,
R=C[P,Q], K=Frac(R), L=Frac(S), mu=[L:K]. Assume the complete CLOSED
rectangles with nonzero northeast coefficients

    d=rg, e=sg, g>=1, 1<r<s, gcd(r,s)=1, p>=2,
    supp P subset [0,dp] x [0,d], P_(dp,d)=1,
    supp Q subset [0,ep] x [0,e], Q_(ep,e)=beta!=0.

The counterexample application retains g>=3 from the reviewed degree filter.
The proof itself does not need that filter, minimality, a generic target
centre, a single y-edge root, a primitive Hamiltonian, or a degree cutoff.
The exponent q is ONE here; it is not a Kummer cover index.

After an actual translation of y, put X=1/x,Y=1/y,M=x^p*y,D=p+1.
There is a UNIQUE finite constant Laurent polynomial

    Phi(T)=sum_(j=1-d)^e c_j*T^j, c_e=beta,

such that, in the SAME double Laurent coefficient carrier
C[[X,Y]][X^-1,Y^-1],

    P=rho^d, rho=M*f^(1/d), f in 1+X*C[X,Y],
    delta=Phi(rho)-Q
         =Cgap*X^(dp-1)*Y^(d-1)*(1+X*H),
    Cgap=-kappa/[d*(p-1)], H in C[[X,Y]].           (1)

This is the missing q=1 coupled representation, with the correct ONE-SIDED
unit, not the unsupported unit 1+XY*H. The entire y edge is retained below.
The existing finite monic key proof then extends in total degree: all Phi,
all g, and all characteristic gcds are retained. Its q>=2 unit-edge selector
does NOT transfer wholesale. The new remaining finite centres and a class
of their exact e*f contributions are identified in Sections 5-6.

Neither (1) nor the resulting initial algebra is a source contradiction.
No marked conductor allocation or proof of JC2 is claimed.

## 1. Only the heavy edge is lawfully made monomial

The highest x-Jacobian row and gcd(r,s)=1 give

    lc_x P=F0(y)^r, lc_x Q=beta*F0(y)^s, deg F0=g,

with F0 monic. The finite residue lemma in the pinned leading-edge packet
uses the actual outputs to produce b0 in C[y] with

    gp*F0*b0'-F0'*b0=(kappa/r)*F0.

For clarity its degree consequence needs no additional theorem. A pole of
b0 at a root of F0 would have uncancelled coefficient -gp*j-m for pole
order j>0 and root multiplicity m; elsewhere the coefficient is -gp*j.
Thus b0 has no finite pole. If deg b0>1, the top row forces
(gp)*deg b0=g, impossible. A constant b0 is also impossible. Hence b0 is
linear, and the differential equation forces F0=(y-eta)^g.
The translation y_old=y+eta has polynomial inverse and determinant one;
it preserves both rectangles. Now

    lc_x P=y^d, lc_x Q=beta*y^e.

Every noncorner P monomial has x degree<dp but y degree may equal d.
This is exactly f in 1+X*C[X,Y]. No x translation or simplification of the
opposite edge has been made. All source/target fields are transported by
this one source isomorphism; there is no target recentering.

The opposite leading row supplies a MONIC polynomial F(x), deg F=gp,

    lc_y P=F^r, lc_y Q=beta*F^s.                  (2)

It is not assumed to be a power of one linear polynomial.

## 2. The two expansions, including the resonant coefficient

### x infinity

In C(y^(1/p))((x^-1)), set z=P^(1/(dp)) with leading x*y^(1/p), so
z^p=rho. Formal inversion of this series gives

    x=sum_(i<=1) a_i(y)*z^i, a_1=y^-1/p,
    Q=sum_(k<=ep) b_k(y)*z^k,
    b_k'=(kappa/(dp))*(k+dp)*a_(k+dp).

For k>1-dp, b_k is constant. The p conjugations of y^(1/p) send z to
omega*z; uniqueness of the expansion of the SAME polynomial Q gives
sigma(b_k)=omega^(-k)*b_k. Such a constant can be nonzero only if p|k.
The multiples in [2-dp,ep] correspond exactly to j in [1-d,e]. They
produce Phi_x with that finite support. At k=1-dp integration gives

    b_(1-dp)=kappa/[d*(p-1)]*y^(1-1/p),

because its character excludes an additive constant when p>=2. Thus

    delta_x=Phi_x(rho)-Q
      in X^(dp-1)*C[[X,Y]][Y^-1],
    [X^(dp-1)]delta_x=Cgap*Y^(d-1).              (3)

These coefficient statements use the formal inverse only to extract
identities; they do not evaluate the series on a missing branch.

### y infinity: do NOT use the q>=2 character argument

In E=C(x,w), choose w^g=F with infinity expansion
w=x^p*(1+O(X)). It embeds in C((X)); all other conjugates are retained
as conjugates of E, not identified with this chosen branch. The SAME
binomial rho has expansion rho=y*w*(1+O(y^-1)). Invert it over E:

    y=sum_(i<=1) A_i(x)*rho^i, A_1=1/w,
    Q=sum_(j<=e) B_j(x)*rho^j.

The full Jacobian, with its sign from the coordinate order (x,rho), gives

    B_j'=-(kappa/d)*(j+d)*A_(j+d).               (4)

The constants of this one-variable algebraic function field over C are C.
Hence B_j is a constant for j>=2-d, but the NEXT coefficient is not:

    a(x):=B_(1-d), a'=-(kappa/d)/w.              (5)

Let Psi_y collect precisely the constants j>=2-d. Then

    Psi_y(rho)-Q in Y^(d-1)*C[[X,Y]][X^-1].      (6)

Compatibility with the double carrier follows from the unique normalized
binomial root, followed by finite subtraction; arbitrary iterated Laurent
series are not identified with each other.

### Coupling at the exact cutoff

By (3),(6), delta_x-(Psi_y(rho)-Q) has no monomial X^i Y^j with
both i<dp-1 and j<d-1. If the largest nonzero exponent k of Phi_x-Psi_y
satisfies k>=2-d, its unique minimal-X monomial is

    const*X^(-pk)*Y^(-k),
    -pk<dp-1, -k<d-1,

a contradiction. Smaller powers cannot cancel that monomial: rho^k is
M^k times 1+X-series. Therefore

    Phi_x=Psi_y+c*T^(1-d), c in C.              (7)

The last term in (7) has Y degree at least d-1. Consequently delta_x
also lies in the space (6). Intersect the TWO bounded-support spaces:

    delta_x in X^(dp-1)*Y^(d-1)*C[[X,Y]].

The first strip (3) gives exactly (1). Uniqueness follows already from the
x cutoff: even k=1-d has -pk=dp-p<dp-1. The tempting strict Y inequality
FAILS at this last exponent; (7) retains it rather than assuming it away.

## 3. The entire algebraic edge is given by a finite polynomial residue

There is an ACTUAL polynomial b(x), deg b<=p, such that

    a=b/w,
    g*F*b'-F'*b=-(kappa/r)*F,
    c=c_(1-d)=[x^p]b.                           (8)

Here is a finite construction, so exactness of an unspecified differential
is not a premise. With

    C0=(P/(y^d*F^r))^(-1/d)=1+O(y^-1),
    b=(1/d)*res_y[Q*y^-1*C0*P_y dy],

only coefficients through order d+e-1 enter. The expression belongs to
C(x), with denominators powers of F. Its quotient by w is
(1/d)*res_y[Q*rho^-1*P_y dy], which under the formal change y -> rho
is precisely the coefficient B_(1-d). Differentiation of this residue,
subtracting the residue of a y derivative, proves (5),(8).

Divide the ODE by F. At a finite pole of b, its leading coefficient is
-g*j-m (m=ord F, including m=0); it cannot vanish. Thus b is polynomial.
It vanishes simply at each root xi of F, and

    ord_xi F != g,
    b'(xi)=-kappa/[r*(g-ord_xi F)].              (9)

If deg b>1, the top ODE coefficient forces deg b=p; otherwise deg b=1.
It is never constant. Integrating (5) at the chosen infinity branch gives

    b/w=c+kappa/[d*(p-1)]*x^(1-p)+O(x^-p).

The x support of delta forces its constant to be the c in (7). In particular

    [Y^(d-1)]delta=(c-b/w)*w^(1-d).              (10)

This displays the full edge, not just its first term. If c=0, b is linear
and (8) forces F=(x-xi)^(gp); if c!=0, that inference is unavailable.
Every algebraic branch of (8),(10) is part of the specified field E.
No branch is declared a source coordinate or an element of L.

A useful converse delimits the gain. If actual polynomials P,Q and finite
Phi have delta=X^(dp-1)Y^(d-1)*H0 with constant term Cgap, differentiation
gives

 J(P,delta)=(-dp*f+X*f_X)*((d-1)*H0+Y*(H0)_Y)
           -(-d*f+Y*f_Y)*((dp-1)*H0+X*(H0)_X).

It lies in C[[X,Y]], while J(P,Q)=-J(P,delta) is polynomial in x,y.
Their intersection is C, and the constant is -d*(p-1)*Cgap=kappa.
Thus the gap is a compression of the complete Keller equations, not an
extra independent obstruction proving their inconsistency.

## 4. All-Phi initial algebra DOES extend; strict double support does not

Use the characteristic chain of the pinned general-n-algebra.md:

    h_0=d, j_1=e, h_1=g, n_1=r, nu_1=e;
    j_i=largest remaining Phi exponent not divisible by h_(i-1),
    h_i=gcd(h_(i-1),j_i), n_i=h_(i-1)/h_i,
    S_(i-1)=sum_(l<i)(n_l-1)*nu_l, nu_i=S_(i-1)+j_i;
    h=gcd(d,supp Phi), B=sum_i(n_i-1)*nu_i-d.

Each gcd strictly decreases; all intermediate resonant coefficients remain
in the finite conjugate products. The same semigroup proof gives positive
nu_i, B>=h>0 and nonnegative representations for n_i*nu_i. It uses only
the cutoff j_i>=1-d and coprime r,s>=2, not q>=2.

Here are all needed source-support changes. Put U_X=1+X*C[[X,Y]].
Integer powers of rho/M and products/inverses of these units remain in U_X.
For every retained j>=1-d,

    delta/rho^j in X^(p*(d+j)-1)*Y^(d+j-1)*U_X,
    p*(d+j)-1>=1, d+j-1>=0.                    (11)

It is strictly lower in TOTAL degree and in x, but may have equal y degree.
Its total degree margin is (d+j)*D-2>=D-2>0, including p=2,D=3.

For completeness, the actual key construction proceeds as follows.
Take the distinct-conjugate Laurent relation of the truncation of Phi
above j_i. It is monic of Q degree d/h_(i-1), and its first surviving
scalar exponent at the same source is S_(i-1)+j_i. Expand its remaining
coefficients in the previous monic digit basis, and discard only negative
P powers. A discarded term P^-a*prod G_l^b_l has scalar exponent
at most S_(i-1)-d<nu_i, so it cannot change that leading form.
At the final full-Phi relation the matching factor is exactly -delta;
the leading form is a nonzero multiple of xy*M^B. Every discarded digit
term has exponent<=B, hence is smaller by at least two in total degree.
This produces actual polynomials G_i,Z in R with

    in G_i=alpha_i*M^nu_i,
    in Z=alpha_Z*xy*M^B,
    G_i/(alpha_i*M^nu_i), Z/(alpha_Z*xy*M^B) in U_X. (12)

Every discarded intermediate ratio gains at least X^p*Y; every discarded
final ratio gains XY. Thus (11) proves exactly the one-sided support (12).
No formal expression is promoted to a polynomial without this truncation
in the monic KEY basis. Truncating raw Q coefficients is not the argument.

Monic division and mixed-radix Q degrees give the actual canonical basis

    P^k*prod_i G_i^b_i*Z^l, k,l>=0, 0<=b_i<n_i.

Its leading monomials are pairwise distinct: the exponent vectors of M and
xy have determinant p-1!=0; after l is fixed, successive gcd residues fix
every digit and then k. Therefore

    gr R=C[M^d,M^nu_1,...,M^nu_m,xy*M^B],
    Frac(gr R)=C(M^h,xy).                       (13)

With v0=-deg, w0 its normalized restriction to K, G=gcd(h*D,2),

    e0=G, f0=h*(p-1)/G, mu>=h*(p-1).           (14)

The value group and residue field follow from (13), exactly as in the
p>q>=2 proof: the zero-weight field is generated by
(M^h)^(2/G)/(xy)^(hD/G). These are actual homogeneous fractions of R.
Equation (14) is one local contribution, NOT a global upper bound.

## 5. Complete location of extra valuations; retain new finite centres

The finite one-sided supports in (12) still make the northeast monomial
uniquely dominant whenever both source coordinates have poles. A Bezout
product H0 of P,G_i has leading M^h; Z/H0^(B/h) has leading const*xy.
Their restricted values force the two source pole orders to be equal.
The inherited transcendental residue of the zero-weight K generator then
forces ordinary infinity. This proves its uniqueness among both-polar
extensions exactly as in the prior selector, without applying a formal
series at an arbitrary valuation.

The x-pole/y-unit case is excluded using the ACTUAL leading x coefficients
of P and Z, which remain y^d and alpha_Z*y^(B+1). The two required target
values give alpha=2gamma and p*alpha=D*gamma, impossible since p>1.
The earlier heavy-axis derivative theorem applies to P and excludes every
x-pole/y-zero extension. Both source coordinates nonnegative are impossible
because w0(P)<0. Thus all extra extensions have y a pole and x nonpolar.

Write z_edge(x)=[y^(B+1)]Z, an actual nonzero polynomial. If the residue
of x were transcendental, both F and z_edge would be units and the P/Z
value equations would again force D=2. The residue of x is therefore a
finite alpha in C. If F(alpha)*z_edge(alpha)!=0, the same contradiction
applies. Consequently every extra extension is centred at

    y=infinity, x=alpha, F(alpha)*z_edge(alpha)=0. (15)

This is the correct q=1 replacement for the unjustified statement that
all extras have x=0. Multiple roots, subsequent cancellations and every
valuation above these centres must still be retained.

## 6. Explicit edge polynomial and an exact count at regular edge roots

Put Psi=Phi-c*T^(1-d) and k0=gcd(d,supp Psi). The minimal degree ell of
C(x,w)/C(x) divides k0: the conjugation of (4) forces all constant
coefficients j>=2-d to have ell|j. Hence w^k0 is polynomial in x.
This is seen directly by factoring F, or by normality of C[x] and integrality.

Let S0 be the sum of the first-separation exponents of the nonidentity
conjugates of Psi, and set nu=S0+1-d. It is positive by the same cutoff
semigroup estimate. The matching factor of the Psi relation has y-leading
coefficient (b/w)*rho^(1-d), NOT c*rho^(1-d). All other factors have
nonzero scalar leading coefficients. Negative-P polynomialization terms
have y degree<=nu-1 and cannot change this edge coefficient.

If c=0, h=k0, B+1=nu and

    z_edge=const*b*w^(nu-1).

Here b is linear and F=(x-alpha)^(gp), so (15) has just that one centre.

If c!=0, h=1 and B+1=k0*nu. Group the final conjugate product into k0
factors above each conjugate of Psi. The matching group's leading term is
((b/w)^k0-c^k0)*rho^(k0*(1-d)); the other groups contribute their earlier
scalar differences. Therefore

    z_edge=const*w^(k0*(nu-1))*Xi,
    Xi=b^k0-c^k0*w^k0 in C[x],
    deg Xi=p*(k0-1)+1.                          (16)

The leading coefficient of Xi is k0*c^(k0-1)*kappa/[d*(p-1)]!=0 by
(8). At a root of Xi outside F=0, b!=0 and

    Xi'=-(k0*kappa/d)*b^(k0-1)!=0.

Thus all these regular-edge centres are simple. At a root alpha of F
of multiplicity m_alpha, (9) gives

    ord_alpha Xi=min(k0,k0*m_alpha/g),

with no tie because m_alpha!=g. All exponents are integers since w^k0
is polynomial. The number of distinct roots of Xi outside F is exactly

    N_free=p*(k0-1)+1-sum_(F(alpha)=0)min(k0,k0*m_alpha/g). (17)

Each such centre contributes EXACTLY ONE unramified residue-degree-one
extension of w0. Here is the local-field argument, retaining the actual
polynomials. At a free centre use t=1/y and

    zhat=t^(B+1)*Z(x,1/t).

Because z_edge has a simple zero there, (t,zhat) are regular local
parameters (their completed local ring is C[[t,zhat]]). P has a unit
coefficient times t^-d. Every scalar key has a unit coefficient times
t^-nu_i. If the bottom exponent causes a final characteristic drop, its
new scalar key has coefficient const*b*w^(nu-1), also a unit there;
otherwise all scalar keys come from the preceding truncations. If gamma=e/e0 for an extension, restrictions to P and Z force

    nu(t)=D*gamma, nu(zhat)=(D-2)*gamma.

Here h=1 and e0=gcd(D,2). The actual zero-weight K generator has leading
constant times t^((D-2)/e0)/zhat^(D/e0). Its residue is transcendental
because it generates the restricted target residue field. Thus the
valuation is the monomial valuation in these two regular parameters;
normalization forces gamma=1/e0 and e=1. Its residue generator is the
same displayed monomial, giving f=1.

Conversely the monomial valuation with coprime weights
(D/e0,(D-2)/e0) exists at this centre and restricts to w0. To check the
restriction on ALL R, use the canonical basis: local initial terms are
nonzero constants times t^(-S-(B+1)l)*zhat^l. Distinct basis monomials
cannot cancel, including equal weighted degrees; l and then the scalar
gcd digits distinguish them. Hence its value on every source R element
is -deg/e0. The transcendental residue argument also proves uniqueness.
Positive parameter values justify completed expansions; no original
inverse-variable series is evaluated at this new point.

The complete defectless divisorial degree accounting therefore reads,
when c!=0,

    mu=(p-1)+N_free+
       sum_(centres alpha with F(alpha)=0) sum_(nu above alpha) e_nu*f_nu. (18)

The last sum is NOT bounded here. Repeated/cancelling branches at F=0
are still the difficult source problem, not deleted exceptional cases.

## 7. Verification, residual, and review boundary

verify.py checks the inverse-variable bracket, finite residue on genuine
polynomial automorphisms, one-sided algebraic-edge controls, exact finite
monic-key polynomialization and support inequalities. Its rational full-J
controls deliberately have nonpolynomial Q: for example

    g=3,r=2,s=3,p=2, F=(x-1)^2*(x+1)^4, b=x^2-1,
    P=y^6*F^2, Q=y^9*F^3+b*y^-5/F^2, J=-4.

They retain all algebraic edge roots and show why replacing 1+X*H by
1+XY*H, or deleting c*T^(1-d), is not justified by the residue equation.
They are not actual RNS Keller sources and not counterexamples to JC2.
All computations are exact controls, not a universal proof certificate.

Before this packet the unrestricted q=1 formal adapter was unproved.
The candidate now supplies it and the total-degree initial algebra, with
actual finite edge centres instead of an unjustified single root. It also
counts the regular centres in (18). The complete q>=2 light-axis family,
the remaining q=1 root centres, and the marked finite-target conductor
allocation are NOT closed. The new normal forms provide no polynomial
Keller replacement, no upper bound on mu, and no inverse theorem.

Fresh independent mathematical review is required, especially of the exact
cutoff, coefficient B_(1-d), one-sided key truncation, final grouped edge
product and the local completed-parameter argument in (18). No independent
agent/reviewer, repository-wide gate or canonical graph promotion is claimed.

### Pinned repository inputs (read, not rewritten)

- leading-edge-residue-20261001/result.md, blob 1b300b71a82bfa2c08b6fff9e41fde99db87e7b9.
- sol-global-descent-20261002/sol-20261002-general-n-algebra.md,
  blob c4d5727971b20c07dd11b7be51d79ab4af727160.
- sol-global-descent-20261002/sol-20261002-general-n-support.md,
  blob dda0e4c7b25ac0efc22e1777bfc00bfa77c50d09.
- source-corner-obstruction-20261002/x-pole-exclusion.md,
  read in the conversation at blob 83d565d9cfc02c12ed175b1e185e43e6f33e47b9;
  its theorem is used only with the same actual P and ordinary target valuation.

No external theorem or priority claim is added. The proof is a source
adapter plus explicit valuation bookkeeping, not a completed JC2 proof.
