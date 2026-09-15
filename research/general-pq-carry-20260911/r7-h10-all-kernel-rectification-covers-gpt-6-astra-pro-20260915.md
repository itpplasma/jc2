# H10: every algebraic rectification has positive genus, with all kernels retained

**AUTHOR PROOF; independent review pending. Full H10 A/B remains OPEN.**
GPT-6 Astra Pro, 15 September 2026.
Branch: worker/r7-h10-endpoint-finite-systems-gpt-6-astra-pro-20260915.
Input checkpoint: 593e0493f7bb78928a23738b368e42bd3483a92f.
Only new worker files; no PLAN, graph, main or max edit.

## Working packet

TERMINAL CLAIM: exclude the full same-coefficient R6 system (18) on A/B,
retaining all marks, both windows, descent and nonzero source.
ESTABLISHED HERE: a complete classification of the MINIMAL function fields
of all algebraic separated rectifications of the two finite angular forms.
In particular no rational parametrization exists, even after rational
base change and with every algebraic homogeneous kernel constant retained.
FIRST GAP: (18) has not been proved to admit such contact coordinates.
FALSIFIER: a genus-zero algebraic rectification, or a missing kernel or
parameter degeneration in the field and ramification classification.
FORBIDDEN: canonical cover degree as Keller degree; deleting H^(2/3);
positive-genus obstruction as full H10 emptiness without the missing bridge.
CHECK: check_r7_h10_all_kernel_covers.py. Symbolic discriminants, factors,
implicit differentiation, field generators and local ramification checks.

This builds on r7-h10-contact-publication-gpt-6-astra-pro-20260915.md,
sections 3--4 (CP), including its repair of the formerly misprinted R.
The R6/H9 scope and current family-C review remain exactly as in CP.
The new theorem is uniform in the family index m because the only input
is the angular form, not any sampled degree pair. It is an exclusion of
an entire rectification class, not a full-pair exclusion.

## 1. Definitions and elementary cover rule

Work over C and put K=C(z). Use

    A: e=4, L=5, H=z(z-1)^4(z-alpha), 2alpha^2-5alpha+5=0;
    B: e=5, L=7, H=z(z-1)^5;              L=2e-3.        (1)

Both roots of the A relation are retained. A nonzero beta is restored by
z=beta*x and constant rescalings; these do not change a function-field
degree or genus. The shared polar parameter c is not used in this theorem.

An algebraic rectification is a pair phi,psi algebraic over K satisfying

    H=phi^e psi^3, phi' psi^2=c0 in C*.                  (2)

Its minimal field is E=K(phi,psi). A prime denotes the unique extension
of d/dz. It is important to use E, not an arbitrarily enlarged cover.

We use the characteristic-zero Riemann--Hurwitz formula [RH]. For a
Kummer extension w^N=f on a smooth curve, a point of order v of f has
gcd(N,v) points above it, each of ramification index N/gcd(N,v), provided
the extension has degree N. Its total ramification contribution is
N-gcd(N,v). This local rule follows directly: in C((u)), write f=u^v a(u),
extract an N-th root of the unit a in C[[u]], and normalize w^N=u^v.
A point with gcd(N,v)=1 also proves degree N by its forced ramification.
These arguments handle negative orders and v=0 as well.

## 2. Every homogeneous kernel is explicit

Let R0 be CP's corrected monic primitive, C_R its nonzero source:

    R0_A=z^4-2(alpha+4)z^3/3+(3alpha+5)z^2/2-5(alpha+1)z/6,
    C_RA=-5(alpha+1)/6;
    R0_B=z^4-10z^3/3+35z^2/9-14z/9, C_RB=-14/9;
    3R0'-2(H'/H)R0=C_R.                                (3)

For (2) set R=phi psi^2. Logarithmic differentiation gives exactly

    3R'-2(H'/H)R=-L c0.                                (4)

The source is nonzero, so a=-L*c0/C_R is nonzero. The homogeneous
difference satisfies ((R-a R0)/H^(2/3))'=0 and hence is a complex
constant on its algebraic function field. Thus

    R=a R0+b H^(2/3), a!=0, b in C.                     (5)

The constant-field assertion is elementary: a nonconstant meromorphic
function on a smooth complex curve has a nonzero differential.

The scaling (phi,psi)->(t^3 phi,t^(-e)psi) preserves H and multiplies
R and c0 by t^(-L). Choose t^L=a. After this legitimate constant scaling,

    R=R0+lambda H^(2/3), c0=-C_R/L, lambda in C.          (6)

There is no missing a=0 stratum: it would have c0=0. Changing the cube
root of H only changes lambda by a cube root of unity. No homogeneous
constant in (5) has been declared zero or rational.

## 3. The zero-kernel fields: degrees 5/7 and genera 2/3

Put gamma=(5-alpha)/3 and q2=z^2-7z/3+14/9. Factorization of (3) gives

    R0_A=z(z-1)(z-alpha)(z-gamma),
    R0_B=z(z-1)q2.

All indicated roots are distinct. For A this follows by substituting the
possible collisions into 2alpha^2-5alpha+5; for B disc(q2)=-7/9 and
q2(0),q2(1) are nonzero. The following reduced identities hold:

    H^2/R0^3=(z-1)^L/D,
    D_A=z(z-alpha)(z-gamma)^3,
    D_B=z q2^3.                                        (7)

If lambda=0, (2),(6) give phi^L=H^2/R0^3 and
psi=H/(phi^(e-1)R0). Hence

    E=C(z,xi), xi^L=D, phi=(z-1)/xi.                    (8)

The simple zero of D at zero forces degree L. The finite branch orders
of D are (1,1,3) in A and (1,3,3) in B. Its degree is L, so infinity is
unramified. Each of the three finite points has full ramification L.
Therefore 2g(E)-2=-2L+3(L-1)=L-3, giving genus 2 in A and 3 in B.

## 4. The nonzero-kernel fields are exactly degree 3L

Assume lambda!=0. Choose y with y^3=H and R=R0+lambda*y^2. Then

    y^2=(R-R0)/lambda in E,
    y=(y^2)^2/H in E.                                   (9)

The cubic field K0=C(z,y) has degree 3 because H has a simple zero.
Set v=psi/y. Since phi^e v^3=1, choose integers A,B with -3A+eB=1
and define w=phi^A v^B. One may take (A,B)=(1,1) in A, (3,2) in B.
Then phi=w^(-3), v=w^e, and

    E=K0(w), w^L=t+lambda, t=R0/y^2;
    phi=w^(-3), psi=y w^e.                              (10)

These are equalities of generated fields, not just an auxiliary cover.
Conversely (10) gives every normalized nonzero-kernel rectification:

    t'=C_R/(3y^2), phi'psi^2=-C_R/L,
    phi^e psi^3=H, phi psi^2=R0+lambda*y^2.              (11)

The first identity follows by differentiating y^3=H and (3); the rest
follow by differentiating w^L=t+lambda. They retain the entire kernel.

### All fibers and ramification of t on K0

The normalized cubic curve has genus g0=1 in A and g0=0 in B: its finite
Kummer branch orders are (1,4,1) and (1,5), and infinity is unramified
because deg H=6. This follows from the rule in section 1 and [RH].

At a root of H of multiplicity h, a local uniformizer gives
ord(z-root)=3, ord y=h, ord R0=3; hence ord t=3-2h. At the repeated
root z=1, t has its unique pole, of order L. At each simple H root it
has a simple zero. At every additional simple R0 root there are three
unramified cubic points, each a simple zero of t. Thus deg(t)=L.

At every ordinary finite point, (11) makes dt nonzero. At a simple H
root ord(dt)=(3-1)-2=0. The three points over z=infinity have local
coordinate u=1/z, y~zeta*u^(-2), zeta^3=1. There

    t(infinity)=zeta,
    dt~-(C_R/(3zeta^2))*u^2 du.                          (12)

Consequently each has index 3, and these three DISTINCT finite branch
values 1,zeta,zeta^2 are the only finite critical values. The repeated
H root is the sole point over t=infinity, of index L. As a check, the
ramification total is (L-1)+3*2, giving g0=1/0 as above.

It follows for every lambda!=0, without a genericity assumption:

    lambda^3 != -1: t+lambda has L simple zeros;
    lambda^3 == -1: it has one order-3 zero and L-3 simple zeros. (13)

There is always a simple zero, since L=5 or 7. Therefore w^L=t+lambda
has degree L over K0, and (9)--(10) give [E:K]=3L, exactly.
Its pole has order L and causes no Kummer ramification. All zeros in
(13) have order coprime to L; there are no other ramification points.

### The genus table, with every parameter stratum

Applying [RH] to (10),

    ordinary: 2g(E)-2=L(2g0-2)+L(L-1),
    special:  2g(E)-2=L(2g0-2)+(L-2)(L-1).

Combining this with (8) proves the complete table:

| family | normalized kernel | [E:C(z)] | genus(E) |
|---|---|---:|---:|
| A | lambda=0 | 5 | 2 |
| A | lambda!=0, lambda^3=-1 | 15 | 7 |
| A | lambda!=0, lambda^3!=-1 | 15 | 11 |
| B | lambda=0 | 7 | 3 |
| B | lambda!=0, lambda^3=-1 | 21 | 9 |
| B | lambda!=0, lambda^3!=-1 | 21 | 15 |

In particular, allowing the homogeneous algebraic term never lowers the
minimal degree below L and never produces genus zero. The lambda=0
field must NOT be replaced by K0(w): that larger cubic extension of the
minimal field would give the wrong degree and genus in that row.

## 5. A rational base change cannot remove the obstruction

**Theorem.** There are no nonconstant Z(s) in C(s) and Phi(s),Psi(s)
in C(s) with

    H(Z(s))=Phi(s)^e Psi(s)^3,
    Phi_s(s) Psi(s)^2=c0 Z_s(s), c0!=0.                 (14)

Proof. Because Z is nonconstant in characteristic zero, identify K=C(z)
with C(Z(s)). The pair Phi,Psi is an algebraic rectification over K,
and its minimal field is a subfield of C(s). The table gives positive
genus for that field. The resulting nonconstant map from P1_s to its
smooth projective curve is impossible by [RH]: its left side is -2
while its right side is nonnegative. QED.

This excludes rationally parametrized rectification on EVERY finite
rational cover, not just phi,psi rational in the original z. It includes
both A-label roots and every kernel constant. The theorem applies also
to any proposed gluing whose leading coefficients would satisfy (14).
It does not turn the canonical degree L into a Keller-sheet count.

## 6. Exact independent parameter certificate

Put k=lambda^3. After removing the fixed H-root factors, the norm of
t+lambda in (10) is

    N_k(z)=D(z)+k(z-1)^L.

The checker obtains the full symbolic discriminants

    disc(N_k)_A=5^5(305alpha+37) k^2(k+1)^2/(2^15 3^6),
    disc(N_k)_B=-2^18 7^7 k^4(k+1)^2/3^36.             (15)

The A constant is nonzero on BOTH roots (its resultant with the label
polynomial is 2^19). At k=-1, N_k has degree exactly L-3, with simple
finite roots. They are

    A: [(20alpha+20)z^2-(25alpha+85)z+72]/72;
    B: [378z^4-1701z^3+2961z^2-2359z+729]/729.          (16)

Thus the exceptional parameter and its remaining points are checked
from actual polynomial coefficients, independently of the divisor proof.
The k=0 degeneration is already handled by (8), never dropped.

## First gap

For the full H10 theorem, prove that a solution of (18) induces rational
contact coordinates of the type just excluded, or find a different
contradiction. No such implication is proved here. Arbitrary mixed-order
F,G satisfying two shared windows are not identified with a contact
pullback. Full (2,7),(3,7) and uniform A/B emptiness remain undecided.

## Controls and execution

The original A/B sourced contacts have monomial H=z^e, which is outside
(1) and has the rational solution phi=z,psi=1. They are not falsely
excluded. Zero-source compositions fail c0!=0. The Abhyankar and
triangular-automorphism controls do not have (1)--(2). The rational
non-descent control and incomplete-window controls cannot establish the
missing implication from (18). Every nonzero lambda and both label roots
are kept; no rank or coefficient is made generic.

The checker passed 65 exact checks in 0.422 s, cap 45 s. An initial test
cross-multiplied R0^3/H^2-1 by D instead of (z-1)^L; that checker error
was corrected. None of the stated mathematical predictions changed.
The input primitive correction is separately recorded in CP. No Groebner
basis, independent referee or repository-wide integration gate claimed.

[RH] The Stacks Project, Section 53.12, tag 0C1B, characteristic-zero
Riemann--Hurwitz formula and local different computation; read online:
https://stacks.math.columbia.edu/tag/0C1B . The cover constructions and
parameter calculations above are proved here, not quoted from [RH].
