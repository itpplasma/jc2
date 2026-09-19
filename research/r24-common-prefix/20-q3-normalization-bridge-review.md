# R27 bounded review — the q=3 diagonal normalization bridge

19 September 2026. **AUTHOR-PROOF / OPEN candidate; not promoted.** This
note audits the first missing dependency recorded in
`19-q3-smallest-polar-budget-luna-review.md`. It does not alter the graph,
PLAN, route ledger, or frozen-check registry.

## Scope and exact hypotheses

The statement below is only for a literal RNS source/target pair satisfying:

1. `P,Q in C[X,Y]`, `J(P,Q)=1`, with coprime positive RNS exponents
   `1<r<s`, and source/target rectangles in the common primitive signed
   `(1,2)` normal form.
2. The smallest passport is the even-`u`, maximal-span cell
   `(u,v;r)=(2,3;2)`. Thus the source rectangle is
   `[0,4] x [0,6]`, `Delta=2v-u=4`, and the northeast `P`-corner coefficient
   has already been scaled to one. The northeast `Q`-corner coefficient is a
   nonzero `beta`; it need not be fixed for the first version of the lemma.
3. In the toric chart

   ```text
   X=T*Z,             Y=T^(-2)*Z^(-1),
   T^8 P(T*Z,T^(-2)*Z^(-1)) = C(Z)^2 + O(T),
   C(Z)^2=Z^(-4)*(Z-alpha)^2,
   alpha in C*.
   ```

   This is the maximal-span simple finite-face-root hypothesis, not merely the
   existence of an arbitrary root in an unspecified face.
4. The `(q=3,ell=0,m=1)` terminal hypothesis is already available in the
   local chart `Z=alpha+T^4 W_alpha`: the first nonzero transverse row has
   scalar `lambda != 0`. No claim is made here that the RNS reduction proves
   items 3 or 4 for every source in the passport.

Item 4 only tracks the nonzero leakage scalar. The `A(W)` normalization uses
item 3 alone.

## Diagonal/source-target lemma

Let `a,b in C*`, put

```text
sigma = a^2*b,
mu = a^(-4)*b^(-6),
```

and define

```text
Ptilde(x,y) = mu*P(a*x,b*y),
Qtilde(x,y) = nu*Q(a*x,b*y).
```

If only the Jacobian normalization is required, take

```text
nu=(mu*a*b)^(-1)=a^3*b^5.
```

Then `J(Ptilde,Qtilde)=1`. The monomial rectangles are unchanged, the
`P`-corner remains one, and the `Q`-corner remains nonzero. If the `Q`-corner
`beta` must also be fixed, instead take `nu=a^(-2s)*b^(-3s)` and choose `a,b`
subject to

```text
a^2*b=alpha,
a^(4s+7)=alpha^(3s+5).                              (N)
```

Such an `a` exists over `C`, and then `b=alpha/a^2`. Indeed the second
equation is exactly the Jacobian condition
`a^(2s+3)*b^(3s+5)=1` after imposing the first. If the initial corner
coefficients were not normalized, nonzero target scalars put them in this
convention first.

Take now `sigma=alpha`. In the new toric chart

```text
x=t*z,              y=t^(-2)*z^(-1),
```

the old toric coordinates are

```text
T=t/(a*b),           Z=alpha*z.                      (1)
```

The transformed face is

```text
Ctilde(z)=sigma*C(sigma*z),
Ctilde(z)^2=z^(-4)*(z-1)^2.                           (2)
```

Thus the finite face root is literally `z=1`, not a formal relabeling of the
local `W`-coordinate. In the direct terminal chart `z=1+t^4 W`,

```text
t^(-8)*Ctilde(z)^2 = W^2/z^4,
```

so the zeroth terminal row is exactly `A(W)=W^2`. Before scaling, the same
calculation gives `A_alpha(W_alpha)=alpha^(-4)*W_alpha^2`. The coefficient in
(2) therefore comes from the original face and corner normalization; it is
not obtained by an unproved target reparametrization.

## Leakage scalar and reversibility

Use the old terminal coordinate `Z=alpha+T^4 W_alpha`. From (1), the new
coordinate `z=1+t^4 W` corresponds to

```text
W_alpha=alpha*(a*b)^4*W.                             (3)
```

Consequently, if the old direct terminal expansion has first scalar row
`lambda*T`, then the new one has

```text
lambdatilde=(mu/(a*b))*lambda
           =a^(-5)*b^(-7)*lambda.                    (4)
```

Hence `lambda != 0` is invariant. The map is invertible, preserves monomial
support and intersection multiplicities, and its inverse uses `a^(-1),b^(-1)`
together with the inverse target scalars. The normalized packet-13 coefficient
comparison is therefore reversible **provided** the source was already known
to satisfy the four hypotheses above.

## First remaining gap

This repairs only the asserted diagonal normalization implication:

```text
literal maximal-span face C(Z)^2=Z^(-4)*(Z-alpha)^2,
alpha != 0
    -> a legal chart with alpha=1 and A(W)=W^2.
```

Notes 01–03 and the RNS ledger do not, by themselves, certify that every
claimed `(q=3,ell=0,r=2)` passport source has exactly this maximal-span face,
normalized corner, and direct `m=1` row. They also use a general common prefix
`Z=h(T)+T^4 W` before the terminal scale; diagonal scaling changes its
coefficients but does not remove a nonconstant `h(T)-alpha`. Thus the stronger
implication

```text
every RNS passport source -> the literal packet-13 chart Z=1+t^4 W
```

remains **OPEN** until the RNS reduction supplies those hypotheses (or a
separate legal source/target operation removes the lower common prefix). The
27/30/24 polar calculation survives conditionally once this exact bridge,
`lambda != 0`, and the stated submersion/common-component hypotheses are
granted. No partition elimination or unrestricted q=3 conclusion follows.

## Verdict

**REPAIR WITH SCOPE / dependency closure OPEN.** The diagonal/source-target
calculation is an explicit legal lemma and removes the alpha/A ambiguity on
its exact RNS hypotheses. It is not evidence that those hypotheses hold for
all passport sources; that source-reduction statement is the first unresolved
bridge left for the coordinator.
