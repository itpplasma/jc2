# R25 — live `g=36` top-sheet source passports

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **OPEN**.

This note applies the source-degree machinery of notes 21--22 to the first genuinely admissible low-degree terminal packet from note 23,

```text
(u,v,e)=(8,28,47),
g=u+v=36,
(deg P,deg Q)=(72,108),
94 <= mu <= 98.
```

Unlike the old `g=9` packet, `(72,108)` is precisely the unique pair below max degree 125 not eliminated by the imported GGHV theorem.

## 1. Exact residual source-degree budget

The generic-line identity is

```text
108 = 6 + C_other + A_inf,                              (1.1)
```

where the selected cubic contributes `6`, every other affine boundary divisor contributes

```text
3 a_j f_j m_j
```

with positive integers `a_j,f_j,m_j`, and

```text
A_inf = sum_(Z->L_inf) a_Z f_Z >= mu+c_inf >= mu+1.    (1.2)
```

Therefore

```text
C_other <= 101-mu.                                      (1.3)
```

The selected cubic cannot be the whole affine branch locus, so `C_other>0`. Because every term of `C_other` is a positive multiple of three,

```text
mu=94: C_other in {3,6},
mu=95: C_other in {3,6},
mu=96: C_other = 3,
mu=97: C_other = 3,
mu=98: C_other = 3.                                    (1.4)
```

Thus the three top sheet degrees `mu=96,97,98` have exactly one non-selected affine boundary divisor `E_1->D_1`, and necessarily

```text
a_1=f_1=m_1=1,
deg D_1=3,
A_inf=99.                                               (1.5)
```

So the multiplier-one second nodal cubic geometry is forced for the live top three sheet degrees, not merely assumed as a stress test.

## 2. Infinity cycle budget for `mu=96,97,98`

Write

```text
c_inf = sum_(Z->L_inf) f_Z.
```

Since `A_inf=99`,

```text
99 >= mu+c_inf,
```

hence

```text
mu=96: 1 <= c_inf <= 3,
mu=97: 1 <= c_inf <= 2,
mu=98: c_inf = 1.                                      (2.1)
```

Whenever `c_inf=99-mu`, equality holds in the summed discrepancy inequality and therefore every infinity divisor satisfies termwise

```text
a_Z=e_Z+1.                                              (2.2)
```

This holds automatically for `(mu,c_inf)=(96,3),(97,2),(98,1)`.

## 3. The extremal `mu=98` infinity packet is unique

At `mu=98`, `c_inf=1`. Since

```text
sum e_Z f_Z=98,
sum f_Z=1,
```

there is exactly one divisor over generic target infinity and

```text
f_inf=1,
e_inf=98.
```

Equation (2.2) gives

```text
a_inf=99.
```

The Keller discrepancy identity

```text
k_inf-3a_inf=-2e_inf-1
```

then gives

```text
k_inf=100.
```

Thus

```text
boxed: (e_inf,f_inf,a_inf,k_inf)=(98,1,99,100).         (3.1)
```

Equivalently, the generic target-line-at-infinity inertia is a single `98`-cycle.

This is the first rigid generic-infinity passport in an actually admissible R25 degree sector.

## 4. The `mu=97` alternatives

Here `A_inf=99` and

```text
A_inf-mu=2.
```

Write the nonnegative slack

```text
s_Z=a_Z-e_Z-1.
```

Then

```text
2 = c_inf + sum s_Z f_Z.                                (4.1)
```

Hence exactly two structural possibilities exist:

1. `c_inf=1`: one divisor with

```text
(e,f,a,k)=(97,1,99,102),
```

so the inequality `a>=e+1` has total slack one.

2. `c_inf=2`: total slack is zero, so every divisor has `a=e+1`. Because `sum e_Z f_Z=97` is odd, the residue-degree pattern cannot be one divisor with `f=2`; there are two residue-degree-one divisors with

```text
e_1^inf+e_2^inf=97,
a_i=e_i^inf+1,
k_i=e_i^inf+2.                                         (4.2)
```

No further restriction is claimed here.

## 5. Affine correction parity at the top three degrees

For `mu=96,97,98`, there are exactly two affine boundary divisors, both mapping to cubics. The inherited global boundary identity is

```text
mu = 1 + M + B,
M = 47 + e_1,
```

so

```text
e_1+B = mu-48.                                          (5.1)
```

The selected generic inertia is a `47`-cycle and is even. Applying the sign character to the projective degree relation of the two cubics and the target line at infinity gives exactly as in note 22

```text
boxed: B+c_inf is odd.                                  (5.2)
```

For the extremal `mu=98` packet, `c_inf=1`, so

```text
B even,
e_1 even,
e_1+B=50,
2 <= e_1 <= 50.                                         (5.3)
```

Thus the live `mu=98` packet is reduced to the unique infinity divisor (3.1), one selected cubic of ramification `47`, one multiplier-one cubic with even ramification index `e_1`, and an even correction length `B=50-e_1`.

For `mu=97`, (5.1)--(5.2) give

```text
c_inf=1 -> B even, e_1 odd,
c_inf=2 -> B odd,  e_1 even,
e_1+B=49.                                               (5.4)
```

For `mu=96`,

```text
1<=c_inf<=3,
e_1+B=48,
B+c_inf odd.                                            (5.5)
```

## 6. What this does and does not close

The top of the actual `(72,108)` sector is now finite in the same sense that the old `g=9` packet was finite, but without violating the imported degree theorems.

In particular `mu=98` has the exact source-infinity valuation packet

```text
(98,1,99,100)
```

and exactly one non-selected affine multiplier-one cubic. Pair-only source blowup data are still insufficient: note 23 explicitly constructs abstract trees realizing the relevant discrepancy shapes. The next discriminator must therefore attach the map valuations

```text
nu_E(P), nu_E(Q)
```

and the actual RNS center/incidence data to (3.1) and (5.3).

The most direct next test is whether a single literal RNS resolution for `(u,v)=(8,28)` can simultaneously realize

```text
selected E_0: a_0=2, e_0=47, f_0=1, cubic D_0,
other    E_1: a_1=1, f_1=1, cubic D_1, e_1 even,
infinity Z:  (e,f,a,k)=(98,1,99,100),
correction:  B=50-e_1 even,
```

while satisfying the exact valuations of the same polynomials `P,Q` and all literal RNS support restrictions.

No contradiction and no counterexample is claimed yet. JC2 remains OPEN.
