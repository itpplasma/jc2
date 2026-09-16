# An all-degree hostile family on the Mason-equality residual

Date: 2026-09-16.
Status: **PROVED HERE AS AN EXPLICIT ALGEBRAIC CONTROL; independent review pending.**
This is not a Keller counterexample and does not satisfy the original H6/U1
inverse-source marks.  It proves that the residual sourced ODE plus its full
multiplicity passport cannot by itself exclude the `I=0` branch.

## 1. Construction

Fix integers

    m>=2,       k>=0,                                               (1)

and a scalar `a in C*`.  Put

    d=(m+1)*k+1,
    A=z^k,
    S=z^d+a.                                                       (2)

Define

    R=((S^m-a^m)/z^(d-1)).                                        (3)

The numerator is divisible by `z^d`, hence certainly by `z^(d-1)`, so R is a
polynomial.  More explicitly, with `u=z^d`,

    R=z * ((u+a)^m-a^m)/u.                                        (4)

Finally set

    rho=R*A,
    Y=R*S.                                                        (5)

## 2. Exact source identity

### Theorem 1

The pair `(rho,Y)` satisfies

    (m+1)*rho'*Y-m*rho*Y'=C*rho,                                  (6)

with the nonzero constant

    C=m*d*a^m.                                                     (7)

Proof.  By construction

    R*A^(m+1)=S^m-a^m.                                            (8)

Also

    S'=d*z^(d-1)=d*A^(m+1).                                       (9)

Differentiate (8):

    A^(m+1)*(R'+(m+1)R A'/A)=m*S^(m-1)S'
                             =m*d*A^(m+1)S^(m-1).

Thus

    R'+(m+1)R A'/A=m*d*S^(m-1).                                  (10)

Divide the left side of (6) by rho=RA and use Y=RS.  It becomes

    R'S+(m+1)R(A'/A)S-m R S'
      =m*d*S^m-m*d*R*A^(m+1)
      =m*d*a^m,

by (8)-(10).  Multiplying back by rho proves (6)-(7). QED.

Hence this family satisfies the exact repeated-root equation of notes 08-11
with reduced weights `(n,m)=(m+1,m)` and nonzero source.

## 3. Multiplicity and passport checks

The polynomial R is squarefree and coprime to S.  Indeed (4) has the simple
root z=0 because the quotient has value `m*a^(m-1)` there.  Its other roots
satisfy

    z^d=a*(xi-1),       xi^m=1,       xi!=1.                       (11)

The nonzero right sides for the distinct roots of unity xi are distinct, and
each equation in z has d simple roots.  None is a root of S, since S=0 would
require `z^d=-a`, corresponding to xi=0.  Thus R is squarefree and gcd(R,S)=1.

Consequently Y=RS is squarefree.  The root z=0 has multiplicity k+1 in rho;
every other root of rho has multiplicity one.  The degrees are

    deg R = m+(m^2-1)k,
    deg rho = m*(1+m*k),
    deg Y = (m+1)*(1+m*k).                                       (12)

Thus `L=1+m*k` in note 11.  The number of distinct roots is

    s=deg R=deg rho-k.                                            (13)

The primitive residual map is

    Psi=rho^(m+1)/Y^m
       =R*A^(m+1)/S^m
       =1-a^m/S^m.                                                (14)

Its degree is `m*d=deg Y-1`; the fibre over `1` consists only of infinity,
with total ramification `deg Y-1`.  Hence `I=0` exactly.

The zero indices retain the source multiplicities.  At z=0 the index is

    (m+1)(k+1)-m=(m+1)k+1=d,                                     (15)

while every other zero is simple.  This matches the full marked passport in
note 10, not only its reduced support.

## 4. Consequence

The family exists for every `m>=2` and every `k>=0`.  Therefore none of the
following can be a universal terminal argument:

* `I=0` is impossible;
* repeated roots of rho are impossible;
* the sourced residual first-order ODE has no polynomial solution;
* Mason equality by itself is contradictory;
* the consecutive reduced weights `(1,m)` alone force emptiness.

A valid exclusion of this branch must use information absent from the family:
the literal inverse image in the ORIGINAL `(x,y)` polynomial rectangle, the
opposite endpoint/deck marks, or a global source/normalization condition tied
to the same original Keller pair.

This is a hostile calibration, not evidence for a Keller counterexample.
