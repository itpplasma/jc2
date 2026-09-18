# R27 packet 10 — critical-free witness crosswalk against the q=3 submersion pivot

18 September 2026. **EXACT-COMPUTATION-SCOPED / LITERATURE-CROSSWALK.** JC2 remains OPEN. Companion checker: `check_critical_free_q3_crosswalk.py`.

Packet 09 pivots the live `q=3` leakage problem toward the mandatory Keller-component condition `(P_x,P_y)=C[x,y]`. That pivot must not silently revive the old, retired claim that RNS support plus nonvanishing gradient is restrictive by itself. The repository already has explicit Briançon / Artal–Cassou-Noguès–Luengo critical-point-free witnesses in the same outer support sectors.

This packet performs the missing exact crosswalk. The result is narrowly favorable to the new question: **all three banked critical-point-free witnesses miss the finite nonzero face-root hypothesis on which the R24/R27 q=3 leakage passport is built.** They therefore remain mandatory controls for any broad gradient argument, but they do not currently falsify the q=3 submersion-coupled target.

## 1. Witnesses and orientation

Use exactly the three polynomials already banked and checked in
`research/counterexample-target-20260910/literature/check_witnesses.py`:

1. Briançon's degree-10 polynomial
   ```text
   x^2(1+xy)^4 + 3x(1+xy)^3 + (3-8x/3)(1+xy)^2 - 4(1+xy) + y;
   ```
2. the degree-10 Artal–Cassou-Noguès–Luengo example;
3. their degree-16 example with no dead branch.

The earlier checker proves `(P_x,P_y)=(1)` for all three. Orient variables so `deg_x <= deg_y`, as the RNS convention does. Their rectangle data are

```text
Briancon:  (deg_x,deg_y)=(4,6),   (u,v;r)=(2,3;2),
ACL-10:    (deg_x,deg_y)=(4,6),   (u,v;r)=(2,3;2),
ACL-16:    (deg_x,deg_y)=(4,12),  (u,v;r)=(1,3;4).
```

The first two are therefore particularly hostile controls: they occupy the same `(u,v;r)=(2,3;2)` outer rectangle as the smallest R24 q=3 chart while having no affine critical point.

## 2. Exact terminal-face crosswalk

For an oriented witness use the R24 chart

```text
x=t z,
y=t^-2 z^-1,
```

and put `Delta=2v-u`. The relevant scaled face function is

```text
F=t^(r Delta) P(tz,t^-2 z^-1).
```

Direct exact expansion gives:

```text
Briancon: Delta=4,  r=2,  [t^0]F=z^-2,
ACL-10:   Delta=4,  r=2,  [t^0]F=z^-2,
ACL-16:   Delta=5,  r=4,  [t^0]F=z^-8.
```

Equivalently the leading torus factor is a pure Laurent monomial. It has no zero in `C*`.

The R24 leakage construction instead starts at a finite nonzero face root `alpha in C*`, translates it by

```text
z=alpha+t^Delta W,
```

and defines the derivative gcd / leakage class there. Since no such `alpha` exists for any of the three literature witnesses, none enters the q=3 leakage passport at this face.

This is a hypothesis check only. It does **not** say that critical-point-free RNS polynomials cannot have a finite nonzero face root, nor that another chart of these witnesses cannot carry interesting infinity data.

## 3. What this permits — and what it does not

The broad gradient route remains retired. Briançon and the ACL examples still prove that rectangle support, corner conditions, signed strips and even smooth irreducible fibres do not force a critical point.

The narrower question from packet 09 survives this known corpus:

> Does the additional **finite nonzero face-root q=3 leakage passport** force failure of submersion?

That implication is strictly stronger than the retired support-only claim. The known witnesses do not decide it because their relevant outer face is monomial on the torus.

The next falsification-first calculation is therefore well defined: search the literal q=3 native deformation space for a critical-point-free source **while preserving a nonzero finite face root and the `ell=0` or `ell=1` leakage data**. A single exact witness retires the submersion pivot and sends the source to R28's generic-time / vertical-polar test. Failure of a bounded search is not evidence of the universal implication; a proof must use the q=3 equations themselves.

## 4. Evidence

`check_critical_free_q3_crosswalk.py` reconstructs the three printed polynomials, rechecks the gradient unit ideal, recomputes their RNS orientation and the exact leading terminal Laurent coefficient. The three outputs are respectively `z^-2`, `z^-2`, `z^-8` and therefore have no finite nonzero root. The computation is scoped evidence, not an independent literature review and not a universal theorem.
