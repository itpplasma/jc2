# R25 exact field-descent certificate on the doubled source

17 September 2026. **PROVED ALGEBRAIC REDUCTION.** Terminal verdict **OPEN**.

This note turns the new frontier `H_+ in C(P,Q)?` into an exact polynomial ideal-membership problem. It also isolates the precise missing global ingredient: every polynomial difference has a source-dependent divided-difference annihilator, but target-field descent requires an annihilator coming from the target algebra alone.

The reduction is elementary and does not assume JC2.

## 1. Setup

Let

```text
A = C[P,Q] subset B = C[x,y],
L = Frac(A)=C(P,Q),
K = Frac(B)=C(x,y),
```

for a polynomial Keller pair. Algebraic independence of `P,Q` and equality of transcendence degrees imply that `K/L` is a finite separable extension.

On the doubled source put

```text
R = C[x1,y1,x2,y2],
I = (P1-P2, Q1-Q2),
```

where `P1=P(x1,y1)`, `P2=P(x2,y2)`, and similarly for `Q`. Embed `A` into `R/I` through either target copy; they agree modulo `I`.

For `h in B`, write

```text
Delta_h = h(x1,y1)-h(x2,y2).                         (1)
```

## 2. Field-membership certificate

### Proposition

For every `h in B`, the following are equivalent:

```text
(i)   h in L=C(P,Q);

(ii)  there exists 0 != a(U,V) in C[U,V] such that
      a(P1,Q1) Delta_h in I;

(iii) Delta_h=0 after localizing R/I at A\{0}.
```

Equivalently,

```text
h in C(P,Q)
 iff
Ann_A([Delta_h] in R/I) != 0.                        (2)
```

### Proof

Localize `B` at the nonzero elements of `A`. Since `x,y` are algebraic over `L` and `B` is finitely generated, the domain

```text
B tensor_A L
```

is a finite algebraic domain over the field `L`; hence it is a field, necessarily `K`. Therefore

```text
(R/I) tensor_A L
  = (B tensor_A B) tensor_A L
  = K tensor_L K.                                   (3)
```

For the faithfully flat field extension `L subset K`, the standard equalizer sequence is exact:

```text
L -> K  =>  K tensor_L K,
```

where the two arrows send `h` to `h tensor 1` and `1 tensor h`. Consequently

```text
h in L
 iff h tensor 1 = 1 tensor h
 iff Delta_h=0 in K tensor_L K.                     (4)
```

Using (3), vanishing after localization is equivalent to the existence of one denominator `0!=a in A` killing the class of `Delta_h` in `R/I`. This is precisely (ii). QED.

No normality, conductor theorem, or approximate-root property is used in this proposition.

## 3. Immediate Wang upgrade for the R24 root

Take `h=H_+`, the R24 polynomial approximate root. Since `H_+ in B`, the proposition plus the verified Wang intersection theorem gives the exact chain

```text
Ann_A([Delta_H+]) != 0
  => H_+ in C(P,Q)
  => H_+ in C[P,Q].                                  (5)
```

Thus the new positive target is no longer the vague statement “show `H_+` descends.” It is:

```text
produce 0 != a(P,Q) that annihilates Delta_H+ modulo
(P1-P2,Q1-Q2).                                       (6)
```

A successful certificate can be checked by a finite polynomial identity

```text
a(P1,Q1)(H_+1-H_+2)
 = G(P1-P2)+K(Q1-Q2)                                (7)
```

for some `G,K in R`.

Conversely, if the annihilator in (2) is zero, then `H_+` is not target-field-valued and its nonzero class on the generic doubled source is an exact off-diagonal collision observable.

## 4. Universal source-dependent separator

There is an important negative control. Define polynomial divided differences by the sequential decompositions

```text
P1-P2 = A_P (x1-x2) + B_P (y1-y2),
Q1-Q2 = A_Q (x1-x2) + B_Q (y1-y2),                  (8)
```

where, for example,

```text
A_P = [P(x1,y1)-P(x2,y1)]/(x1-x2),
B_P = [P(x2,y1)-P(x2,y2)]/(y1-y2),                  (9)
```

and similarly for `Q`. These quotients are polynomials. Put

```text
D = A_P B_Q - A_Q B_P.                               (10)
```

The adjugate identity gives exactly

```text
D(x1-x2) =  B_Q(P1-P2) - B_P(Q1-Q2),
D(y1-y2) = -A_Q(P1-P2) + A_P(Q1-Q2).                (11)
```

Hence for **every** polynomial `h in B`, because `Delta_h` lies in `(x1-x2,y1-y2)`,

```text
D Delta_h in I.                                      (12)
```

On the diagonal,

```text
D|_(x1=x2,y1=y2) = J(P,Q)=kappa != 0.               (13)
```

Thus localizing at `D` isolates the diagonal component of the fibre product, while every genuine off-diagonal collision lies on `D=0`.

Equation (12) is not field descent: `D` depends on both source points and is generally not an element of the target algebra `A`. It explains why local étaleness and the inverse-function theorem cannot prove (6).

## 5. Sharpened frontier: source annihilator -> target annihilator

The field-descent problem is now the exact denominator-descent question

```text
known:   D * Delta_H+ = 0 mod I, with D source-dependent;
needed:  a(P,Q) * Delta_H+ = 0 mod I, with 0!=a in A. (14)
```

This is the point where the R24/RNS information must enter. The approximate-root construction should not be used to reprove (12), which is true for every polynomial. It must force the annihilator of the **specific** class `[Delta_H+]` to meet `A` nontrivially.

That formulation interfaces cleanly with the existing conductor/companion packet. Rather than asserting a generic conductor contradiction, compute the cyclic `A`-module generated by `[Delta_H+]` in `R/I` and attack

```text
Ann_A([Delta_H+]).                                   (15)
```

If it is nonzero, Wang legalizes `H_+`. If it is zero, the same cyclic module records a genuine generic collision observable and supplies a precise negative branch.

## 6. Concrete tactics

1. Expand `Delta_H+` using the explicit R24 coefficient/support formula, not an abstract new variable.
2. Reduce it modulo `(P1-P2,Q1-Q2)` while retaining the RNS rectangles on both source copies.
3. Use (11) only to eliminate diagonal factors; do not count powers of `D` as target denominators.
4. Compute resultants/norms of the cyclic class over one target coordinate to search for a nonzero element of `Ann_A`.
5. Reuse the proved tiny elimination lemma from `docs/conductor-companion-intersection.md`: once a nonzero target annihilator ideal is obtained, it contains a nonzero polynomial in `P` alone. Do not use that lemma before nonzero target annihilation is established.
6. Symmetrically, if exact computation or valuation analysis shows `Ann_A=0` in a surviving RNS stratum, retain the resulting nonzero generic collision class as counterexample-side data.

## 7. Scope

This note proves the equivalence (2) and the universal separator identities (11)-(13). It does **not** prove `Ann_A([Delta_H+]) != 0`, and therefore does not yet prove `H_+ in C(P,Q)` or JC2.

The immediate mathematical target is now finite and explicit: turn the source-dependent annihilator `D` into a nonzero target-dependent annihilator for the one specific R24 approximate-root difference.