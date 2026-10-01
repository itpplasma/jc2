# Common-source two-infinity gap and exact norm limitation

MODE / RESULT: DISCOVER -> exact coupled gap, polynomial norm narrowing,
and a scoped no-go against a bare norm-degree or Euler-top contradiction.
This is unpromoted scratch for fresh independent Luna review.

## Frozen scope and source

Base HEAD: `5b0eb4a6da0429e2a8eef4115d82e3c8d4d335f3`.
Tracked binary-diff SHA256 at observation:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
No repository edits, commits, pushes, cluster use, or protected-host access.
Only this scratch file is written. No literature was needed or downloaded.

Read inputs and SHA256:

- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- Reviewed `leading-edge-residue-20261001/result.md`:
  `0e8704f84501851d876f32a3ca4340647865282150ee9730f06eb6a759124dfb`.
- Its `review.md`:
  `e9a8df25fe283f1ef30a3344c19bc11d8a584b1d2edbef0350f3df8b58bc6481`.
- Unreviewed `/tmp/jc2-signed-boundary-20261001/residue-hierarchy.md`:
  `b0e3ad66e5d074e5f76eb9091deefd1283e624a56f14ab37681b690c47af70e2`.
  The needed formal inversion and gap argument are reconstructed below.

Quantifiers: ONE arbitrary actual literal-rectangle polynomial Keller pair,
with source rings `R=C[P,Q]` inside `S=C[x,y]`,
`K=Frac(R)`, and `L=Frac(S)`,

    u=g*p, v=g*q, gcd(p,q)=1, p>q>=2,
    d=r*g, e=s*g, gcd(r,s)=1, 1<r<s,
    P=(x^p*y^q)^d + lower rectangle terms,
    Q=beta*(x^p*y^q)^e + lower rectangle terms,
    beta*kappa != 0, J(P,Q)=kappa.

The reviewed edge lemma applies to the x edge because u>v. It applies to
the y edge because v does not divide u: q>=2 and gcd(p,q)=1. Independent
source translations put both pure-power edge roots at zero. Accordingly
every other nonconstant monomial of P has x degree <dp and y degree <dq;
the same statements hold for Q with ep,eq. Translation does not change J.

Put X=1/x, Y=1/y, M=x^p*y^q, and

    f=P/M^d=1+Delta, Delta in XY*C[X,Y],
    rho=P^(1/d):=M*f^(1/d),
    B=C[[X,Y]][X^-1,Y^-1].

The formal root is an auxiliary coefficient carrier, not an assertion that
P^(1/d) lies in Frac(S). All powers rho^j belong to B. No series is evaluated
on a missing source branch.

## A. Reconstructed finite expansions and identical first strips

For the x expansion let m=dp,n=ep, w=y^(q/p) in E=C(y^(1/p)),
and z=P^(1/m)=x*w*f^(1/m). Invert this unique formal series at infinity:

    x=sum_(i<=1) a_i(y)*z^i, a_1=w^-1,
    Q=sum_(k<=n) b_k(y)*z^k.

In coordinates (z,y), constant J gives exactly

    (partial_y Q)|z = (kappa/m)*z^(1-m)*partial_z x,
    b_k'=(kappa/m)*(k+m)*a_(k+m).

Consequently b_k'=0 for k>1-m and

    b_(1-m)'=(kappa/m)*w^-1,
    b_(1-m)=kappa/[d*(p-q)]*y/w + c.

The differential constant field of E is C: with t=y^(1/p), its derivation
is a nonzero rational multiple of d/dt. The p conjugations w->omega*w
send z->omega*z; uniqueness of the formal inversion and the actual
polynomial Q give sigma(b_k)=omega^(-k)*b_k. Thus for k>1-m a constant
b_k can survive only if p divides k. For k=1-m, its character is omega^-1,
so the integration constant c is zero when p>=2. This uses the same Q.

The multiples of p in 2-m<=k<=n correspond exactly to 1-d<=j<=e. Hence
there is a finite constant Laurent polynomial

    Phi_x(T)=sum_(j=1-d)^e c_(x,j)*T^j, c_(x,e)=beta,
    Q=[Phi_x(rho)]_(nonnegative x powers),
    D_x=Phi_x(rho)-Q,
    [x^-1]D_x=...=[x^(2-dp)]D_x=0,
    [x^(1-dp)]D_x=C*y^(1-dq),
    C=-kappa/[d*(p-q)].                              (1x)

The first displayed coefficient follows by substituting the leading
z=x*w into b_(1-m)*z^(1-m); all other omitted terms start at lower x powers.

The y expansion uses E'=C(x^(1/q)), leading root x^(p/q), and local
root P^(1/(dq)). Its Jacobian after exchanging source coordinates is
-kappa. Integrating its first row gives the same positive first coefficient
of Q-Phi_y(rho), because (-kappa)/(q-p)=kappa/(p-q). Since q>=2,
the identical character argument excludes its integration constant and
again gives the cutoff 1-d. Therefore

    Phi_y(T)=sum_(j=1-d)^e c_(y,j)*T^j, c_(y,e)=beta,
    Q=[Phi_y(rho)]_(nonnegative y powers),
    D_y=Phi_y(rho)-Q,
    [y^-1]D_y=...=[y^(2-dq)]D_y=0,
    [y^(1-dq)]D_y=C*x^(1-dp).                       (1y)

Both rho series are the restrictions of the chosen global binomial root:
its leading monomial is M and its normalized unit has constant coefficient 1.

## B. Common Laurent polynomial and the exact double gap

Set a=dp-1,b=dq-1. The statements in A place the remainders in

    D_x in X^a*C[[X,Y]][Y^-1],
    D_y in Y^b*C[[X,Y]][X^-1].

These are support conditions. Writing X^a*B would erase the condition
because X is invertible in B. Consequently D_x-D_y has no monomial
X^iY^j with i<a AND j<b.

If H=Phi_x-Phi_y is nonzero, choose its largest exponent k. The monomial
X^(-pk)Y^(-qk) has coefficient exactly [T^k]H in H(rho): the leading unit
coefficient is 1, and every smaller exponent has larger minimal X degree.
But k>=1-d implies

    -p*k <= dp-p < dp-1=a,
    -q*k <= dq-q < dq-1=b.

This contradicts H(rho)=D_x-D_y. Thus Phi_x=Phi_y=:Phi, and intersecting
the two support spaces gives the exact simultaneous gap

    D=Phi(rho)-Q in X^a*Y^b*C[[X,Y]].                (2)

The two first-strip identities in (1x),(1y) strengthen it to

    D=C*X^a*Y^b*(1+XY*G(X,Y)), G in C[[X,Y]],
    C=-kappa/[d*(p-q)] != 0.                        (3)

This is the first new valid coupled bridge. Equality would fail without
the cutoff: rho^-d=P^-1 lies in both gap spaces and has zero polynomial
projection, so adding a multiple of it cannot be detected by these gaps.
This is a same-source algebraic ambiguity, not a replacement-source control.

## C. Exact converse and the limitation of the gap alone

For any polynomial P=M^d*f with f in 1+XY*C[X,Y], any finite Phi, and
actual polynomial Q, suppose D=Phi(rho)-Q=X^a*Y^b*h with h formal. Then
J(P,Phi(rho))=0 and direct differentiation gives

    J(P,D)=(-dp*f+X*f_X)*(b*h+Y*h_Y)
             -(-dq*f+Y*f_Y)*(a*h+X*h_X).

Thus J(P,Q)=-J(P,D) belongs to C[[X,Y]]. It also belongs to
C[X^-1,Y^-1] because P,Q are actual polynomials. The intersection of
these two rings is C, and the constant coefficient above is

    J(P,Q)=-d*(p-q)*h(0,0).                         (4)

In particular (2) with h(0,0)=C is an exact compressed equivalent
Keller source system under the stated finite-Phi/polynomial-Q premises.
The leading strips follow from the necessary x/y rows for that system.
This does not rule out a new theorem using the equations; it rules out
presenting the double gap itself as extra independent polynomiality input.


## D. Exact orbit norm, including g>1

Let J_Phi={j:c_j!=0}, h=gcd(d,J_Phi), t=d/h, and

    l=max(0,-min J_Phi), k=l/h.

Here h divides every support exponent, so k is a nonnegative integer;
h divides g=gcd(d,e). In an ABSTRACT field C(Z), choose u0 with u0^d=Z.
The stabilizer of Phi(u0) in mu_d is exactly mu_h. Define

    Psi(Z,W)=Z^k*product_(zeta in mu_d/mu_h)
                         (W-Phi(zeta*u0)).           (5)

The quotient denotes distinct cosets, including the identity once. The
product is invariant under mu_d, so its coefficients belong to C[Z,Z^-1].
Each factor has minimum u0 Laurent exponent at least -l. The product
therefore has minimum Z Laurent exponent at least -t*l/d=-k, proving
Psi in C[Z,W]. This proof does not
identify d with the degree of a field extension of the original source;
it is an abstract universal polynomial identity, then evaluated at P,Q.

For each nonidentity coset put

    j_zeta=max{j:c_j*(1-zeta^j)!=0},
    A_zeta=c_(j_zeta)*(1-zeta^(j_zeta)) != 0.

The largest differing exponent dominates its other terms in both source
coordinates. Because j_zeta>=1-d, it also strictly dominates D in both:

    p*j_zeta>1-dp, q*j_zeta>1-dq.

Thus every nonidentity factor Q-Phi(zeta*rho) has top monomial
A_zeta*M^(j_zeta), and its normalized unit belongs to 1+XY*C[[X,Y]].
The identity factor is -D. Therefore the ACTUAL SOURCE POLYNOMIAL

    G_N=Psi(P,Q) in R subset S

has the exact top corner

    G_N=A_N*x^(p*K_N+1)*y^(q*K_N+1)*(1+XY*H_N),
    A_N=-C*product_(zeta!=1) A_zeta != 0,
    K_N=d*k-d+sum_(zeta!=1) j_zeta.                 (6)

H_N is formal. Since G_N is polynomial, the displayed corner uniquely
dominates every other nonconstant monomial in both source coordinates.
In particular deg_x G_N=p*K_N+1, deg_y G_N=q*K_N+1, and
its total degree is (p+q)*K_N+2.

For g>1 some top coefficients cancel among conjugates. Exactly
(d-g)/h cosets have zeta^e!=1 and hence j_zeta=e. The remaining
nonidentity cosets number g/h-1 and have j_zeta>=-l. It follows that

    K_N >= ((d-g)/h)*e-d + (((d-g)/h)+1)*l
        >= ((d-g)/h)*e-d
        >= (r-1)*e-d
         = g*((r-1)*s-r) >= g >= 1.                (7)

The last inequality uses r>=2 and s>=r+1. Thus the bare necessity of
nonnegative polynomial corner degrees is AUTOMATIC throughout this family;
it supplies no obstruction. Negative powers of Phi increase the bound
through the denominator-clearing term, rather than creating negative degree.

For comparison the product over ALL d conjugations is the h-th power of
the distinct product. The universally cleared full norm is exactly

    P^(d-1)*product_(zeta in mu_d)(Q-Phi(zeta*rho))
      =P^(d-1-l)*G_N^h.                            (8)

The exponent is nonnegative because l<=d-1. Its top has x,y exponents
h+p*[d*(d-1-l)+h*K_N], h+q*[d*(d-1-l)+h*K_N].
For g=1, necessarily h=1: the square brackets reduce to
(d-1)*e+d*(d-2), agreeing with the full-norm expression. For g>1,
assuming every nonidentity conjugate differs already at e is incorrect;
(6)-(8) retain the actual lower support and repetitions.

## E. Exact limitation and next missing hypothesis

A top corner xy*M^(K_N) is permitted by the actual conclusion G_N in R:
polynomial combinations in P,Q can cancel their shared powers of M.
The top being off that ray does not contradict ring membership. In
particular E=q*x*d_x-p*y*d_y kills M, and E(xy)=(q-p)*xy, but the top
monomial does not prove E(G_N)=(q-p)*G_N. No Euler eigenfunction premise
or closure of R under E has been established; none is silently imported.

Nor may G_N automatically replace an output in a minimal Keller pair.
The orbit size t=d/h is at least r>=2, so Psi has W degree >=2 and

    J(P,G_N)=kappa*Psi_W(P,Q)

has a nonconstant second factor (P,Q are algebraically independent).
The pair (P,G_N) therefore does not have constant nonzero Jacobian.

The established narrowing is (3) together with the exact source norm
(5)-(8). The scoped no-go is against concluding impossibility solely
from its corner being off the M ray, its polynomial degrees, or an
unproved Euler eigenfunction property. This is not a no-go against all
radical or norm methods. A further source-derived constraint on the
full lower support of G_N, or on permitted target cancellations, remains
needed for a uniform obstruction. The excluded q=1 subcase is untouched.
No marked polar/conductor estimate, ramification exclusion, properness,
or JC2 conclusion is asserted.

Independent checking: a bounded child separately proved the equality,
localized-support intersection, distinct-orbit norm polynomiality,
corner formula, stronger bound (7), reconstructed Section A, converse
Section C, and full norm (8). That is independent algebraic
checking, not fresh independent Luna promotion review. Only the controller
can request such review and promote the result.
