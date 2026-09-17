# R25 terminal embedding obstruction and explicit nodal normalization defect

17 September 2026. **AUTHOR-PROOF.** Terminal verdict **OPEN**.

This note closes the current equalizer question in the strongest R24 sector in
the negative direction.  The polynomial approximate root `H_+` cannot belong
to the target algebra there.  Equivalently its doubled-source difference is a
nonzero class on the actual off-diagonal étale collision algebra.

The point is not another row identity.  If `H_+` descended to the target, its
terminal value would supply a polynomial parameter for the normalized target
curve.  The Abhyankar--Moh epimorphism theorem then contradicts the coprime
terminal degrees `1<r<s`.

## 1. Standing hypotheses

Retain the R24 strongest sector:

```text
H=x^u y^v,                 u=2d>0, v>u,
1<r<s,                     gcd(r,s)=1,
delta=2v-u,
x=t z,                     y=t^-2 z^-1,
C(z)=z^(d-v) f(z),
```

where `f` has maximal span, `alpha!=0` is a simple root of `f`, and the
selected `r` source branches share one complex prefix through order
`delta-1`.

Write that prefix as

```text
z=h(t)+t^delta W,          h(0)=alpha.
```

R24 constructs

```text
L=sum_(j>=0) d_j(z)t^j,    d_0=C,    L^r=F,
H_+(tz,t^-2/z)=sum_(j=0)^(delta+1) d_j(z)t^(j-delta),
```

with every `d_j`, `j<=delta+1`, Laurent polynomial and therefore regular at
the nonzero point `alpha`.  In the same terminal coordinate the original
Keller pair has

```text
P=A(W)+O(t),               Q=B(W)+O(t),
deg A=r,                   deg B=s,
C(A,B)=C(W).
```

The last field equality is the reviewed terminal target-orbit statement.  It
will not be used in the contradiction; only the degree statements are needed.

## 2. Conditional terminal trace of H_+

The following observation is the key.

### Lemma

If `H_+` belongs to `C[P,Q]`, then after the terminal substitution its
constant `t`-coefficient is

```text
h_0(W)=a+C'(alpha) W                                      (1)
```

for some `a in C`.  In particular it is affine of nonzero slope.

### Proof

Substitute `z=h(t)+t^delta W` into the exact R24 expression

```text
H_+=sum_(j=0)^(delta+1) t^(j-delta)d_j(z).                (2)
```

Every `d_j` in (2) is regular at `alpha`.  Taylor-expand it there.  A term
containing `W^m`, `m>=1`, contributed by row `j` carries at least the power

```text
t^(j-delta+m delta)=t^(j+(m-1)delta).                     (3)
```

Hence a `W`-dependent term can occur at order `t^0` only for `j=0,m=1`.
Its coefficient is

```text
d_0'(alpha)=C'(alpha)!=0,                                 (4)
```

because `alpha` is a simple nonzero face root.  Every other contribution to
the `t^0` coefficient is independent of `W`; collect it into `a`.

Without the target-membership hypothesis (2) may a priori contain negative
powers after terminal recentering.  Under the hypothesis, however,

```text
H_+=Theta(P,Q),             Theta in C[U,V],
```

and `P,Q in C[W][[t]]`, so the whole left side has no negative powers.  The
coefficient calculation above is therefore legitimate and gives (1). QED.

This use of target membership is deliberate: no extra unconditional
regularity of `H_+` at the terminal end is being smuggled in.

## 3. Target membership would make the terminal curve an embedded line

Assume for contradiction

```text
H_+ in C[P,Q].
```

Choose `Theta in C[U,V]` with `H_+=Theta(P,Q)`.  Taking the constant
`t`-coefficient in the terminal expansions gives, by the lemma,

```text
Theta(A(W),B(W))=a+cW,       c=C'(alpha)!=0.              (5)
```

Therefore

```text
W=c^-1(Theta(A,B)-a) in C[A,B],
```

and since `A,B` are already polynomials in `W`,

```text
C[A(W),B(W)]=C[W].                                      (6)
```

Equation (6) is exactly the epimorphism hypothesis for the polynomial
parametrization `W |-> (A(W),B(W))`.

In characteristic zero the Abhyankar--Moh epimorphism theorem says that for
nonconstant `A,B in C[W]` with `C[A,B]=C[W]`, one of their degrees divides
the other.  Here

```text
deg A=r,   deg B=s,   1<r<s,   gcd(r,s)=1,
```

so neither degree divides the other.  Contradiction.

Thus, in the whole standing R24 sector,

```text
H_+ notin C[P,Q].                                      (7)
```

The R25 Wang/flatness equalizer theorem then immediately sharpens this to

```text
H_+ notin C(P,Q),
Delta_H+ != 0 in B tensor_A B,
Delta_H+ != 0 in C_off
  = C[x1,y1,x2,y2]/(Delta_P,Delta_Q,D).                (8)
```

This closes the former primary equalizer question **negatively** at this
scope.  It does not close JC2: the surviving class must now be consumed
globally.

The degree theorem used here is the classical Abhyankar--Moh epimorphism
theorem already listed in `docs/literature.md`:
S. S. Abhyankar and T. T. Moh, *Embeddings of the line in the plane*,
J. reine angew. Math. 276 (1975), 148--166,
DOI `10.1515/crll.1975.276.148`.

## 4. The (r,s)=(2,3) survivor has an explicit conductor defect

The scoped quadratic-cubic terminal normalization from R24 can be written

```text
A=W^2,
B=beta W^3+bW=W(beta W^2+b),      beta*b!=0.             (9)
```

Put

```text
g(W)=beta W^2+b,
R0=C[A,B] subset C[W].                                  (10)
```

The two distinct nonzero roots `+omega,-omega` of `g` have the same target
value

```text
(A,B)=(-b/beta,0).
```

### Proposition

The conductor of `R0` in its normalization `C[W]` is exactly

```text
Cond(R0,C[W])=g(W) C[W].                                (11)
```

Moreover

```text
C[W]/R0
```

is one-dimensional, generated by the class of `W`.

### Proof

Every polynomial is an even polynomial plus `W` times an even polynomial.
Since `g=beta A+b` and `Wg=B`,

```text
g C[W] subset R0.
```

Conversely, let `f` lie in the conductor.  Then `f` and `Wf` both lie in
`R0`, so each takes equal values at the two normalization points
`+omega,-omega`.  Hence

```text
f(omega)=f(-omega),
omega f(omega)=-omega f(-omega).
```

Because `omega!=0`, both values vanish; therefore `g|f`.  This proves (11).

Even powers lie in `C[A]`.  The relation
`beta W^3+bW=B` reduces every higher odd power modulo `R0` to a scalar
multiple of `W`, so the quotient is spanned by `[W]`.  It is nonzero because
otherwise `C[A,B]=C[W]`, contradicting either the displayed node or the
epimorphism theorem. QED.

For the terminal value (1),

```text
h_0=a+cW,
```

the normalization defect is therefore explicit:

```text
[h_0]=c[W] !=0 in C[W]/R0,                              (12)
g(h_0-a)=cB in R0.                                      (13)
```

At the two preimages of the node its difference is

```text
h_0(omega)-h_0(-omega)=2c omega !=0.                    (14)
```

Thus the newly proved nonzero off-diagonal class is not an abstract
collision in this sector: its first terminal specialization is exactly the
one-dimensional nodal normalization defect, killed by the intrinsic conductor
factor `g`.

## 5. New live producer

The direct equalizer search is no longer the right next move in this sector.
The next load-bearing task is to transport (12)--(13), with all exact
coordinate changes accounted for, from the terminal normalization to the
same original Keller map used by `docs/conductor-companion-intersection.md`.

Concretely:

1. identify the target nonproper component containing this terminal branch and
   its normalization coordinate;
2. compare the intrinsic terminal conductor factor `g` with the corresponding
   factor of the full target conductor `H_i`;
3. compute the first nonzero valuation of the actual class `Delta_H+` on the
   off-diagonal component joining the two normalization points;
4. feed those values into the exact companion identity
   `h_j=H_i(psi_j)/psi_j'`;
5. test whether the resulting retained-source intersection data are globally
   compatible with the complete resolved map at infinity.

For `(2,3)` the identity (13) is the first exact datum to transport.  One
should not restart generic conductor theory or another terminal row
staircase.

## 6. Scope guards

- The conclusion is proved only under the complete strongest R24 hypotheses
  above.  It is not yet an arbitrary-RNS theorem.
- Abhyankar--Moh is used only after the hypothetical target membership has
  produced the genuine epimorphism (6).
- No local formal coordinate change is called a polynomial source
  automorphism.
- The nonzero collision class is not itself a Keller counterexample.
- No finiteness/properness of `C_off -> A^2` is inferred.
- The conductor calculation in Section 4 is a terminal normalization
  calculation; the missing step is its same-map global transport.

No polynomial inverse and no characteristic-zero polynomial Keller
counterexample is obtained here.  JC2 remains OPEN.
