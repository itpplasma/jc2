# Escape-defect drop budget and the Frobenius root law

Date: 2026-09-16.
Status: **AUTHOR PROOF; independent review pending. Universal H9/H10 remain OPEN.**

This note continues the primitive residual case of note 07.  It extracts the
first unavoidable source layer of the approximate-root defect and proves a
local multiplicity formula identical in shape to the terminal contact defect
degree `(mn-m-n)E+1`.

## 1. Fixed radial weight and primitive leading pair

Work over an algebraically closed characteristic-zero field.  In a literal
radial chart

    x=A(t)+L*z*t^R,       y=C_y*t^(-H),       c=R-H>0,              (1)

let a polynomial Keller pair satisfy

    J_(z,t)(F,G)=K*t^(c-1),       K!=0.                            (2)

Assume the triangular reduction of note 07 has stopped at

    F=t^p*phi(z)+lower,
    G=t^q*psi(z)+lower,                                             (3)

where

    p=g*a,       q=g*b,
    gcd(a,b)=1,       a,b>1,
    p+q>c,                                                        (4)

and

    phi=A0*rho^a,       psi=B0*rho^b,
    A0*B0!=0.                                                     (5)

Put the positive source excess

    epsilon=p+q-c=g(a+b)-c.                                      (6)

Define the polynomial escape defect

    D=G^a-Lambda*F^b,
    Lambda=B0^a/A0^b.                                            (7)

Its leading degree `g*a*b` cancels.  Write

    D=t^d*delta(z)+lower,       delta!=0,
    r=g*a*b-d>0.                                                  (8)

The integer r is the weighted defect drop.

## 2. Exact defect-drop budget

The polynomial identities

    J(F,D)=a*G^(a-1)*J(F,G),
    J(D,G)=-b*Lambda*F^(b-1)*J(F,G)                              (9)

hold before taking any leading form.

### Theorem 1

    1 <= r <= epsilon.                                            (10)

If `r<epsilon`, then the leading defect face satisfies

    d*phi'*delta-p*phi*delta'=0.                                  (11)

Equivalently at every root of rho of multiplicity m, if
`n=ord(delta)` there, then

    g*n=d*m,
    g divides r*m.                                                (12)

Proof.  The right side of the first identity in (9) has exact t degree

    c-1+(a-1)q.                                                   (13)

The left side has degree at most `p+d-1`.  Hence

    p+d >= c+(a-1)q,

or, after (4),(6),(8), `r<=epsilon`.  Positivity of r is the top cancellation
in (7).  If the inequality is strict, the coefficient at `t^(p+d-1)` must
vanish; direct differentiation gives (11).

At a root of rho with order m, `ord(phi)=a*m`.  Taking orders in the rational
identity obtained from (11), or just its first nonzero local coefficient,
gives

    d*a*m=p*n=g*a*n.

Thus `g*n=d*m`.  Since `d=gab-r`, reduction modulo g gives `g | r*m`.
QED.

This theorem uses the constant source quantitatively.  Merely knowing that
the top defect cancels would give no upper bound on r.

## 3. The first source layer has exact Frobenius multiplicity

Assume now that

    r=epsilon,
    d=g*a*b-epsilon.                                              (14)

Then equality holds in the degree comparison above and the leading part of
(9) is the nonzero polynomial differential equation

    d*phi'*delta-p*phi*delta'
       =a*K*psi^(a-1).                                            (15)

(The fixed chart/unit factors may be absorbed into K.)

### Theorem 2 (Frobenius root law)

Let zeta be any root of rho of multiplicity m>=1.  Then

    ord_zeta(delta)=(a*b-a-b)*m+1.                                (16)

In particular delta is divisible by

    rho^(a*b-a-b) * rad(rho).                                     (17)

Proof.  Put `n=ord_zeta(delta)`.  The two terms on the left of (15) have
lowest possible order `a*m+n-1`.  Their leading coefficient is a nonzero
scalar times

    d*m-g*n.                                                       (18)

The right side has exact order `b*(a-1)*m`.

First suppose (18) is nonzero.  Equality of orders gives

    a*m+n-1=b*(a-1)*m,

which is exactly (16).

It remains to exclude cancellation in (18).  If `d*m=g*n`, then n is an
integer and, comparing it with the integer

    n0=(a*b-a-b)*m+1,

one obtains from (6),(14)

    n0-n=1-c*m/g.                                                  (19)

Both n0 and n are integers, so `c*m/g` is an integer.  It is positive.
If it is one, the lowest left-hand coefficient cancels precisely at the
order of the nonzero right side, so the left side starts strictly later: a
contradiction.  If it is at least two, then `n>n0`, so the entire left side
starts later than the right side even before cancellation: again a
contradiction.  Hence (18) cannot vanish, and (16) follows.  Multiplying the
local divisibilities over all distinct roots proves (17). QED.

The `+1` is forced by the nonzero source.  It disappears if (15) is replaced
by the source-free Wronskian, which is why a purely leading common-power
argument cannot recover this obstruction.

## 4. Reduced residual equation

Put

    f=a*b-a-b,
    R0=rad(rho),
    delta=rho^f*Y.                                                 (20)

Theorem 2 says every root of rho is a simple root of Y.  Substitute (5),(20)
into (15) and divide the common nonzero scalar and `rho^(a-1)`.  Using

    d-g*f=c                                                        (21)

(which follows from `d=gab-epsilon` and (6)), one obtains the exact equation

    c*rho'*Y-g*rho*Y'=C1*rho,       C1!=0.                         (22)

Thus the whole primitive escape has been reduced to a two-polynomial sourced
Wronskian equation of strictly smaller algebraic complexity.

At a root zeta of rho of multiplicity m, equation (22) gives

    Y'(zeta)=C1/(c*m-g),                                          (23)

so in particular

    c*m != g.                                                      (24)

At any root eta of Y which is not a root of rho,

    Y'(eta)=-C1/g.                                                 (25)

All roots of Y are therefore simple.  Equations (23)-(25) are literal
Stieltjes-type derivative constraints, not a choice of local sheets.

## 5. Squarefree common factor: a new sourced contact

If rho is squarefree, Theorem 2 gives `Y=rho*S` with
`gcd(rho,S)=1`.  Divide (22) by rho.  The result is

    (c-g)*rho'*S-g*rho*S'=C1.                                    (26)

This is again a constant weighted-Wronskian contact equation.

If `deg rho=E` and `deg S=N`, comparison of the leading coefficient in (26)
shows

    (c-g)*E=g*N.                                                   (27)

There is no alternative leading degree because the right side is a nonzero
constant.  In particular a squarefree residual with more than one root can
exist only on this exact arithmetic resonance.  Equation (26), rather than an
undefined appeal to self-similarity, is the smaller sourced contact which must
be fed to the next descent/ramification step.

When rho is not squarefree, writing `rho=R0*A` gives the equally explicit
polynomial equation

    (c-g)*R0'*S + c*R0*(A'/A)*S - g*R0*S'=C1,                      (28)

where `Y=R0*S` and `R0*(A'/A)` is polynomial.  The repeated-root contribution
is therefore visible and cannot be erased by passing to the reduction.

## 6. Degree consequence away from resonance

Let `E=deg rho` and let `s` be the number of distinct roots of rho.  From
(17),

    deg delta >= f*E+s.                                           (29)

On the other hand, applying degree comparison directly to (15) shows that if

    g does not divide epsilon*E,                                  (30)

then the leading coefficient on the left cannot cancel and necessarily

    deg delta=f*E+1.                                              (31)

Consequently under (30),

    s=1.                                                           (32)

So every arithmetically nonresonant primitive escape has a common factor rho
with a single distinct root; after translation it is a pure power of z.
The only multi-root primitive escapes lie on the explicit resonance
`g | epsilon E` and must satisfy the smaller contact equation (22)/(26).

Proof of (31).  Let `D0=deg delta`.  If the leading coefficient of the left of
(15) is nonzero, degrees give `E+D0-1=E*(a-1)*(b-1)`, hence (31).  If it
vanishes, `d*E=g*D0`; because `d=gab-epsilon`, this implies
`g | epsilon E`.  Under (30) that alternative is impossible.  Combine with
(29). QED.

## 7. Exact residual cases

The primitive high-centre state is now partitioned into two narrower classes:

1. **nonresonant:** `g ∤ epsilon*deg(rho)`.  Then rho has one distinct root,
   and the entire leading pair is pure after translating that root;
2. **resonant:** `g | epsilon*deg(rho)`.  Then the defect quotient Y obeys the
   sourced equation (22), with the squarefree specialization (26) and the
   derivative constraints (23)-(25).

Either class is substantially smaller than the original H9 high-centre open.
No universal exclusion is claimed here.  The next useful composition is with
R12-07's pure-edge dynamic moves in case 1 and R12-08/R12-11's
ramification/different bounds in case 2.
