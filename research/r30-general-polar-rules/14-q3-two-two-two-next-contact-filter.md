# R30 note 14 — q=3 `[2,2,2]` next-contact filter through the Euler resonance

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** The q=3
lower multiplicity-two frontier and JC2 remain **OPEN**. Companion checker:
`check_q3_two-two-two_next_contacts.py`.

This note continues note 13 on the literal packet-13 `[2,2,2]` support. It
derives the first nonresonant coefficients after the `g1` split, retains the
root-separation and residual divisors, and gives a finite contact cap for the
`B0=0` stratum. The nonzero-quadratic strata are reduced to their exact
simple/double-zero pivots; the first later coefficient `g5` is not claimed.

## 1. Position-honest literal packet

Let

```text
W=(u-a)(u-c)(u-d),       A0=W^2,
B0=b0+b1*u+b2*u^2,
C0=c0+c1*u+c2*u^2-2*a4*u^3-2*a5*u^4-2*u^5,
D0=d0-b2*u,
E0=u^4+a5*u^3+a4*u^2-(c2+a3)*u-(c1+a2),
Psi=A0+s*B0+s^2*C0+s^3*D0+s^4*E0,
G=4*Psi-s*Psi_s.                                   (1)
```

Here `a5,a4,a3,a2` are the coefficients of the actual factored `A0`; no
translation of the packet is made. The legal root-separation divisor is

```text
Delta=(a-c)*(a-d)*(c-d) != 0,                       (2)
```

and the packet residual scalar is `lambda=b1+d0 != 0`. At a root `alpha` of
`W`, write

```text
W(alpha+x)=w*x+z*x^2+x^3,
B0(alpha+x)=p+q*x+r*x^2,
C0(alpha+x)=C0a+C1a*x+...,
D0(alpha+x)=D0a+... .                               (3)
```

The only Hensel denominator below is `w=W'(alpha)`, a unit on (2). In
particular, `lambda`, `q`, and `r` are not divided out.

## 2. Exact contacts through the resonance

Solving `F=Psi_u=0` for the smooth critical graph and using
`G=4*Psi-s*Psi_s` gives

```text
g1 = 3*p,
g2 = 2*(C0a-q^2/(4*w^2)),
g3 = D0a-q*C1a/(2*w^2)+r*q^2/(4*w^4)-z*q^3/(4*w^5),
g4 = 0.                                             (4)
```

The coefficient `g4=0` is the Euler resonance, not a missing pivot. Define

```text
J2=C0a-q^2/(4*w^2),
J3=D0a-q*C1a/(2*w^2)+r*q^2/(4*w^4)-z*q^3/(4*w^5).  (5)
```

Then the exact local filter is:

```text
p!=0                 => I_alpha=1;
p=0, J2!=0           => I_alpha=2;
p=0, J2=0, J3!=0     => I_alpha=3;
p=0, J2=J3=0         => g4=0; g5 is the first unresolved contact.
                                                               (6)
```

If `B0` has a simple zero at `alpha`, then `q!=0`; if it has a double zero,
then `q=0` and `r!=0`. Formula (4) remains valid on both strata, so the
double-zero case is a genuine pivot rank drop rather than a divisor to remove.
The `g2` and `g3` pivots have coefficients `2` and `1` in `C0a` and `D0a`,
respectively; the `s^4 E0` value has coefficient zero because of the
resonance.

## 3. Exhaustive first-band strata and the `B0=0` cap

For a nonzero quadratic `B0`, its zeros among three distinct roots have only
the following patterns:

```text
no root; one simple root; two simple roots; one double root.               (7)
```

There cannot be three roots: the value-Vandermonde determinant is `Delta`.
Thus at least one branch has `p!=0` and contributes exactly one unit. At each
zero branch, (6) gives the next exact tests `J2` and `J3`; if both vanish, the
problem starts at the nonresonant `g5` coefficient. No assertion about that
later coefficient is made here.

The zero-band stratum is stronger. If `B0=0`, then `b0=b1=b2=0`, so

```text
D0=d0,       lambda=d0 != 0.                         (8)
```

At every root, (4) reduces to

```text
g2=2*C0a,    g3=d0=lambda.                            (9)
```

Consequently each of the three smooth branches has `I_alpha<=3`: it stops at
`g2` when `C0a!=0`, and at `g3=lambda` when `C0a=0`. Therefore the literal
`B0=0` stratum satisfies the finite bound

```text
sum_{alpha in {a,c,d}} I_alpha <= 9.                  (10)
```

This is below the q=3 opposite-infinity requirement `24`, but it is only a
closure of this `B0=0` local stratum; it is not a `[2,2,2]` closure.

## Scope and open remainder

The checker reconstructs the literal packet band shapes, verifies (4), the
root-separation unit, the exhaustive quadratic zero patterns, and the bound
(10) over characteristic-zero rational functions. It does not divide by
`lambda`, a simple-zero derivative, or a quadratic leading coefficient.

The nonzero `B0` strata remain open after `J2=J3=0` because `g4` is resonant
and the `g5` coefficient has not been reduced or saturated. No total
`[2,2,2]` polar-budget closure, other multiplicity-two partition closure,
finite-field inference, generic-dimension inference, unrestricted Hermite
theorem, or JC2 conclusion is claimed.

## Verification

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_next_contacts.py
```
