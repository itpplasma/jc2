# Third corrected row and the repeated-root (2,3) closure

17 September 2026. Status: AUTHOR-PROOF; independent review required.
This continues notes 07--08 on the same full-support RNS branch. No square-free
or generic-root hypothesis is used. All identities below are in the original
polynomial variables; rational expressions are only bookkeeping devices and
polynomiality is proved where it is used.

Write

    A=ru, B=su,
    P=x^A a^r+x^(A-1)p1+x^(A-2)p2+x^(A-3)p3+...,
    Q=beta*x^B a^s+x^(B-1)q1+x^(B-2)q2+x^(B-3)q3+... .

As in note 08, `a` is the unique monic shared edge root. Put

    R1=q1-(beta*s/r)*a^(s-r)*p1,

    R2=q2-(beta*s/r)*a^(s-r)*p2
         -beta*s*(s-r)/(2*r^2)*a^(s-2r)*p1^2,

and now define the third raw common-power discrepancy

    R3=q3-(beta*s/r)*a^(s-r)*p3
         -beta*s*(s-r)/r^2*a^(s-2r)*p1*p2
         -beta*s*(s-r)*(s-2r)/(6*r^3)*a^(s-3r)*p1^3.       (1)

These are exactly the first three coefficients of
`Q-beta*P^(s/r)` after factoring the common highest x-power, interpreted in
`C(y)[[x^-1]]`; no formal root is asserted to be a polynomial coordinate.

Set

    delta1=p1/(r*a^r),
    delta2=p2/(r*a^r)-(r-1)/(2*r^2)*p1^2/a^(2r),
    lambda1=s-1/u, lambda2=s-2/u.

Retain the note-08 corrected second channel

    T1=R1,
    T2=R2-lambda1*delta1*R1.

The exact third corrected residual is

    T3=R3-lambda2*delta1*T2
          -(lambda1*delta2+lambda1*(lambda1-1)/2*delta1^2)*R1.       (2)

Equivalently,

    T3=R3-(su-2)/(ru)*a^(-r)*p1*T2
          -(su-1)/(ru)*a^(-r)*p2*R1
          -(su-1)*(u*(s-r)-1)/(2*r^2*u^2)
             *a^(-2r)*p1^2*R1.                                  (3)

## 1. Native third-row identity

For `Lj=u*a*Tj'-(su-j)*a'*Tj`, direct expansion of the coefficient of
`x^(A+B-4)` gives the OFF-SHELL identity

    [x^(A+B-4)] J(P,Q)
      =r*a^(r-1) * (
          L3
          +(r+s-3/u)*delta1*L2
          +((r+s-3/u)*delta2
             +(r+s-3/u)*(r+s-1-1/u)/2*delta1^2)*L1 ).            (4)

The two higher rows give `L1=L2=0`, so every Keller pair satisfies

    u*a*T3'-(su-3)*a'*T3=0.                                    (E3)

Since `su>=3`, a rational solution of (E3) has no finite poles. The expression
(2) has possible denominators only at roots of a. Hence `T3` is in fact a
polynomial. If nonzero, its root order at a root of multiplicity m is

    ord(T3)=m*(su-3)/u.

Thus its nonzero kernel exists exactly on the expected power stratum:
with `g=gcd(u,3)`, every root multiplicity of a must be divisible by `u/g`;
then, writing `a=t^(u/g)`,

    T3=c*t^((su-3)/g).

The scalar c may of course be zero.

For comparison, the exact off-shell second-row identity is

    [x^(A+B-3)] J(P,Q)
      =r*a^(r-1)*(L2+(r+s-2/u)*delta1*L1).                     (5)

This corrects the coefficient in the current `check_edge_rows.py` off-shell
assertion. The ON-SHELL note-08 identity `L2=0` is unchanged.

## 2. The repeated-root obstruction for (r,s)=(2,3)

Now specialize only `r=2,s=3`; u and every root multiplicity remain arbitrary.
Then

    R3=q3-(3*beta/2)*a*p3-(3*beta/4)*a^(-1)*p1*p2
          +(beta/16)*a^(-3)*p1^3,                              (6)

and

    T3=R3-(3u-2)/(2u)*a^(-2)*p1*T2
          -((3u-1)/(2u)*a^(-2)*p2
             +(3u-1)*(u-1)/(8u^2)*a^(-4)*p1^2)*R1.             (7)

Let alpha be a root of a and put

    m=ord_alpha(a), n=ord_alpha(p1).

The second-row theorem of note 08 gives `2n>=m`. Suppose for contradiction
that `n<m`. The term `(beta/16)*a^-3*p1^3` in (6) has valuation

    3n-3m < 0.                                                  (8)

It is the UNIQUE term of smallest valuation in (7):

* `a^-1*p1*p2` has valuation at least `n-m`, strictly greater than (8);
* if `T2!=0`, (E2) gives `ord(T2)=3m-2m/u`, so
  `a^-2*p1*T2` has valuation `n+m-2m/u`; subtracting (8) gives
  `4m-2m/u-2n>0` (also for u=1);
* if `R1!=0`, (E1) gives `ord(R1)=3m-m/u`; hence
  `a^-2*p2*R1` has valuation at least `m-m/u>=0`, and
  `a^-4*p1^2*R1` has valuation `2n-m-m/u`; subtracting (8) gives
  `2m-m/u-n>0`;
* q3 and `a*p3` are polynomial and therefore have nonnegative valuation.

Zero R1 or T2 only removes terms and cannot help cancellation. Because beta is
nonzero, the coefficient in (8) cannot disappear. Thus T3 would have a pole,
contradicting the polynomiality forced by (E3). Therefore

    ord_alpha(p1)>=ord_alpha(a)

at every root alpha, i.e.

    a divides p1.                                                (9)

This closes precisely the repeated-root escape left open in note 08 for the
(2,3) x-edge. It requires neither square-freeness nor a generic root and is
compatible with every first/second resonance zero stratum.

The hostile control from note 08, `a=(y^2+1)^2`, `p1=y^2+1`, has
`R1=T2=0`; (7) leaves the uncancelled pole
`(beta/16)*a^-3*p1^3=beta/(16*(y^2+1)^3)`. Hence its fourth highest native
x-row cannot vanish. The old three-row control is therefore falsified exactly
at the newly derived row, as required.

## 3. Scope

Equation (9) is a real literal divisibility theorem for the (2,3) edge and is
strong enough to remove the multiplicity gap in note 08. It is NOT by itself a
proof of full RNS: arbitrary coprime `(r,s)` remain, and the U2 BP theorem
requires a complete original-ring source-line shape, not one edge divisor.
The all-j mechanism generating (E3), including its finite-support limitation,
is recorded separately in note 10.
