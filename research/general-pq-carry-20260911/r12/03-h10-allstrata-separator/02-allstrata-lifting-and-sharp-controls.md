# R12-03: constructive all-strata lifting and sharp higher-degree controls

2026-09-16. GPT-6 Astra Pro. **AUTHOR PROOFS; independent review pending.**
These results transport valid certificates. They do not supply the missing
H9-specific certificate and do not promote H10_ALL_STRATA.

Notation: T,b,I,J_h,h0 are the COMPLETE objects in note 01. No coefficient
fraction field is used. The nilpotent and reduced controls below extend,
rather than erase, the R10-09 cofactor-atlas controls.

## 1. Lifting through a nilpotent thickening

Let N be an ideal in A with `N^e=0`. Suppose, over A/N, a degree-D certificate
has been proved:

    h0^D=sum_i qbar_i*fbar_i^h.                         (1)

The f_i include ALL relevant linear and nonlinear incidence equations.
Choose lifts q_i and put

    n=h0^D-sum_i q_i*f_i^h in N*A[X,h0].               (2)

Then `n^e=0`. The difference-of-powers identity gives the EXPLICIT lift

    h0^(D*e)
      =(sum_i q_i*f_i^h)
          *sum_(r=0)^(e-1) h0^(D*(e-1-r))*n^r.        (3)

Thus a certificate on a reduced quotient, together with a proved nilpotence
exponent of the kernel ideal, gives a literal certificate on the thickening.
No test-ring map is required to factor through a rank stratum. Every factor
in (3) is retained; the nilpotent error is not set to zero at first order.
When kappa has first been inverted, finitely many powers of kappa can be
cleared at the end. The proof is the identity
`u^e-n^e=(u-n)*sum u^(e-1-r)n^r`, with u=h0^D.

For a lifted ordinary adjoint lambda with

    lambda*T in N^Ncols, lambda*b=1 mod N,

write `L=Tg-b*h0` and `n=h0+lambda*L`. Then the special case D=1 is

    h0^e=-(lambda*L)*sum_(r=0)^(e-1)h0^(e-1-r)*n^r.  (4)

This is a finite polynomial certificate even when no global A-linear
normalized adjoint exists. It is not a claim that lambda*T=0 over A.

A nilpotence bound for N must be proved or supplied; merely writing N as a
radical ideal does not provide it. Over a fixed noetherian nonreduced base its
nilradical is nilpotent, but no all-corner exponent is inserted without proof.

## 2. Constructive closed/open gluing

Work in the full affine polynomial ring and let a be any parameter. Suppose
one has ACTUAL ideal certificates

    a^p in I,               1=u+a*v with u in I.       (5)

The first is a denominator-cleared certificate on D(a); the second is a
certificate on the exact closed quotient a=0. Then

    1=u*sum_(j=0)^(p-1)(a*v)^j + v^p*a^p in I.        (6)

The identity is direct multiplication. It handles a zero divisor or a
nilpotent a. In particular it is not gluing by pretending the two strata
partition all nonreduced functors of points.

A finite rank-stratified certificate tree can be lifted with (3) and glued
with (6), PROVIDED each leaf's actual certificate and each required power is
supplied. The cofactor atlas alone supplies neither that leaf nonvanishing nor
a proof that this tree ends with contradictions on every H9 leaf.

## 3. Exact homogeneous transport through unit elimination

For an actual named unit pivot, write

    T=[[P,Q],[R,S]], b=(b_I,b_K), det(P) a unit.

The homogeneous pivot equations solve

    g_I=P^-1*(b_I*h0-Q*z).                             (7)

Substitution in every remaining equation gives

    (S-R*P^-1*Q)*z-(b_K-R*P^-1*b_I)*h0=0.             (8)

Nonlinear H9 equations are substituted in the SAME expression (7), without
projecting away z or their auxiliary variables. Equations (7)-(8) induce an
isomorphism of the homogeneous forcing algebras, fixing h0. Thus actual
source nilpotence and actual homogeneous certificates transport both ways.
When recording homogeneous degrees, keep the original homogeneous equations
after substitution, including any h0 factors; do not silently rehomogenize a
lower-degree dehomogenized remainder.

At degree one, this reduces to the usual contravariant adjoint lift

    nu*(S-R*P^-1*Q)=0,
    lambda=(-nu*R*P^-1,nu),
    lambda*b=nu*(b_K-R*P^-1*b_I).                       (9)

Equation (7) proves the corresponding higher-degree transport. Every affine
endpoint/source shift in b_I remains present. Since this is an isomorphism
over the named unit chart, it commutes with arbitrary base change from that
chart, including rank drops of the REMAINING matrix.

## 4. Glue the actual first-source norm locus, with an explicit exponent

The R10-09 permanent unit-strip reduction uses

    A(xi,y)=P(1+xi,y),  A_0(y)=[xi^0]A, A_1=[xi^1]A,
    D=mV, E=nV, d=D-1,
    C=A_0'/(D*tau), a monic polynomial of degree d.

The finite algebra B=A[y]/(C) is free even at collisions and nilpotents. Let
Delta be the determinant of multiplication by class(A_1). The full first
Jacobian row implies, in the same incidence variables,

    Delta*Norm_B(class(B_0'))=kappa^d.                 (10)

This existing R10 result follows by taking determinants in
`class(A_1)*class(B_0')=kappa*1`. It excludes Delta=0 for invertible kappa;
it does not exclude the remaining Delta-unit locus.

On Delta!=0, the existing two unit blocks and top mark give the exact small
system on `(n-m)V+1` coefficients. Suppose a NEW proof on that small system
were to provide a homogeneous certificate which, after (7) and clearing only
Delta and kappa, reads

    Delta^a*kappa^b*h0^D0 in J_h.                     (11)

Let N_h be the homogeneous degree-d norm polynomial. Homogenizing (10)
without losing its source gives

    Delta*N_h-kappa^d*h0^d in J_h.                    (12)

Put `u=kappa^d*h0^d`, `v=Delta*N_h`. Then the exact polynomial identity is

    kappa^(d*a+b)*h0^(D0+d*a)
      =N_h^a*(Delta^a*kappa^b*h0^D0)
       +kappa^b*h0^D0*(u-v)
           *sum_(j=0)^(a-1)u^(a-1-j)*v^j.             (13)

For a=0 the second term is zero. Both terms on the right lie in J_h by
(11)-(12). Thus (13) supplies a complete all-strata certificate, including
Delta=0 and every nilpotent thickening, from a valid small-system certificate
on its surviving open locus. In affine form it yields
`kappa^(d*a+b) in I`.

This is an explicit all-strata compatibility theorem. It shows exactly how
a successful remaining H10 proof can be globalized, without repeating rank
or root analyses on the eliminated locus. It does not establish (11).

## 5. Sharp reduced rank-jump control: arbitrary degree is necessary

For EVERY q>=1, over the smooth reduced base A=C[a], set

    T=(a,0)^transpose, b=(1,a^q),
    L1=a*g-h0, L2=-a^q*h0.                            (14)

The system is inconsistent on every field fibre: at a=0 the first equation
is 0=1; at a!=0 the second equation is 0=a^q. Every global linear adjoint
has first entry zero, so its value on b lies in (a^q), never a unit. No finite
family of such global linear adjoints generates a unit source ideal.

Nevertheless the following finite homogeneous certificate holds:

    h0^(q+1)
     =-h0*sum_(r=0)^(q-1)h0^(q-1-r)*(a*g)^r*L1
      -g^q*L2.                                        (15)

The exponent q+1 is SHARP. Indeed eliminating h0 using L1 identifies the
forcing algebra with

    C[a,g]/(a^(q+1)*g),       h0=a*g.                  (16)

Here h0^q=a^q*g^q is not a multiple of a^(q+1)*g, while h0^(q+1) is zero.
Thus the minimal degree of a homogeneous certificate is q+1.

This proves that matrix size, generic rank, and reducedness ALONE give no
uniform bound on the needed symmetric degree: even a 2-by-1 matrix over the
fixed smooth affine line has arbitrarily large minimal source nilpotence
index as the polynomial source changes. It does NOT disprove an H10-specific
bound involving the actual corner degrees and marking structure.

Even a polynomial function of the target that vanishes on every T*g cannot
repair this example by itself. Such a function vanishes on the entire first
coordinate line: substituting target (a*g,0) embeds C[a,v1] into C[a,g].
It is therefore divisible by v2, and its value at b is divisible by a^q.
The necessary higher certificate in (15) involves the original solution
variable g; it is not an invariant function on a coarse image quotient.

## 6. Sharp nilpotent control

Over A=C[eps]/(eps^e), e>=2, take T=[eps], b=1. With L=eps*g-h0,

    h0^e= -sum_(r=0)^(e-1)h0^(e-1-r)*(eps*g)^r*L.     (17)

Before imposing eps^e=0 the right side differs from h0^e by
`-eps^e*g^e`. The source h0 has exact nilpotence index e, since the forcing
algebra is A[g] with h0=eps*g. In particular no claim that a geometric
rank-zero covector is already an adjoint over A is needed. Formula (17) is
also the direct geometric-series lift (4).

These controls show why restricting a general specialization-safe method to
normalized global linear adjoints is insufficient. The marked symmetric
algebra supplies a higher-degree replacement; it is not claimed to be the
only possible replacement. These are not realized H9 fibres and do not imply
that H10's source is nilpotent.

## 7. Exact computations and the unresolved terminal step

`check_allstrata_separator.py` constructs the finite matrices (10) of note 01
and verifies (15) against them and against independently expanded identities.
Groebner remainders over Q[a,g,h0] verify the sharp exponents q=1,...,7; over
Q[eps,g,h0] with eps^e retained they verify e=2,...,8. No coefficient parameter
is treated as an invertible element of a rational-function field.

The checker also verifies norm gluing and the exact nonlinear control

    h0^2=-(g+h0)*(g-h0)+g^2,

where the linear equation alone is soluble. The proofs above apply to every
q,e, not merely these checks.

The first unsupplied implication is still (11), for EVERY actual H9 small
system. A finite cofactor cover, generic maximal rank, the Euler derivative,
or the mere existence of this certificate tower does not prove it. The tower
and lifting formulas therefore close the TRANSPORT question, not H10.
