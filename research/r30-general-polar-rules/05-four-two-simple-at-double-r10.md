# R30 note 05 — `[4,2]` allocation `(0,1)` next Hensel coefficient

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED over
`F_32003` and `Q`; fresh Luna review pending.** JC2 remains **OPEN**.

Companion checker: `check_four_two_simple_at_double_r10.py`.

This note extends note 04 by one exact coefficient on the legal generic
branch. It records a characteristic-zero no-solution replay for the fixed
five-equation system, but that result remains scoped computation pending a
fresh Luna review and a cofactor-level audit. The finite-field unit ideal is a
separate computation over `F_32003`.

## Working scope

**FULL-SCOPE GOAL:** prove the unrestricted two-dimensional complex Jacobian
Conjecture or construct a genuine characteristic-zero polynomial Keller
nonautomorphism.

**ESTABLISHED FACTS:** note 04 gives the literal packet-13 family for the
`[4,2]` allocation in which `B` has a simple zero at the double root and is
nonzero at the fourfold root. Its exceptional divisor `H=0` is excluded by
the exact `q^15` elimination certificate. On `H!=0`, high contact requires
the four primitive equations `R6=R7=R8=R9=0` in `(a,q,u,x)`, with legal
factors

```text
q*u*(u+1)*H*L != 0,
H = q*u + 3*q + x + 1,
L = 2*x + 2*q + q*u + 4*a*u + 4*u + 4.
```

**FIRST OPEN STEP:** independently review the characteristic-zero replay and
its expanded input, then freeze or repair the result with an exact cofactor
certificate.

**FAILURE CRITERION:** treating a finite-field unit ideal as a
characteristic-zero unit ideal, treating a surviving finite-field point as a
complex survivor, or passing factored `z*h-1` to the installed msolve parser
would invalidate this note. The checker reports the field, tests the finite
unit ideal through `reduce(1,S[1])==0`, and expands the characteristic-zero
auxiliary equation before invoking msolve.

**KNOWN INVALID INFERENCES:** fixed-degree or fixed-characteristic
computations do not prove unrestricted JC2; a generic-dimension count does
not exclude a legal component; and clearing `H` is legal only on the already
separated `H!=0` branch.

## Literal smooth branch and the new coefficient

At the double root use `t=u-c` and normalize the root separation to one. The
literal local family from note 04 is

```text
A=t^2(t+1)^4,
B=b*t*(t-j),

C=C0+C1*t+C2*t^2+(-2*a^2+4*a-6)*t^3
  +(2*a-6)*t^4-2*t^5,

D=D0-b*t,

E=(-C1+C2*a+C2+a^4+4*a^3+2)
  +(-C2-2*a^3-2*a^2+2*a-2)*t
  +(3*a^2-2*a+1)*t^2+(-2*a+2)*t^3+t^4,

Psi=A+s*B+s^2*C+s^3*D+s^4*E,
F=Psi_t,
G=4*Psi-s*Psi_s.
```

Since `F_t(0,0)=2`, the critical branch `F(s,t(s))=0` is smooth. Exact
implicit composition gives

```text
g2=(4*C0-b^2*j^2)/2,
C0=b^2*j^2/4,

g3=(2*C1*b*j+4*D0+2*b^3*j^3+b^3*j^2)/4,
D0=-C1*b*j/2-b^3*j^2*(2*j+1)/4,
g4=0.
```

Put `q=b^2*j^2`, `u=1/j`, and `x=C1`. The note-04 transformation divides
the odd coefficients by the legal factor `b` and replaces `j` by `1/u`.
The coefficient of `C2` in the transformed `g5` is `H/(2*u)`, where

```text
H=q*u+3*q+x+1.
```

On `H!=0`, the exact solution is `C2=R0/(4H)` with

```text
R0=-8*a^3-2*a^2*q-8*a^2+4*a*q+8*a
   +2*q^2*u^3+24*q^2*u^2+78*q^2*u+73*q^2
   +4*q*u^2*x+4*q*u^2+36*q*u*x+12*q*u+60*q*x-6*q
   +2*u*x^2+4*u*x+12*x^2-8.
```

Extending the same exact implicit recursion through order ten and then
substituting `C2=R0/(4H)` gives the identity

```text
T10 = 3*R10/(512*H^4),
```

where `T10` is the transformed `g10` and `R10` is primitive in
`Q[a,q,u,x]`. The checker reconstructs this polynomial from the literal
source; it does not import its 1366-term expansion.

The exact fingerprint is

```text
R10: total degree 21,
      1366 terms,
      degrees (a,q,u,x)=(12,9,12,9),
      primitive content 1.
```

Thus every legal branch with contact through `g10` satisfies

```text
R6=R7=R8=R9=R10=0,
q*u*(u+1)*H*L != 0,
```

where note 04 gives `4*u*lambda/b=-L`. No division by `L` is used in forming
`R10`; `L!=0` is retained as the leakage legality condition.

## Characteristic-zero augmented-system replay

Introduce an auxiliary variable `z` and form the expanded equation

```text
z*(q*u*(u+1)*H*L)-1=0.
```

The companion checker expands this polynomial before writing the msolve input.
The expansion is required: the installed msolve parser mishandles the
factored form in this system and can report a spurious positive-dimensional
result. It then invokes msolve with characteristic `0` on

```text
R6=R7=R8=R9=R10=0,
z*h-1=0
```

and verifies the exact output

```text
[-1]:
```

According to msolve's output contract, this means that the augmented system
has no solution in the algebraic closure of `Q`. Equivalently, the displayed
fixed system has no point with `h!=0` over `Qbar`, subject to the exact replay
and its current CAS implementation. This is **EXACT-COMPUTATION-SCOPED**, not
`INDEPENDENT-PASS`: a fresh Luna review and a cofactor-level or second-engine
verification remain open.

## Exact finite-field saturation

Let

```text
I5=<R6,R7,R8,R9,R10> in F_32003[a,q,u,x],
h=q*u*(u+1)*H*L.
```

The companion checker invokes Singular's `sat_with_exp` and verifies the
result using the invariant unit-ideal test

```text
reduce(1,S[1]) == 0,
```

not by inspecting the number or printed shape of standard-basis generators.
The exact output is

```text
saturation exponent: 3,
reduce(1,S[1]): 0.
```

Therefore

```text
sat_h(I5)=(1) in F_32003[a,q,u,x].
```

This excludes every `F_32003` point on the displayed legal locus after the
`g10` condition. It is **EXACT-COMPUTATION-SCOPED over characteristic
32003** and is logically separate from the characteristic-zero replay above.

## Verification

Run:

```text
python3 research/r30-general-polar-rules/check_four_two_simple_at_double_r10.py
```

The checker first replays note 04, extends its literal Hensel graph to
`g10`, verifies the denominator and `R10` fingerprint, runs the exact
finite-field saturation, then runs the expanded characteristic-zero msolve
system. Expected final lines are:

```text
PASS R30 [4,2] (0,1) next Hensel coefficient
R10 fingerprint: total degree 21, 1366 terms, degrees (12,9,12,9)
F_32003 saturation: reduce(1,S[1])=0, exponent 3
Q characteristic-zero legal system: [-1]:
scope: fixed R6..R10 legal system only; fresh Luna review pending
```

No reconstruction or R28 Newton-edge/generic-time check is triggered by this
necessary-system replay; the result does not close the surrounding `[4,2]`
allocation or JC2.
