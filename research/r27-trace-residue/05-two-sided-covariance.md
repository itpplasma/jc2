# R27-A worker note — two-sided leading coefficients are coordinate-covariant

18 September 2026. **OPEN — worker derivation, no independent review.** Terminal verdict: **JC2 OPEN**.

Packet 00 proposed comparing the leading trace pole along a nonproper component twice: once from `P=c` fibres and once from `Q=d` fibres. This note isolates what part of that comparison is automatic before native RNS support is used.

The result is negative but useful: at a smooth point of a target component where both coordinate projections are noncritical, the two leading coefficients are related by the ordinary change of transverse coordinate. Therefore a mismatch cannot be obtained from branch geometry, target degree, or the trace identity alone. A load-bearing two-sided calculation must first express the two sides in **separate literal native P/Q row data**; its equality is then a coupled native-row condition, i.e. the same kind of information sought by R27-B.

## 1. Transverse-coordinate lemma

Let an irreducible target component `Gamma` be smooth near a generic point and write it in the two equivalent forms

```text
d=b(c),
c=a(d),
a(b(c))=c,
b'(c)!=0.
```

Use the two natural transverse coordinates

```text
z=d-b(c),
w=c-a(d).
```

Taylor expansion on a neighbourhood of `Gamma` gives

```text
a(b(c)+z)=c+z/b'(c)+O(z^2),
```

hence

```text
boxed:
w=-z/b'(c)+O(z^2),
z=-b'(c)w+O(w^2).                              (1)
```

Suppose a rational function `R(c,d)` has pole order `h>=1` along `Gamma` and in the `P`-fibre coordinate is

```text
R(c,d)=C_P(c) z^(-h)+O(z^(-h+1)).              (2)
```

Substitution of `(1)` gives its `Q`-fibre leading coefficient:

```text
boxed:
C_Q(b(c))=(-b'(c))^(-h) C_P(c),                (3)
```

where

```text
R(c,d)=C_Q(d) w^(-h)+O(w^(-h+1)).              (4)
```

For a simple pole,

```text
boxed:
C_P(c)=-b'(c) C_Q(b(c)).                       (5)
```

This is pure local algebra. It uses neither Keller nor RNS.

## 2. The same factor appears from one escaping branch

Take one normalized dicritical source place over `Gamma`, parameterized on `P=c` fibres by `sigma`, and suppose

```text
Q=b(c)+q_E(c) sigma^E+O(sigma^(E+1)),
q_E(c)!=0.                                     (6)
```

To describe the *same* place on a nearby `Q=d` fibre, solve for the source-family parameter `c` as

```text
c=a(d)+lambda_E(d) sigma^E+O(sigma^(E+1)).     (7)
```

Insert `(7)` into `(6)` and impose `Q=d`. Since `b(a(d))=d`, the coefficient of `sigma^E` gives

```text
b'(a(d)) lambda_E(d)+q_E(a(d))=0,
```

so

```text
boxed:
P-a(d)=-q_E(a(d))/b'(a(d)) sigma^E+... .       (8)
```

Thus the first transverse coefficient itself transforms by exactly the factor in `(1)`. For a pole of order `h`, its `h`-th power gives `(3)`.

Consequently the branchwise residue calculations on the two fibre systems cannot disagree once they describe the same source place and the same rational trace function. Any apparent discrepancy before native rows are imposed is a parametrization/bookkeeping discrepancy, not a new geometric obstruction.

## 3. Consequence for packet 00 Step 2

For

```text
R(c,d)=Tr(f)(c,d),
```

packet 00's two residue formulas compute the same rational function. At a smooth Chau component with both projections nonconstant, equation `(3)` is therefore the mandatory leading-coefficient relation.

This does **not** make a native-row comparison useless. It changes what would count as progress:

- computing `C_P` from literal rows of `P` and `C_Q` from literal rows of `Q`, then finding that the coupled RNS/Jacobian system cannot satisfy `(3)`, would be a genuine exclusion;
- deriving `(3)` again from free Puiseux coefficients, or observing that the two residue formulas have the same exponent, adds no restriction;
- target degree `(mr,ms)` alone cannot change `(3)`; it only controls the algebraic function `b(c)` and hence `b'(c)`.

So the two-sided lane and R27-B meet at the same load-bearing point: a **coupled native P/Q row relation with the inhomogeneous Keller endpoint retained**.

## 4. Compatibility with packet 04

Packet 04 constructs local symplectic data with arbitrary post-Liouville coefficient and arbitrary finite target function `b(c)`. Reparametrizing that same local model by `d` automatically produces `(8)`. Hence the local-freedom control survives the two-sided comparison: two-sided consistency alone does not remove its freedom.

The rational Kummer target curve `d^r=c^s` also satisfies `(3)` on every smooth affine chart where `b'(c)!=0`; no degree-ratio contradiction is created by changing fibre direction.

## 5. Exact next useful calculation

The R27-A worker target is therefore sharpened to one finite task:

```text
Compute C_P and C_Q for the first visible trace pole from the literal
RNS native rows on the same split cluster, translate them to a common
normalization of Gamma, and reduce

    C_P + b'(c)^h C_Q = 0

modulo the already-known coupled generating recurrence.
```

If the relation is an algebraic consequence of the existing recurrence, the two-sided sublane is retired. If a new remainder survives, that remainder — not the trace identity itself — is the candidate universal restriction.

No claim beyond this covariance reduction is made.
