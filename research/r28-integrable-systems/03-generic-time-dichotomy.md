# R28 packet 03 — generic Hamiltonian time versus vertical polar descent

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **JC2 OPEN**. This packet is a uniform structural reduction, not a proof of JC2. Companion scoped checker: `check_generic_time_dichotomy.py`.

## 0. Working packet

**TERMINAL CLAIM.** For a polynomial submersion `P in C[x,y]`, characterize the existence of a polynomial `Q` with `J(P,Q)=1` by data depending on `P` alone.

**ESTABLISHED.** Packet 02 classifies the obstruction to polynomial descent once a rational Hamiltonian time `R` with `J(P,R)=1` is already available: affine poles are vertical, and componentwise non-diagonal principal parts are exactly the torsion obstruction.

**FIRST GAP.** Packet 02 does not construct a rational time from `P`. The generic-fibre obstruction has to be separated from the vertical descent obstruction instead of silently assuming it away.

**FALSIFIER.** A nonsingular primitive polynomial can fail to admit any rational time. Section 4 gives an explicit example, so `P` being a submersion does not solve the first gap.

**FORBIDDEN INFERENCES.** Vanishing of summed residues does not imply diagonal componentwise polar data (packet 02). Vanishing of all residues of a rational differential does not in general imply exactness when the compact generic fibre has positive genus.

## 1. The canonical generic-fibre time form

Put

```text
B = C[x,y],
K = C(P),
L = C(x,y),
delta = J(P,-).
```

Assume that `P` is primitive and that the constant field of the generic-fibre derivation is exactly

```text
ker(delta : L -> L) = K.                              (1)
```

For a primitive polynomial this is the natural constant-field hypothesis; it is automatic whenever `K` is algebraically closed in `L`.

Because `trdeg_K L=1`, `Omega^1_{L/K}` is one-dimensional over `L`. Contraction with the nonzero `K`-derivation `delta` is therefore an `L`-linear isomorphism

```text
Omega^1_{L/K} -> L,
eta |-> eta(delta).
```

There is consequently a unique rational differential `eta_P` satisfying

```text
eta_P(delta)=1.                                       (2)
```

In the two standard charts,

```text
eta_P = - dx/P_y = dy/P_x                             (3)
```

inside `Omega^1_{L/K}`: indeed `delta x=-P_y`, `delta y=P_x`, while `dP=0` relatively.

This form depends only on `P`, not on a putative mate.

## 2. Exact equivalence for rational time

For every `R in L`,

```text
dR(delta)=delta R.
```

By the defining uniqueness (2),

```text
boxed:
  J(P,R)=1 for some R in L
  iff
  eta_P is exact in Omega^1_{L/K}, i.e. eta_P=dR.      (4)
```

Thus the first obstruction to a mate is the rational de-Rham class

```text
[eta_P] in Omega^1_{L/K}/dL.                          (5)
```

If (4) holds, any two rational times differ by an element of `ker delta=K`, so the rational-time class is unique modulo `C(P)`.

This is the missing first stage in packet 02.

## 3. Polynomial-mate dichotomy

Assume now that `P` is a polynomial submersion, so `P_x,P_y` never vanish simultaneously on `A^2`. Then `delta` is a nowhere-zero tangent field on every smooth affine fibre, and (3) shows that `eta_P` is regular on the affine generic fibre. Its poles on a smooth projective model of the generic fibre occur only at infinity.

If `[eta_P] != 0`, there is no rational time and hence no polynomial mate.

Suppose `[eta_P]=0` and choose one rational time `R`. Packet 02 shows that every affine pole of `R` lies on a vertical fibre `P=c`. For a fibre with irreducible components `C_1,...,C_n`, write the negative Laurent coefficient vector of `R` at order `j` as

```text
(a_{1,j},...,a_{n,j}).
```

Adding `rho(P) in C(P)` changes this vector by a diagonal vector. Therefore the collection of classes

```text
p_P(R) = ([a_{1,j},...,a_{n,j}] mod C(1,...,1))_{c,j} (6)
```

is independent of the chosen rational time. Call it the **vertical polar class** `p(P)`.

The two stages are then exact:

```text
boxed:
There exists Q in C[x,y] with J(P,Q)=1
iff
(i)  [eta_P]=0 in Omega^1_{L/K}/dL,
and
(ii) p(P)=0.                                          (7)
```

**Proof.** If `Q` exists, `eta_P=dQ`, so (i) holds, and `Q` has no affine poles, so (ii) holds. Conversely, let `R` be a rational time. If `p(P)=0`, then on each vertical fibre every polar coefficient is diagonal. Only finitely many fibres and pole orders occur. Choose `rho(P) in C(P)` with exactly those common principal parts. Then `R-rho(P)` has no affine pole. Since `C[x,y]` is a UFD, a rational function on `A^2` with no irreducible denominator divisor is polynomial. Hence

```text
Q=R-rho(P) in C[x,y],
J(P,Q)=1.
```

This proves (7).

The statement is `P`-only. It does not assume or use a second polynomial except in the forward implication.

## 4. Stage A is genuinely nontrivial even for a submersion

Take

```text
P = x + x^2 y^2,
z = xy.                                               (8)
```

Its gradient is

```text
P_x = 1+2xy^2,
P_y = 2x^2y.
```

If `P_y=0`, then either `x=0`, giving `P_x=1`, or `y=0`, again giving `P_x=1`. Hence `P` has no affine critical point.

Directly,

```text
delta z = J(P,xy)=x.                                  (9)
```

On the generic fibre `P=c`, relation (8) gives

```text
x=c-z^2,
L=C(c)(z),
delta z=c-z^2.                                       (10)
```

Therefore

```text
eta_P = dz/(c-z^2).                                   (11)
```

After the harmless quadratic constant extension adjoining `sqrt(c)`, (11) has simple poles at `z=+-sqrt(c)` with residues

```text
-1/(2 sqrt(c)),  +1/(2 sqrt(c)).                      (12)
```

An exact rational differential has zero residue at every place. Thus `eta_P` is not exact, so this polynomial submersion has **no rational Hamiltonian time at all**, and a fortiori no polynomial mate.

This is a hostile control against any argument claiming that nonsingularity or local straightening alone produces a rational slice.

## 5. The first P-only infinity filter

For a polynomial submersion, `eta_P` is regular on the affine generic fibre. Hence every residue obstruction to (4) lives at a place at infinity. In particular,

```text
boxed:
if Res_v(eta_P) != 0 for any generic-fibre place v at infinity,
then no polynomial Keller mate Q can exist.            (13)
```

This is only the first layer: when all residues vanish, positive-genus second-kind/de-Rham classes can still obstruct exactness. The correct continuation is therefore not another finite Keller-row identity. It is a Hermite/de-Rham reduction of `eta_P` on the compactified generic fibre:

1. compute its principal parts at every infinity place from the literal RNS chart;
2. test the residue coordinates first;
3. if they vanish, reduce the remaining second-kind class in `H^1_dR`;
4. only if the generic time class vanishes, invoke packet 02 and compute the vertical polar class.

This separates the two ways a `P` can fail to possess a mate and prevents the native-polar calculation from assuming the harder half of the problem.

## 6. Relation to the live residue programme

The project’s successful sector closures are residue/exactness arguments. Equation (13) gives a new `P`-only exactness target of the same structural type, but on the **generic fibre itself** rather than on a chosen finite Keller row. It passes the uniformity filter: `Res_v(eta_P)` depends on the actual branch expansion of `P`, not merely on the weight tuple.

It also survives the arbitrary-depth native saturation controls from R27. Those controls show that finitely many terminal Keller rows can be shadowed while the obstruction migrates elsewhere. The generic de-Rham class is global and is not determined by any fixed finite row depth.

## 7. Exact next calculation

Do **not** extend the local `q=3` row staircase before checking this invariant.

The next high-value calculation is:

```text
For the literal RNS compactification of a surviving source P,
compute Res_v(-dx/P_y) (equivalently Res_v(dy/P_x))
at every generic-fibre infinity place v.
```

Start with the terminal `(r,s)=(2,3)` immersed `g=1` survivor, because leakage has already been removed there. If one residue is forced nonzero, that entire survivor is excluded without constructing a mate. If all residues vanish identically, record that as a genuine negative control and move to the second-kind `H^1_dR` class rather than returning to weight-homogeneous row identities.

## 8. Scope

Established here at **AUTHOR-PROOF** scope:

- the canonical differential (2)-(3);
- rational-time equivalence (4);
- the two-stage polynomial-mate criterion (7), conditional only on the stated constant-field hypothesis used for uniqueness modulo `C(P)`;
- the explicit nonsingular no-rational-time control (8)-(12);
- the infinity residue necessary condition (13).

Not established: exactness of `eta_P` for an arbitrary RNS survivor, a formula for its RNS residues, vanishing/nonvanishing of its second-kind class, vanishing of the vertical polar class, a polynomial inverse, or a Keller counterexample.
