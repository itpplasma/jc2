# The degree-99 fixture is non-Keller; its actual coframe and a polynomial control

22 September 2026. Author continuation of P1-CJ. **AUTHOR-PROOF, with an
explicit imported preprint premise; independent review required.** The
uniform exclusion below is an application of existing degree literature,
not a new unrestricted source obstruction.

## 1. Contract, pins, and the existing exclusion

Source checkout: `30808f8615ca57143d7bc2371072a64bf546c833`. The consumed
cluster-rank proof and its fresh review have Git blobs
`fb78838494c41cb587c115356e3b56e0f59a25de` and
`92b858e4ce2d30649f5d4b44e66e38bf8ec7c35f`, respectively. The literature
registry blob is `dbd4723bc9a3b849b583f43c12d10ce4f2502c2a`.

Let `X=Spec C[x,y]` be the literal retained plane in the reviewed common
cluster construction. Let `(P,Q)` be **any** of its simultaneous good
pencil pairs, at **any** admissible choice of the common and tail centers.
The reviewed construction supplies actual polynomials on this same `X`,
exact polar divisors `F_P,F_Q`, and

```
deg P = deg Q = 99,                 [C(x,y):C(P,Q)] = 16.       (1)
```

The degree in (1) is ordinary total polynomial degree. On the blowup-only
model the strict transform of the original infinity line has coefficient
99 in each *exact* polar divisor. Its generic valuation is the original
infinity-line valuation, namely `ord_infinity f=-deg f` for a polynomial.
Blowing up finitely many points does not change that generic valuation.
The later two contractions do not change `P,Q` on `X`; one can compute
their degrees before those contractions. Thus this is neither a projection
degree nor merely an upper bound or an assigned line-bundle coefficient.

The applicable import is Guccione--Guccione--Horruitiner--Valqui,
arXiv:2204.14178v1, **Theorem 2.1, printed page 2**. It states that a
counterexample pair must have maximum degree at least 125 or degree pair
`(72,108)` or `(108,72)`. The theorem itself has no additional displayed
normalization hypothesis, but the paper inherits conventions from earlier
articles. **Only its degree-floor consequence is used here:** a polynomial
noninvertible Keller pair in characteristic zero cannot have maximum
ordinary degree below 108. Its introduction explicitly presents this
lower-bound conclusion. This is already the repository's
`GGHV22-125`, `QUOTED-CHECKED` import. Primary reading here covered the
statement, definitions, and proof roadmap, including the separate treatment
of `(66,99)` in sections 4--5; it is **not** an independent reconstruction
of the complete census and coefficient proof.

Primary source: [GGHV, Theorem 2.1](https://arxiv.org/pdf/2204.14178v1#page=2).
No claim about one surviving configuration is substituted for this import,
and this note does not assert a raw, normalization-free degree-pair census.

There is no equal-degree loophole in this application. Section 3 gives the
legal target change `(P,Q) -> (P/alpha(P),Q/alpha(Q)-P/alpha(P))`, with
degrees 99 and at most 66. If a normalization also removes divisibility
between degrees, it does not increase either maximum: for a Keller pair
with `deg g=k deg f`, the leading homogeneous terms satisfy
`g_top=c f_top^k`, and replacing g by `g-c f^k` strictly lowers its degree.
This follows from vanishing of the highest homogeneous Jacobian and
homogeneity in characteristic zero. Repetition terminates by strict
descent of the degree sum. A degree-one component would already make the
pair an automorphism, so cannot occur for a degree-sixteen pair. These are
invertible polynomial target changes, preserving the ring `C[P,Q]`, its
finite normalization, the original plane, the Keller property and field
degree. Every normalized pair reached this way still has maximum at most
99. The only external mathematical premise remains the published
degree-floor theorem, not a conjectural normalization by this worker.

**Uniform fixture exclusion, relative to that import.** Every pair in (1)
has a nonzero, nonconstant Jacobian polynomial, and consequently has an
interior critical curve in the actual `X`.

Proof. Generic degree 16 makes the map dominant and generically finite.
In characteristic zero its two coordinate differentials are independent
over `C(x,y)`, so `J(P,Q)` is not identically zero. If it were a nonzero
constant, the generic degree 16 would make this a noninvertible Keller
pair. The imported degree floor excludes its maximum degree 99, also after
the displayed non-increasing legal normalization. Therefore `J(P,Q)` is
nonconstant. A nonzero nonunit of `C[x,y]` has a nonempty effective
principal divisor, which is the asserted interior critical divisor. QED.

This closes the fixture's Keller-realizability question conditional only
on the named external theorem in addition to the reviewed construction.
It neither excludes arbitrary higher-degree fixtures nor supplies an
intrinsic all-degree coframe theorem. The unqualified universal theorem
must not be attributed to this packet.

## 2. The actual coframe equation, including its interior divisor

Work on the common smooth blowup surface and use the actual rational form
`omega_0=dx wedge dy`. Write its divisor as `K_0=sum k_E E`; it is supported
on the boundary since `omega_0` trivializes the canonical bundle on `X`.
The augmented canonical labels satisfy `k_E=lambda_E-1`.

At a generic smooth point of a boundary component use actual coordinates
`(u,v)` with `E=(u=0)`. Define the actual Jacobian coefficient by
`dP wedge dQ=J(P,Q) omega_0`. If the pole orders are `m,n`, write

```
P=u^(-m) p(u,v),   Q=u^(-n) q(u,v),
omega_0=u^k epsilon(u,v) du wedge dv,       epsilon a unit.
```

The literal equation, with no replacement of the source, is

```
J(P,Q) = u^(-m-n-1-k) epsilon^(-1)
         * [(u p_u-m p) q_v-p_v(u q_u-n q)].                 (2)
```

Thus the Keller equation is the equality of functions

```
(u p_u-m p) q_v-p_v(u q_u-n q)
                 = kappa epsilon u^(m+n+lambda).             (3)
```

The prescribed labels are only the orders which (3) would require.
For example, on `v14` one has `m=n=0, lambda=5`, so (3) requires
`p_u q_v-p_v q_u=kappa epsilon u^5`. On `v12`, where `lambda=2`, it
requires order two.
At a P-section, `m=0,n=2,lambda=-2`, its right side is a unit.
These equalities retain the local functions and unit, not just their orders.

Globally the ramification divisor of the product morphism to `P1 x P1`
is the divisor of its differential determinant, hence

```
R_actual = K_0 + 2 F_P + 2 F_Q + div(J(P,Q)).                 (4)
```

Here `div(J)` is the divisor of the actual rational function on the
compactification, including its poles on the boundary and its effective
zero divisor inside `X`. Dropping that term is equivalent to imposing
the missing coframe condition; it does not follow from the numerical
effectivity of `K_0+2F_P+2F_Q`.

## 3. A small exact equation space for all marked clusters

Fix an admissible common cluster. The reviewed space
`W=H0(O(T))`, identified with polynomial functions by its boundary section,
has dimension eleven and contains 1. Choose a basis `1,f_1,...,f_10`.
Let `alpha` be the reviewed restriction functional on `C=v8`.
It vanishes on 1 and is nonzero on every good pencil generator.

Every normalized generator with `alpha(P)=1` determines its first tail
positions by `t_i=-beta_i(P)`. Its tangential derivative at that simple
zero is nonzero, so the actual second slope is uniquely determined by
`c_i=-partial_u P/partial_z P` in the reviewed section frame. Conversely
these are precisely the good tail data, up to adding a constant to the
generator. Two normalized generators give the required simultaneous
noncollision locus when `beta_i(P-Q)!=0` for every `i`.

Consequently the remaining equation can be written in the ten-dimensional
space `W/C`, without introducing arbitrary degree-99 forms:

```
beta: wedge^2(W/C) -> C[x,y],     f wedge g |-> J(f,g),
beta(p wedge q) = kappa*1,                    kappa!=0.        (5)
```

The domain of this linear map has dimension 45. Its input must be the
**same decomposable bivector** from the two chosen sections satisfying
the marked tail inequalities. Membership of 1 in the linear span of all
brackets does not solve (5). In Pluecker coordinates this means the
quadratic decomposability equations must be retained alongside the linear
coefficient equations and the open noncollision conditions.

There is also a useful universal cancellation within this fixture. Scale
`P,Q` so their alpha values agree and put `H=Q-P`. The reviewed fixed-part
calculation identifies `ker alpha=H0(O(V))` inside `W`, where the original
line coefficient of `V` is 66. Therefore

```
deg H<=66,           J(P,Q)=J(P,H),           deg J<=163.      (6)
```

This is a legal invertible linear target change, and it preserves the
actual source and field degree. It is not an assertion that every
specialization has `deg H=66`. Equations (2)--(6) remain useful exact
descriptions, but the imported theorem already proves (5) empty on the
admissible good locus. Another numerical solve of this fixed-degree
emptiness is not needed to establish that imported consequence.

## 4. Explicit polynomial control in the same family

Here is a compact specialization which exhibits the missed interior
divisor directly. It is additional mechanism evidence, not the uniform
proof in section 1.

Choose the two original infinity points to be the coordinate directions.
On the first arm choose the smooth centers so that, with

```
h=x*y^3-1,
```

the generic valuations of `(x,y,h)` are the first eight rows below. On
the second arm choose the successive finite jets to be zero. The complete
fourteen-component valuation table is

```
       v1  v2  v3  v4  v5  v6  v7  v8  v9 v10 v11 v12 v13 v14
ord x  -1  -1  -1  -2  -3  -3  -6  -9   0   1   2   3   5   8
ord y  -1   0   1   1   1   1   2   3  -1  -1  -1  -1  -2  -3
ord h  -4  -1   0   0   0   1   1   1  -3  -2  -1   0  -1  -1.
```

For the first arm, before the `v6` blowup use `y,h` as smooth coordinates
at `v5`, with `x=(1+h)/y^3`, and center `v6` at `(0,0)`. The prescribed
two node blowups add these valuations. At `v8` one may use
`h=s, y=s^3 t`, so `x=(1+s)/(s^9 t^3)`; its old nodes are `t=0,infinity`.
On the other arm `v9,v10,v11,v12` successively have
`x=t y^(-j)` for `j=0,1,2,3`; zero finite centers give the displayed
rows, and the two prescribed node blowups give `v13,v14`. Every center
used here is legal, including the smooth center at `v6` away from its nodes.

Before the eight `a_i` blowups, a basis for the common section space is 1
and the following eighteen polynomials:

```
x*y^b*h^c,       b=0,1,2;   c=6-3b,7-3b,8-3b;
x^2*y^b*h^c,     b=0,1,2;   c=15-3b,16-3b;
x^3*y^b*h^c,     b=0,1,2;   c=24-3b.                       (7)
```

The table proves that all have the required pole bounds. They are
linearly independent: their leading monomials in lexicographic order
with `y` first have distinct exponent pairs. Completeness follows either
from the exact addition certificate in the checker, giving `H1=0` and
`chi=19`, or from the following filtration and the reviewed dimension
after the eight point conditions.

Put `r_i=i+1` for `i=0,...,7`, and `R(t)=product_i(t-r_i)`.
For `n=1,...,9`, let

```
a_n=ceil(n/3),  b_n=3a_n-n,  M_n=x^a_n*y^b_n*h^(3n-3).
P=sum_(n=1)^9 [t^(9-n)]R(t) * M_n,
H=x*h^7,       Q=P+H.                                     (8)
```

Since `s^3 M_n=(1+s)^a_n t^(-n)`, the restriction of `s^3 P`
to `v8` is `R(t)/t^9`. Its eight simple zeros are exactly the chosen
`a_i` centers. The kernel of this leading restriction has dimension ten
and consists of 1 and the nine terms of (7) of pole order at most two
on `v8`. Thus the eight conditions leave exactly the required eleven
sections. All nonconstant terms are divisible by `x`.

The section `P` has nonzero alpha after these blowups. The difference
`H` has exact order minus two at `v8`, with nonzero leading coefficient
`t^(-3)` at every `r_i`. Therefore its beta value is nonzero on every
`a_i`: the first-tail positions of P and Q are distinct. The reviewed
simple-zero/jet construction gives legal second centers and both good
pencils. This verifies that (8) belongs to the actual simultaneous family,
not merely to a numerically similar polynomial model. It has generic
degree sixteen by the reviewed common-surface intersection calculation.

Both polynomials have degree 99: the `n=9` summand has nonzero coefficient
`R(0)=40320`, and every other term has smaller total degree. Direct
differentiation gives, with `z=xy^3`,

```
J(M_n,H)=x^a_n*y^(b_n-1)*h^(3n+3)
                 * ((9-n-3a_n)*z+b_n).                    (9)
```

When `b_n=0` the final factor is a multiple of `z`, so (9) is a polynomial;
no inverse of `y` is introduced into the actual source. Equations (8)--(9)
show `J(P,Q)` is divisible by `x*h^6`. The `n=9` term uniquely has the
highest degree, namely 126, and nonzero coefficient `-9 R(0)`.
The line `x=0` has multiplicity exactly one in the Jacobian, because
`(J/x)|_(x=0)=2y+36`. The curve `h=0`, isomorphic to `C*`, has multiplicity
exactly six: after dividing by `x*h^6`, its restriction is `7y`.

Thus this member supplies actual simultaneous polynomial pencils, the
exact numerical pole classes and generic degree sixteen, while its
interior critical divisor is visible. At this specialization every pair
of sections in W collapses the line `x=0`, since all are constant modulo
`(x)`; its Jacobian is therefore divisible by x. This last statement is
not extended to arbitrary common-center parameters.

## 5. Output and remaining mechanism

The fixture is excluded as a Keller source by an existing imported degree
theorem, with a short source application. The explicit control and (4)
identify the missing datum: the actual canonical determinant section and
its interior zero divisor. The boundary ramification vector cannot supply
that section or its absence of zeros.

No new all-degree implication, source coverage, independent review,
repository gate, Lean verification, commit or push is claimed. The
coordinator should retire this fixed fixture's open Keller-emptiness task
at the imported scope, and require a changed invariant or an uncovered
degree/source class before further coefficient computation here. An
intrinsic uniform proof across arbitrary common centers would still be
new, but is not necessary for this fixture's exclusion.
