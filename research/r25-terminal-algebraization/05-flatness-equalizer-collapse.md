# R25 flatness collapses field descent to exact doubled-source ideal membership

17 September 2026. **PROVED ALGEBRAIC/LITERATURE REDUCTION.** Terminal verdict **OPEN**.

The preceding field-descent certificate can be sharpened using a theorem already verified in the same primary literature: under the Jacobian hypothesis, `B=C[x,y]` is flat over `A=C[P,Q]`.

This removes an entire apparent layer of the R25 frontier. There is no need to search for a mysterious nonzero target denominator annihilating `Delta_H+`: flatness cancels every such denominator. For a polynomial `h`, target-field membership, target-ring membership, and exact doubled-source difference-ideal membership are equivalent.

## 1. Flatness input

Miyanishi–Robbiano–Wang, *Proc. Amer. Math. Soc.* **109** (1990), 327–330, proves that for a polynomial Jacobian map the polynomial source ring is flat over the target polynomial ring. Over `C`, set

```text
A=C[P,Q],
B=C[x,y].
```

Thus `B` is a flat `A`-module. Consequently

```text
M := B tensor_A B                                  (1)
```

is also flat over `A`: the tensor product of two flat `A`-modules is flat. Since `A` is a domain, `M` is therefore `A`-torsion-free.

## 2. Target denominators cancel

Retain the doubled-source notation

```text
I=(P1-P2,Q1-Q2),
M = C[x1,y1,x2,y2]/I,
Delta_h=h1-h2.
```

Suppose for some `0!=a in A`

```text
a Delta_h = 0 in M.                                (2)
```

Because `M` is `A`-torsion-free,

```text
Delta_h=0 in M.                                     (3)
```

Therefore the denominator certificate in `04-field-descent-certificate.md` is equivalent, for Keller pairs, to denominator-free ideal membership:

```text
exists 0!=a(P,Q): a(P1,Q1) Delta_h in I
iff
Delta_h in I.                                       (4)
```

This is stronger tactically than merely knowing that the annihilator, if nonzero, contains a polynomial in one target coordinate.

## 3. Exact equalizer theorem for polynomial h

### Theorem

For every `h in B=C[x,y]` under the Keller hypothesis, the following are equivalent:

```text
(i)   h in C(P,Q);
(ii)  h in C[P,Q];
(iii) h1-h2 in (P1-P2,Q1-Q2).                       (5)
```

### Proof

`(ii) => (iii)` is immediate from substituting the same target values in both source copies.

`(iii) => (i)`: localize the doubled-source quotient at `A\{0}`. As proved in the preceding packet this identifies it with `K tensor_L K`, where `K=C(x,y)` and `L=C(P,Q)`. Condition (iii) says `h tensor 1=1 tensor h`; faithful-flat descent for the field extension `L subset K` gives `h in L`.

`(i) => (ii)` is exactly the verified Wang intersection consequence

```text
C[x,y] intersect C(P,Q)=C[P,Q].                     (6)
```

Alternatively, `(i)` first gives a target-denominator certificate by `04-field-descent-certificate.md`; flatness cancels the denominator by (4), yielding (iii), and Wang then yields (ii). QED.

## 4. R24 approximate-root frontier after the collapse

For `h=H_+`, the R24 polynomial approximate root, the entire legal-algebraization question is now exactly

```text
H_+1-H_+2
   ?in
(P1-P2,Q1-Q2).                                      (7)
```

No saturation by target polynomials is required. No target denominator can rescue a failed membership test.

A positive answer has an exact finite certificate

```text
H_+1-H_+2
 = G(P1-P2)+K(Q1-Q2)                                (8)
```

with `G,K` polynomials in the four source variables. It immediately proves

```text
H_+ in C[P,Q].                                      (9)
```

A negative answer proves simultaneously

```text
H_+ notin C(P,Q)
and
H_+ notin C[P,Q].                                   (10)
```

Thus there is no ambiguous intermediate “field but not ring” branch for a polynomial `H_+` in a Keller pair.

## 5. Interaction with the universal divided-difference separator

The source-dependent determinant `D` from `04-field-descent-certificate.md` still satisfies

```text
D Delta_H+ in I.                                    (11)
```

There is no contradiction with torsion-freeness because `D` is not an element of the target ring `A`; it is a polynomial on the doubled source. This distinction is now the exact heart of the problem:

```text
source-pair annihilation by D        [automatic]
versus
Delta_H+ in I itself                 [terminal algebraization target].
```

The conductor programme should therefore be used only to attack (7) or to exploit its failure, not to search for target torsion that flatness forbids.

## 6. Concrete next computation

The primary producer is now the unsaturated ideal-membership problem (7). Use the literal RNS form on both source copies and reduce `Delta_H+` modulo the two target differences.

Three acceptable outcomes:

1. **Exact membership:** construct `G,K` in (8), then write `H_+=Theta(P,Q)` and prove a strict minimal-degree descent from `P-H_+^r`.
2. **Exact nonmembership in a universal RNS stratum:** retain the nonzero generic doubled-source class as a collision observable and combine its valuations with the existing conductor/companion identities.
3. **Constructive survivor:** solve the resulting off-diagonal polynomial system to an exact Keller pair and certify noninvertibility.

Do not search for a nonzero target annihilator: if one exists, flatness already forces (7).

## 7. Scope

This note genuinely closes the denominator/annihilator subproblem. It does not decide (7), so JC2 remains open. The mathematical frontier is now smaller: exact equalizer ideal membership of one explicitly constructed polynomial approximate root.