# Luna Max review — terminal mate regularity and resonance

19 September 2026. **PASS WITH SCOPE.** This is an independent audit of the
author candidate and checker at the specified current main. It does not edit
`PLAN.md`, `docs/proof-graph.yaml`, or any authoritative status.

## Frozen packet

Reviewed base:

```text
b0942c1f39b4d01990c5f06533c17db54bb80149
```

Input hashes:

```text
a22c0e12c57a7117e83f5184a99a17efe0ae89f202aa24ad76303083da084070  terminal-mate-resonance-20260919.md
a7b560f7686077de91adb8591f4024ae6fc66915e069ded63824e9a1aeb0235d  check_terminal_mate_resonance.py
```

## Replay

```text
python3 research/r30-general-polar-rules/check_terminal_mate_resonance.py
PASS exact terminal mate resonance controls; author theorem review pending
```

The checker reports 570 weighted linear systems, 120 exact resonant
primitives, four coordinate-deformed controls, and three pole-order controls.
All canonical examples agree with the stated divisibility test.

## 1. No-pole regularity

Let `q=t^(-d)(q0(v)+O(t))`, with `d>0` and `q0` nonzero. Since `B` is a
power series and `B_v(0,v)` is nonzero, the coefficient of `t^(-d-1)` in

```text
B_t*q_v - B_v*q_t
```

is `d*B_v(0,v)*q0(v)`, up to the displayed sign convention. The `B_t*q_v`
term starts at order at least `-d`, so it cannot cancel this coefficient in
the domain `C[[v]]`. Hence a Laurent mate whose bracket is regular has no
negative t-power. This proves the lemma at its stated formal scope. It does
not promote the pullback of an arbitrary rational source mate to this ring;
the finite-power Laurent substitution must first be constructed.

## 2. First-integral subtraction

For `B0=v^r+lambda*t^b`, the homogeneous Hamiltonian kernel on
`C[t,v]` is `C[B0]`. The differential-form argument is valid: a homogeneous
kernel element `q_d` satisfies

```text
rb*B0*d(q_d)=d*q_d*d(B0),
```

so `q_d^(rb)/B0^d` has zero partial derivatives and is constant. `B0` is
squarefree because its two partial derivatives have no common nonconstant
factor; unique factorization then forces `rb|d` and
`q_d=c*B0^(d/(rb))`. This also covers reducible `B0`; no coprimality of `r`
and `b` is being smuggled in.

Subtracting `c*B^(d/(rb))`, rather than only its initial form, is the correct
repair: `J(B,B^m)=0` exactly, while its lowest weighted part removes `q_d`.
There are finitely many weighted pieces below
`W=r*(h-b+1)+b`, so the iteration is legitimate and preserves the complete
inhomogeneous equation.

## 3. Character projection and recurrence

At weight `W`, only the character `v`-degree congruent to `1 mod r` can map to
the invariant RHS `u(0,0)t^h`. With `n=h-b+1`, its possible monomials are

```text
t^(n-b*j)*v^(r*j+1),  0<=j<=floor(n/b).
```

The coefficient equations are

```text
lambda*b*c0 = u(0,0),
lambda*b*(r*j+1)c_j = r*(n-b*(j-1))*c_(j-1),
```

and the terminal uncancelled term is `r*(n-b*m)c_m`. Since all earlier
coefficients are nonzero, the last equation forces `n=b*m`, equivalently
`b | h+1`. If `n<0`, no weight-W monomial exists and the equation is
immediately impossible. The exact undeformed resonant primitives in the
checker confirm both the recurrence and its positive converse; the theorem
does not claim sufficiency for arbitrary higher deformations.

## 4. Original-source Jacobian exponent

For the canonical cluster coordinate

```text
x=t^b U,  y=t^(-a),
U=zeta*(1+t^(a*k)*v)^(1/a),
```

implicit differentiation of `U^a=1+t^(a*k)v` gives

```text
det d(x,y)/d(t,v)=t^(a*k+b-a-1)*U^(1-a).
```

The exponent is `a*(k-1)+b-1`, hence nonnegative for positive `a,b,k`.
For an original constant Jacobian `kappa`, the pulled-back bracket is the
resonance RHS with a unit constant term, so the no-pole lemma and divisibility
test apply. This calculation uses the actual source-coordinate determinant,
not the terminal chart determinant or a projective polar identity.

## 5. Canonical application and exact scope

The reviewed canonical-kernel proof supplies, on each root-of-unity cluster,

```text
B=v^r+lambda*zeta*t^b+t^(b+1)R(t,v),  lambda!=0,
```

so the theorem yields `b | (a*k+b-a)`, i.e. `b | a*(k-1)`. Under
`gcd(a,b)=1`, this is exactly `k == 1 (mod b)`. Therefore the claimed
no-polynomial-mate obstruction is valid for the literal primitive canonical
kernel when `b` does not divide `k-1`, independently of mate degree.

The examples `(3,2,2,2)` and `(2,3,2,2)` are correctly excluded; the
`(2,9,10,2)`, `(2,1,2,2)`, and `(1,1,2,2)` controls are resonant and are not
excluded. The cases `b=1` and `k=1` are correspondingly vacuous for this
criterion. The checker is a finite regression, not the universal proof.

## Verdict and first bad bridge

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: no-pole regularity; exact first-integral subtraction;
  character projection and terminal recurrence; original source Jacobian
  exponent; and application to the reviewed primitive canonical kernel.
FIRST BAD BRIDGE: applying the local canonical normal form to an arbitrary
  RNS/source or translated-prefix family has not been proved. The resonant
  sectors b|k-1 (including b=1 and k=1) remain open, as do global capacity
  and mate obstructions there.
CONDITIONAL SUFFIX: the nonresonant canonical families have no polynomial
  mate under the displayed hypotheses, independent of mate degree.
NON-CLAIMS: no arbitrary-source theorem, no translated-prefix theorem, no
  closure of resonant sectors, and no JC2 conclusion.
REOPENING CONDITION: prove the canonical semiquasihomogeneous terminal form
  and finite-power source pullback for the intended RNS sector, or supply a
  separate obstruction in the resonant cases.
```
