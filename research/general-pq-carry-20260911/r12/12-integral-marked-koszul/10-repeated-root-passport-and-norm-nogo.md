# Repeated-root residual passport and the norm-globalization no-go

Date: 2026-09-16.
Status: **AUTHOR PROOF; independent review pending. Universal H9/H10 remain OPEN.**

This note does two things.  First it removes the squarefree restriction from
the residue-map construction of note 09.  Second it records why taking norms
of the algebraic terminal eigenfunction does not repair the Sol globalization
gap: the norm symmetrizes away exactly the same-fibre information.

## 1. General sourced residual equation

Start from note 08's exact equation

    c*rho'*Y-g*rho*Y'=C*rho,       C!=0,                          (1)

where c,g are positive integers, rho is nonconstant, and every distinct root
of rho is a simple root of Y.  Write

    rho=prod_i (z-alpha_i)^(m_i),
    R=rad(rho)=prod_i(z-alpha_i),
    Y=R*S,       gcd(R,S)=1.                                      (2)

Note 08 proves that Y is squarefree and that

    c*m_i != g                                                        (3)

for every i.  At an extra root beta of S,

    Y'(beta)=-C/g,                                                 (4)

and at alpha_i,

    Y'(alpha_i)=C/(c*m_i-g).                                      (5)

Assume deg Y=N>1.  Comparing the highest degree in (1) forces

    c*E=g*N,       E=deg rho.                                     (6)

Put d0=gcd(c,g) and

    c=d0*n,       g=d0*m,       gcd(m,n)=1.                       (7)

Then (6) gives

    E=m*L,       N=n*L                                            (8)

for an integer L>=1.  In the multi-root branch c>g, hence n>m; the case
N=1 is the pure one-root branch already isolated in note 08.

## 2. Primitive three-value map with multiplicity marks

Define

    Psi=rho^n/Y^m.                                                 (9)

The common factor R in rho,Y is NOT discarded: its multiplicities remain in
the local orders

    e_i=n*m_i-m >0                                                (10)

at the shared roots alpha_i.  At every extra root of S, Psi has a pole of
order m.  Directly from (1),

    Psi'/Psi = C/(d0*Y).                                          (11)

Thus there is no finite critical point away from the roots of Y.

Let s=deg R be the number of distinct roots of rho.  The degree of Psi is

    d=m*(N-s).                                                     (12)

Proof.  The total zero order at the alpha_i is

    sum_i(n*m_i-m)=nE-ms=mnL-ms=m(N-s).

The extra roots of S number N-s and each contributes pole order m, giving the
same total.  QED.

At infinity Psi tends to a nonzero finite value Lambda.  Equation (11) has
order z^-N, so

    Psi-Lambda = const*z^(-(N-1))+higher,                          (13)

with nonzero constant.  Therefore infinity has ramification index N-1 over
Lambda.  Necessarily

    d>=N-1.                                                        (14)

The remaining number of sheets in that fibre is

    I=d-(N-1)=m*(N-s)-N+1 >=0.                                   (15)

Every one of those finite points is unramified because (11) is nonzero there.
Consequently the complete primitive passport is

    over 0:        e_i=n*m_i-m,  i=1,...,s;
    over infinity: m repeated N-s times;
    over Lambda:   N-1, followed by I entries equal to 1.         (16)

Entries equal to one in the first line are, of course, unramified; they are
kept because they carry the source multiplicity mark m_i.

Riemann--Hurwitz is an identity:

    sum_i(e_i-1)+(N-s)(m-1)+(N-2)=2d-2.                           (17)

This can be checked by inserting sum e_i=d.  Hence (16) is the entire
ramification, not a partial passport.

### Corollary 2.1 (Mason boundary)

The inequality I>=0 is precisely

    m*s <= (m-1)N+1.                                              (18)

Equality I=0 means the third fibre consists only of infinity.  In that case
numerator and denominator of Psi differ, after scaling, by a nonzero constant;
Mason--Stothers is sharp.  Therefore the case I=0 cannot be dismissed by a
naive polynomial-abc inequality.  It is a genuine equality case and needs the
marked source data.

For squarefree rho, m_i=1 and (16) reduces after cancelling the common R to
the passport of note 09.

## 3. What the complete source still remembers

Equation (16) depends on every m_i separately, not merely on E or s.  The local
source law is recoverable from the zero indices:

    m_i=(e_i+m)/n.                                                (19)

Thus passing to the reduced curve rho=0 would lose source information even
though the underlying rational map remains three-valued.  This is the
passport analogue of the `(lambda^2)` warning in the literal coefficient
ring.

The branch I>0 has the same mixed-fibre feature used by the reviewed Sol
obstruction: one ramified point and a finite unramified point over Lambda.  A
future globalization of the corresponding radial factor is therefore excluded
by exactly the same same-fibre pole/unit mechanism.  The equality branch I=0
has no such finite point and must be attacked separately.

## 4. Norm of the algebraic eigenfunction: exact no-go

Now use the finite algebraization from R12-04.  Let

    V(Y)=-(H/D)Y,
    E=L(Y),       d=[E:L],       L=C(x,y),                       (20)

where Y is the normalized algebraic terminal eigenfunction.  Characteristic
zero gives a unique extension of V to a normal closure.  Every L-conjugate of
Y obeys the same eigen-equation.  Therefore its field norm

    N_Y=Norm_(E/L)(Y) in L^*                                      (21)

satisfies

    V(N_Y)=-(d*H/D) N_Y.                                         (22)

So finite algebraization automatically produces a rational eigenfunction.
This does **not** contradict the reviewed Sol theorem, because its angular
leading coefficient is not forced to be constant.

To see the loss exactly, put H/D=H0/D0 in lowest terms and use R12-04's
identity

    Y^D0=Phi*r^-H0,       V(Phi)=0.                               (23)

Let F=L(Phi), e=[F:L] and t=[E:F], so d=e*t.  Taking norms in (23) gives

    N_Y^D0
      = Norm_(F/L)(Phi)^t * r^(-H0*d).                            (24)

The first factor belongs to L^V=C(zeta) at the reviewed Sol scope.  Hence the
angular coefficient of N_Y is exactly a D0-th root of a rational function of
psi divided by the compensating power of R0.  It is the compensation which
defeats the same-fibre pole/unit argument.

Indeed rearranging (24),

    N_Y^D0 / Norm_(F/L)(Phi)^t = r^(-H0*d),                        (25)

so after symmetric descent one recovers only the already available rational
radial eigenfunction.  Trace, determinant and exterior-power constructions
have the same defect: they are symmetric in the constant-cover conjugates and
therefore land in the invariant norm data.

This proves a precise NO-GO:

> finite algebraization + field norm does not replace branchwise rational
> globalization in the Sol route.

It remains useful that (22) is a rational eigenfunction, but its leading
angular coefficient is exactly the datum that the Sol theorem cannot discard.

## 5. Next live split

The high-centre relative/Koszul route has now reduced to two genuinely distinct
subproblems:

1. `I>0`: retain one branch (or an equivalent non-symmetric marked class) well
enough to invoke the reviewed mixed-fibre Sol obstruction;
2. `I=0`: exclude the Mason-equality/Shabat residual using opposite-endpoint,
   deck-character or literal coefficient marks, since same-fibre mixing is
   absent.

Symmetric norm data cannot solve (1), and radical/reduced data cannot solve
(2) without losing the multiplicity vector `(m_i)`.
