# R30 note 10 — smooth contact staircase and finite Hermite compatibility

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** The R30
generalization programme and JC2 remain **OPEN**. Companion checker:
`check_contact_staircase_hermite.py`.

This note isolates a finite, reusable mechanism on smooth double-root
branches and tests it against the completed smallest q=3 packet. It is a
contact-staircase lemma plus an explicit Hermite relation, not a closure of
any lower multiplicity profile.

## Frontier packet

**FULL-SCOPE GOAL:** prove unrestricted two-dimensional complex JC or produce
a genuine characteristic-zero polynomial Keller nonautomorphism.

**ESTABLISHED INPUT:** let

```text
Psi(s,v)=A(v)+sum_{j>=1} s^j C_j(v),
G=M*Psi-s*Psi_s,
```

and suppose `A'(alpha)=0`, `A''(alpha)!=0`. The smooth critical graph
`v=v(s)` through `alpha` is then unique. The fixed packet-13 q=3 source has
`M=4` and, at its double root, exactly this Hensel situation.

**FIRST GAP:** whether later native bands in a general RNS source supply the
jet data demanded simultaneously at all repeated roots. The lemma below
gives the affine first-value requirement and the exact finite compatibility
test, but does not construct those bands or prove a universal contact cap.

**FAILURE CRITERION:** a multiple root with `A''(alpha)=0`, a resonant index
`n=M`, an omitted native band, or a jet vector outside the chosen finite
Hermite evaluation space invalidates the smooth lemma's use. Such strata must
be split rather than divided away.

## 1. Smooth newest-band lemma

Let `v(s)=alpha+O(s)` solve `Psi_v=0`, and write

```text
phi(s)=Psi(s,v(s))=sum_n phi_n*s^n,
g(s)=G(s,v(s))=sum_n g_n*s^n.
```

Because `Psi_v=0` on the graph,

```text
g(s)=M*phi(s)-s*phi'(s),
g_n=(M-n)*phi_n.                                      (1)
```

Now add one newest native band `s^n R(v)` while leaving lower bands fixed.
The Hensel equation changes the graph only by `O(s^n)`. Since `A'(alpha)=0`,
the graph change contributes nothing to `phi_n` at order `n`; the new band
contributes exactly `R(alpha)`. Therefore

```text
delta(phi_n)=R(alpha),
delta(g_n)=(M-n)*R(alpha).                            (2)
```

This is an exact affine-linear pivot in the newest native value. It uses only
the unit `A''(alpha)` to obtain the graph and does not divide by the residual
leakage scalar. At `n=M`, the coefficient in (2) vanishes: this is the Euler
resonance and is a genuine rank drop, not a legal pivot.

For distinct smooth roots `alpha_i`, a degree-`d` newest band `R` gives the
vector equation

```text
g_{n,i}=r_{n,i}+(M-n)*R(alpha_i).                      (3)
```

The only compatibility conditions are the left-nullspace relations of the
ordinary evaluation matrix `(alpha_i^j)`, `0<=j<=d`. This is an exact linear
algebra statement, not a dimension count. For prescribed derivatives, replace
that matrix by its confluent Hermite evaluation matrix.

## 2. Explicit quadratic Hermite relation

For a common quadratic native band

```text
B(u)=beta0+beta1*u+beta2*u^2,
c=a+h,  h!=0,
```

the four data `B(a), B(c), B'(a), B'(c)` have one left-nullspace relation:

```text
2*(B(a)-B(c)) + h*(B'(a)+B'(c)) = 0.                (4)
```

Indeed, the coefficient matrix of these four functionals on
`(beta0,beta1,beta2)` has left-null vector `(2/h,-2/h,1,1)`. In particular,
if `B(a)=B(c)=0`, then `B'(a)+B'(c)=0`; the two simple-zero derivative jets
are not independent.

The position-honest `[3,2,1]` quadratic band from R29 is

```text
B(c+t)=m*t+b*t^2,
B(a)=h*(b*h-m),  B(c)=0,
B'(a)=m-2*b*h,    B'(c)=m.                          (5)
```

Substitution into (4) is an exact identity. On the shared allocation
`m=b*h`, the derivative data are `(-b*h,+b*h)`, as required. Thus this first
Hermite compatibility relation does not exclude the completed q=3 branch;
it records precisely which shared-band data would have to be coupled if later
contacts demanded both derivative jets.

## 3. Contact staircase in the completed q=3 smooth branch

At the `[3,2,1]` double root, the literal source has `M=4` and
`F_t(0,0)=-2*h^3*q`, with legal `h*q!=0`. The exact checker confirms the
newest-band pivots

```text
partial(g2)/partial(C0) = 2 = M-2,
partial(g3)/partial(d0) = 1 = M-3,
partial(g4)/partial(new E0) = 0 = M-4.               (6)
```

Here `C0` is the local value of the `s^2 C` band and `d0` differs from the
local value of `D` only by the fixed `b*c` term. Adding a genuinely new
constant band `s^5 R(v)` shifts `g5` by `-R(c)`, exactly as (2) predicts.
The packet-13 source stops at `s^4`, so after the forced `g2,g3` values and
the resonant `g4`, its `g5` is the first residual contact rather than a new
free native pivot. R29's `H5` split is a later rank/pivot analysis of that
residual; this note does not replace it.

## Scope and failure criterion

The lemma is proved for smooth critical graphs over characteristic zero. It
does not apply directly to the triple-root branches in the completed q=3
`[3,3]` or `[3,2,1]` local bundles, where `A''` vanishes. It also does not
show that a demanded vector of later contact residuals is nonzero: (4) can
vanish identically, as it does for the displayed quadratic allocation.

The next genuine compatibility target is therefore: derive the actual
`r_{n,i}` demanded by two or more smooth repeated-root branches in a source
cell containing at least two such roots, then apply the corresponding
confluent evaluation left-nullspace. The completed q=3 `[4,2]` and
`[3,2,1]` systems each have only one smooth double-root branch, so they
provide the pivot audit but not a two-branch obstruction.

No generic-dimension inference, finite-field inference, unrestricted JC2
conclusion, or promotion of the fixed q=3 closures is made.

## Verification

```text
python3 research/r30-general-polar-rules/check_contact_staircase_hermite.py
```

The checker reconstructs the literal `[3,2,1]` branch, verifies (6), adds
constant and polynomial test bands at orders 2--5, and checks the exact
quadratic Hermite left-nullspace relation (4)--(5).
