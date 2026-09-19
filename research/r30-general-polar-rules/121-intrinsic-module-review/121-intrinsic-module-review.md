# 121 — intrinsic module and cyclic bridge review

19 September 2026. Independent audit of frontier packets 01 and 04 against
the current native-pencil proof and review 109. This review does not edit
`PLAN.md`, the proof graph, route ledgers, or frozen records.

## Frozen inputs

Review base: `main@18ff90d63d3931336fb23a1eba8b5cb582051fb1`.

The packet and dependency hashes at that base are:

```text
e412c2aafffa4bb23083a72b16eaf9b4cca4abdaf8bd411a0cefbe5cf2cc7e52  frontier-cross-domain-20260919/01-intrinsic-time-module-and-fiber-torsion.md
704582bf606a97e2f3119fb48e268416ec477196d68980061d8fa14e0537b9b6  frontier-cross-domain-20260919/04-cyclic-bridge-and-component-principal-parts.md
c59af017039e6fd2c201f266514d3976c09385671ffa031f51b96bb75ae7f607  109-native-pencil-cutoff-review/109-native-pencil-cutoff-review.md
7f3150c983f21ff9d4144281afd4a7fc21e34a79b1b891c5da4c6c78620a72c4  native-mate-pencil-and-source-bridge-20260919.md
68f062d7190c07ba2c562905bdb8b90b920efbe531b9ba580ae0365253b084c514  native_mate_pencil.py
63fa8f2ac4c9dedac14da23718090b920efbe531b9ba580ae0365253b084c514  resonant-separable-and-global-cutoff-20260919.md
```

The worktree had unrelated uncommitted controller changes in `PLAN.md`,
`docs/proof-graph.yaml`, `docs/route-ledger.md`, and neighboring review
directories; none was used as evidence or modified here.

## VERDICT

**PASS**, conditional on the explicit hypotheses and on the reviewed 109
source-normal-form cutoff. No unsupported load-bearing implication remains in
the requested scope. The result is a scoped module theorem and a scoped cyclic
bridge, not a source-uniform JC2 statement.

## REVIEWED SCOPE

1. For a polynomial submersion (P), with (K=\mathbb C(P)) algebraically
   closed in (L=\mathbb C(x,y)), the identification
   (M_P=B/\delta B=H^1(\Omega^\bullet_{B/\mathbb C[P]})), the snake sequence,
   component-idempotent lifting, all (t^k)-layers, and the direct-limit
   principal-part module.
2. The all-h equality between the native target annihilator and
   (I_{\rm intr}(P)=\{h:h(P)\in\delta B\}), using the monic normal form and
   the (B_{\rm cut}=2d^2-d) cutoff accepted with scope in review 109.
3. The componentwise principal-part denominator formula, including diagonal
   gauge ambiguity, normality-based global pole removal, and the
   rational-time/all-irreducible-fiber boundary.
4. The transverse Koszul consequence and the nonintegral Kummer module as a
   non-closure control.

## FIRST BAD BRIDGE

**None within the reviewed scope.** The first implication that remains open is
upstream of these packets and is already recorded by review 109:

```text
minimal/RNS source -> the canonical source chart and actual coefficients
                    -> [e0] != 0 (or a legal descent in every I_P=(1) case).
```

The packets do not assert this implication. They also do not identify the
whole finite pencil cokernel with (M_P).

## EVIDENCE

### 1. Hypotheses and relative module

The hypotheses in packet 01 are sufficient. Since (\delta(P)=0), (\delta)
is a (K)-derivation. A nonzero derivation on the one-variable function field
(L/K) has constants algebraic over (K), so algebraic closedness gives
(\ker_L\delta=K). The intersection (K\cap B=\mathbb C[P]) is valid: if a
reduced fraction in (\mathbb C(P)) had a denominator root (c), its
denominator would have a pole along a component of the nonempty fiber (P=c).
Thus (\ker_B\delta=\mathbb C[P]). (The source bridge in the native note,
as repaired in review 109, supplies the same constant-field/geometric-integral
input from submersion when that bridge is invoked.)

The Bezout relation (aP_x+bP_y=1) makes

```text
eta = a dy - b dx,       eta(delta)=1,
Omega^1_(B/C[P]) = B eta,
d_(B/C[P]) f = delta(f) eta.
```

Hence (M_P) is exactly the relative (H^1), and the class represented by
`eta` is the coefficient class `[1]`. No claim that this class is nonzero is
made; for a Keller mate it is zero by definition.

### 2. Snake sequence and all finite torsion layers

Multiplication by (t^k=(P-c)^k) is injective on the domain (B), commutes
with (\delta), and gives the stated snake sequence

```text
0 -> ker(delta)/t^k ker(delta)
   -> ker(delta on B/t^k B)
   -> M_P[t^k] -> 0.
```

Because the fiber is smooth, its distinct irreducible components are disjoint
and `B/(t)` is their product. The tangent derivation is nowhere zero on each
component; a regular function killed by it is constant in characteristic zero.
Therefore the middle kernel at (k=1) is \(\mathbb C^{b_c}\), not merely a
one-dimensional space.

The component idempotents lift uniquely through the nilpotent ideal
`(t)/(t^k)`. For an idempotent (e),

```text
delta(e) = 2 e delta(e),       (1-2e)^2 = 1,
```

so every lift is delta-invariant. Subtracting the componentwise constant
residue and dividing by (t) is legal because (t) is a non-zero-divisor in
(B); induction gives

```text
ker(delta on B/t^k B) = direct_sum_i (R/(t^k)) e_(i,k).
```

The diagonal copy of `R/(t^k)` is the image of `ker(delta)=R`, yielding

```text
M_P[t^k] ~= (R/(t^k))^(b_c-1).
```

The inclusion from the (k)-layer to the ((k+1))-layer is represented by
`f mod t^k -> t f mod t^(k+1)`, since
`delta(t f)/t^(k+1)=delta(f)/t^k`. Compatible idempotents turn this into
multiplication by (t), and

```text
lim_k (R/(t^k), *t) ~= R[t^-1]/R,
    h mod t^k |-> h/t^k mod R.
```

Primary decomposition over (R=\mathbb C[z]) then gives the direct sum over
finite (c). This is the full (R)-torsion, with arbitrarily deep principal
parts when (b_c>1); it is not a finite Smith module and does not identify a
finite pencil cokernel with (M_P).

### 3. Exact replay of the new all-order identity

I ran a small exact rational replay for the requested new identity, using

```text
P=x+x^2*y = x*u,       u=1+x*y,       delta=J(P,-).
```

For (k=1,2,3,4), set

```text
e_k = u^k * sum(j=0..k-1, binomial(-k,j)*(x*y)^j).
```

Exact multivariate division verified, for every (k),

```text
e_k^2-e_k divisible by P^k,
e_k-1 divisible by x^k,
e_k divisible by u^k,
delta(e_k) divisible by P^k.
```

It also verified `e_(k+1)-e_k` divisible by `P^k`, hence the transition
compatibility, and `P*(e_(k+1)-e_k)` divisible by `P^(k+1)`, hence the stated
multiplication-by-(t) transition. The exact quotients for
`delta(e_k)/P^k` were respectively

```text
1, -6*y, 30*y^2, -140*y^3.
```

The same replay checked `delta(1/x)=1` and `delta(1+x*y)=P`. For the coordinate
control (P=x), (\delta=\partial_y), and coefficientwise integration makes
`delta(B)=B`, so (M_P=0). These controls test the idempotent/transition
identity, not arbitrary-source coverage.

### 4. All-(h) native bridge

The forward direction is exact: a vector (a\in R^n) with
`C_P a=h e0` reconstructs a normal polynomial (q(x,y,z)); setting (z=P)
and using (\delta(P)=0) gives `delta(q|_(z=P))=h(P)`.

For the converse, if `delta(q)=h(P)` and (h\ne0), monic division by
`f=(P-z)/a` gives `q_bar` of (y)-degree `<d`. Its constant (x,y) coefficient
`q_00(z)` is polynomial in (z). The element

```text
R0=(q_bar-q_00)/h in K[x,y]/(f)
```

has `delta(R0)=1` and zero constant normal coefficient. The reviewed cutoff
therefore bounds every nonconstant monomial by `i+j <= B_cut`; multiplying by
the scalar (h(z)) preserves this (x,y)-support and restores polynomial
(z)-coefficients. The resulting coefficient vector is in (R^n) and solves
`C_P a=h e0`. The (h=0) case is the zero target vector.

This proves equality of the two annihilator ideals and therefore the canonical
isomorphism of the **cyclic** modules (R[e_0]\cong R[1]). Review 109's
constant-field repair and source-normal-form hypotheses are genuinely needed;
this bridge does not extend beyond the cutoff's scope.

### 5. Principal parts and denominator formula

For a supplied rational time (R_0\in B\otimes_R K), regularity of
`dR0=eta` on the smooth generic affine fiber removes horizontal affine poles.
Only finitely many finite values (c) can support vertical affine poles. In the
(t=P-c)-adic completion, the highest negative coefficient of (R_0) is
delta-invariant modulo (t), hence constant on each smooth component. Subtracting
the corresponding scalar times the compatible idempotents and iterating gives
finite scalar principal parts `rho_(i,c)(t)`. Uniqueness is coefficientwise.

Changing (R_0) by (g(P)) adds one identical principal part to all components,
so only the tuple modulo its diagonal is intrinsic. If (m_c) is the largest
order among component differences, multiplication by (h(P)) removes all
componentwise poles modulo a common diagonal exactly when
`ord_(z-c)(h) >= m_c`.

Choosing the common negative parts and subtracting their finite partial-fraction
sum (g(P)) leaves a rational function regular at every height-one prime of
the normal ring (B=\mathbb C[x,y]), hence in (B). The reverse implication
is the same local valuation test. Therefore, whenever a rational time exists,

```text
I_intr = I_native = ( product_c (z-c)^(m_c) ).
```

If no rational time exists, both ideals are zero. The formula is componentwise
and retains repeated orders; fiber counts alone do not determine (m_c).

For `P=x+x^2*y`, (R_0=1/x=u/P) has principal-part vector `(1,0) P^-1`
modulo the diagonal, while `delta(u)=P`; thus (m_0=1) and the ideal is `(z)`.
The ideal conclusion uses both facts: `(z)` is contained in the annihilator,
while a polynomial time for `1` would force `1/x-q` to be a function of (P),
which cannot have a pole on only one of the two zero-fiber components. For
`P=x`, all fibers are irreducible and the polynomial time `y` gives ideal `(1)`.

### 6. Koszul and irreducible-fiber boundary

For a Keller pair, (D=J(-,Q)) commutes with (\delta), satisfies
`D(P)=1`, and descends to (M_P) with `[D,z]=1`. Since `dP,dQ` is a basis,
the polynomial de Rham complex is the two-derivation Koszul complex. Its
vertical (\delta)-cohomology is `C[P]` in degree zero and (M_P) in degree
one. The (D=d/dz) differential on `C[P]` has zero cokernel, while
`H^1_dR(A^2)=H^2_dR(A^2)=0`; the resulting two-row spectral sequence gives
both injectivity and surjectivity of `D:M_P->M_P`.

The Laurent Kummer module with
`D(z^n e)=(n+alpha)z^(n-1)e`, `alpha not in Z`, is a valid nonzero,
torsion-free, bijective-(D) control. It is not claimed to arise from a
polynomial Keller pair and correctly blocks the inference “bijective
connection implies (M_P=0).”

If every finite fiber is irreducible (under the standing submersion, hence
smoothness, hypothesis), the principal-part tuples are diagonal, so every
*existing* rational time descends to a polynomial mate after one (g(P)).
This does not produce a rational time, does not prove (P) is a coordinate,
and does not prove field degree one. Generic-fiber irreducibility alone is not
enough: exceptional reducible finite fibers are exactly where the vertical
torsion can live. No all-irreducible-fiber or Kaliman normalization is silently
transported back to an arbitrary RNS source.

## REPLACEMENT ARGUMENT

None needed. The exact replay above is a new behavioral check of the lift and
transition identity, not a replacement for the written theorem.

## CONDITIONAL SUFFIX THAT SURVIVES

Under the stated submersion/constant-field hypotheses and the reviewed cutoff:

- all finite (t^k)-torsion layers and their principal-part direct limit;
- the equality (I_{\rm native}=I_{\rm intr}) and cyclic-class isomorphism;
- the denominator formula for a supplied rational time;
- the all-irreducible-fiber rational-to-polynomial descent;
- the Koszul bijective-connection consequence and its Kummer non-closure control.

These conclusions do not supply the missing RNS-to-chart map, a rational time
for every source, nonzero `[e0]`, or degree-one descent.

## UNNECESSARY DEPENDENCIES

No RNS rectangle, canonical finite-power chart, mate-degree bound, finite
generation, or whole-cokernel presentation is used for the module theorem.
The cyclic bridge uses the source-normal-form cutoff but not a guessed mate
degree. The principal-part formula uses normality of `B` and componentwise
smooth-fiber data, not a finite Smith form. Literature leads in packet 01 do
not serve as premises for this review.

## NON-CLAIMS

- A nonzero torsion module, or (b_c>1), does not imply the distinguished
  class `[1]` is nonzero.
- The finite native cokernel is not (M_P), and its dimension does not force
  `[e0] != 0`.
- A rational mate is not automatically a polynomial mate unless the stated
  principal-part/irreducibility condition is available.
- A polynomial mate supplied by the cyclic class is not thereby a coordinate
  mate; no field-degree-one conclusion follows.
- The replay covers one source and four nilpotent orders, not arbitrary source
  coefficients or all RNS strata.

## REOPENING CONDITION

Reopen this review only if the native cutoff is changed or used outside the
polynomial-submersion/geometrically-integral generic-fiber scope, if the source
normal form is not preserved when reconstructing `q`, or if a proposed proof
identifies the full finite cokernel with (M_P). The unresolved project-level
target remains the review-109 first bad bridge from an arbitrary minimal/RNS
source to a nonzero cyclic target obstruction (or a legal (I_P=(1)) descent).
