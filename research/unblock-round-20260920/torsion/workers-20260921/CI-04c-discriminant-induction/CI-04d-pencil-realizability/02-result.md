# Degree-99 pencil reduction and the missing point data

22 September 2026. Astra author continuation of CI-04c. **AUTHOR-PROOF;
independent review requested.** This note neither promotes a theorem nor
decides whether the CI-04c surface supports a Keller pair.

The numerical fixture reduces to a concrete problem about polynomial
sections, but its operation ledger does not specify the points needed to
decide that problem. Each prospective pencil has degree 99 and 37 assigned
base points. The union of their essential clusters has 53 points, of which
47 are unspecified smooth-point choices. A common larger divisor has at
least 11 sections; this does not imply either required pencil exists.

## Contract and frozen sources

Mode: DISCOVER, followed by the task's missing-input stop. Consumer:
PLAN P1-CJ, the passage from the reviewed CI-04c counterconfiguration to
simultaneous polynomial pencils on its retained affine plane. The new
information is the actual line-bundle class in a plane blowup basis and
the point-evaluation problem for its sections. No further lattice search
is proposed.

Source checkout at the calculation freeze:
`3f060a81a4eadb91e20a4116449de1c3ff110eb4`. The CI-04c files used have these
Git blobs:

```text
build_counterconfiguration.py                        c7d718c6e80fd565a33f163bbac45cc583c4f6c6
verify_counterconfiguration.py                       1d1875de04e0dbbfb66a5323f94a552ce78d3211
review-luna-20260922/independent_oracle.py             9f6b415add9f6ce0849055a1200d82b88d893583
review-luna-20260922/review.md                        889f3219f491879888c7c458e194a5c4fbb29e25
```

The earlier review establishes the boundary construction and its integer
table, not polynomial-pencil realizability. Its structural CI-04b
dependencies are used only at that scope. This continuation does not reopen
the reviewed smooth one-prime R1 exclusion.

Write `F_P=A` and `F_Q=B_Q` for the two CI-04c effective boundary divisors.
These symbols do not denote the finite normalization ring. In an actual
Keller application the latter would remain the integral closure of
`R=C[P,Q]` in `Frac(C[x,y])`; no such pair or ring inclusion is constructed
here.

## 1. Undoing the contractions

Temporarily retain `v1` and `v9`, instead of performing the two blowdowns
in the operation ledger. Every later blowup is away from these two curves
and their contraction point: the later centres lie on the `v5--v8` chain
or the eight `a_i` branches. They therefore lift unchanged. We obtain a
surface `Zhat` made by 141 boundary blowups of `P^2`, with a birational
morphism `q:Zhat -> Z` contracting first `v1`, then `v9`. Both maps preserve
the specified open `A^2`.

On `Zhat`, the retained chain is

```text
v2 -- v1 -- v9 -- v10,       v1^2=-1,  v9^2=-2.
```

For either divisor the coefficients on `v2,v10` are `27,45`. If the
coefficients of its pullback on `v1,v9` are `u,v`, zero intersection with
the contracted curves gives

```text
-u + v + 27 = 0,       u - 2v + 45 = 0.
```

Hence `u=99`, `v=72`. All other coefficients are unchanged. This computes
the actual Cartier pullback, not an arbitrary completion of a numerical
vector.

Let `H` be the total pullback of the line class and let `E_j^*` denote
the total transform of the exceptional divisor created at point `j`.
These form the standard diagonal basis on `Zhat`, with `H^2=1`,
`(E_j^*)^2=-1` and all mixed pairings zero. If a boundary blowup creates
`j` on parent components `a` (and possibly `b`), its base multiplicity is

```text
beta_j = d_a - d_j                  at a smooth boundary point,
beta_j = d_a + d_b - d_j            at a boundary node,
```

where `d` is the pulled-back boundary coefficient. This follows directly
by writing the strict transform of each parent as its pullback minus the
new exceptional divisor. Consequently

```text
q^* F_P = 99 H - sum beta_P,j E_j^*,
q^* F_Q = 99 H - sum beta_Q,j E_j^*.
```

The nonzero multiplicities shared by both classes are:

| Point created | `v2` | `v3` | `v4` | `v5` | `v6` | `v7` | `v8` | `v9` | `v10` | `v11` | `v12` | `v13` | `v14` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Multiplicity | 72 | 24 | 24 | 24 | 8 | 8 | 8 | 27 | 27 | 27 | 18 | 9 | 9 |

There is also multiplicity one at each of `a0,...,a7`. For `F_P` there is
multiplicity one at each of `p_i1,p_i2`, and zero on the Q tails. For
`F_Q` interchange P and Q. All remaining exceptional basis coefficients
are zero. Each class therefore has 37 positive base multiplicities, with

```text
sum beta = 309,       sum beta^2 = 9801 = 99^2.
```

As a cross-check, `F_P^2=F_Q^2=0`, `K.F_P=K.F_Q=-297+309=12`, and
`F_P.F_Q=16`. The script derives the same classes a second way by summing
the strict boundary classes in the diagonal basis.

## 2. The common section space exists

Let `Z0` be the boundary surface just before the 32 joint-tail blowups.
Let `T0` be its effective boundary divisor with the old common pole
coefficients. Its pullback `T` on `Z` is exactly
`max(F_P,F_Q)`, coefficient by coefficient. In the plane basis `T0` has
the 13 displayed main multiplicities and the eight simple `a_i` points,
with no tail conditions. Thus

```text
T0^2 = 16,       K_Z0.T0 = -4,       chi(O(T0)) = 11.
```

There is a direct geometric nefness check. Its intersections with boundary
components are one at each `a_i`, nine at `v14`, and zero elsewhere.
Every other irreducible curve has nonnegative intersection with `T0`,
because `T0` is effective and supported on the boundary. Hence `T0` is
nef. The class `K_Z0-T0` has intersection `-20` with `T0`, so it cannot
be effective. Serre duality and surface Riemann--Roch give

```text
h^2(O(T0))=0,       h^0(O(T0))=11+h^1(O(T0)) >= 11.
```

These statements hold for every allowed choice of the smooth blowup
points. They give actual sections, rather than only a numerical divisor.
They do not say that a section has every prescribed pole, or that `T0`
has a base-point-free subsystem of the required kind.

Each desired class is obtained from `T0` by sixteen simple infinitely near
point conditions along its own eight tails. In total-transform notation,

```text
F_P = pi^* T0 - sum_i (E_p_i1^* + E_p_i2^*),
F_Q = pi^* T0 - sum_i (E_q_i1^* + E_q_i2^*).
```

The opposite tails impose no conditions on that class. Counting sixteen
conditions does not establish their independence.

In particular, the virtual dimension `chi(O(F_P))=-5` is not an
obstruction: the boundary divisor itself already supplies one section.
The same nef test with the pullback `T` gives
`(K_Z-F_P).T=-20`, and likewise for Q. Hence

```text
h^2(O(F_P))=0,       h^1(O(F_P))=h^0(O(F_P))+5 >= 6,
```

and symmetrically for Q. Speciality is unavoidable; expected-dimension
arguments cannot prove that only the boundary section survives.

## 3. Which point data are actually missing

The 53-point union of the two positive-multiplicity clusters is closed
under taking predecessors in the blowup ledger. The other 88 blowups have
multiplicity zero for both classes and none is a predecessor of an
essential point. They can be retained as pure pullbacks or omitted when
computing sections. For a proper birational map of these smooth surfaces,
sections of a line bundle and of its pullback agree: a rational section
regular upstairs is regular in codimension one downstairs, hence regular
on the smooth surface. Thus the omitted point positions have no effect
on either `H^0` calculation.

For the essential cluster, the ledger still needs the following choices:

| Choices | Number | Incidence already fixed |
| --- | ---: | --- |
| Initial smooth centres `v2,v3,v6,v9,v10,v11,v12` | 7 | Parents `v1,v2,v5,v1,v9,v10,v11`, respectively |
| Smooth centres `a0,...,a7` | 8 | Eight distinct points of `v8` away from its nodes |
| Smooth centres `p_i1,q_i1` | 16 | Two distinct points of each `a_i`, away from its old node |
| Smooth centres `p_i2,q_i2` | 16 | One point of the respective first exceptional curve, away from its node |

The other six essential points, `v4,v5,v7,v8,v13,v14`, are prescribed
nodes and have no point-position parameter. The result is **47
smooth-centre slots before coordinate equivalences**, not a claim of 47
intrinsic moduli. A choice of affine coordinates can normalize the two
distinct original infinity points and some subsequent parameters. Such a
normalization must be supplied with its chart transformations; it is not
contained in the weighted tree.

Equivalently, the missing input is one marked cluster with 15 smooth
choices for the common divisor, followed by 32 smooth choices for the two
tail systems. One pencil separately uses only 31 smooth-centre slots and
the six node centres. Positions are subject to the displayed
noncollision conditions. The 55 other smooth-point choices in the full
102-smooth-blowup ledger are irrelevant to the section spaces. This is
the minimal subset of the given operation ledger on which the two
line-bundle calculations depend; no moduli quotient is asserted.

## 4. The exact decision problem once that input is supplied

Choose homogeneous coordinates `[X:Y:Z]` with the original boundary
`Z=0`. Let `V_P` be the vector space of homogeneous degree-99 forms whose
successive weak transforms have at least the multiplicities `beta_P,j`
at the marked cluster. Then

```text
V_P = H^0(Z,O(F_P)),       V_Q = H^0(Z,O(F_Q)).
```

At each marked point with local coordinates `(u,v)`, the condition is
membership in `(u,v)^beta`; substitute the chosen blowup chart and divide
by the assigned exceptional power before imposing later conditions.
This supplies finite linear equations in the 5050 homogeneous
coefficients. The nominal number of local scalar conditions is 5055 for
each pencil. Their rank depends on the marked points; it is not obtained
from that row count. The form `Z^99` supplies the boundary section
`s_infinity` in both spaces.

To obtain the required polynomial pencil one must find `s` such that its
zero divisor shares no irreducible component with the polar divisor
`F_P`. Since both divisors are effective and linearly equivalent, their
intersection number is `F_P^2=0`; with no common component, all local
intersection multiplicities are nonnegative and their sum is zero.
They are therefore disjoint. The pencil `<s_infinity,s>` is then
base-point free, and `s/s_infinity` is a polynomial on the retained
`A^2` with precisely the polar divisor `F_P`. This argument is reversible.
The Q statement is identical. Merely proving `dim V_P>=2` is insufficient
if every section shares a fixed polar component.

If both pencils are realized on this same surface, their product map is
generically finite of degree `F_P.F_Q=16`: dominance follows because
distinct pullbacks of point divisors cannot have positive intersection
when the image is a curve; the degree then follows from the intersection
of two generic fibres. This proves no Keller property. For the resulting
polynomials `P=s_P/Z^99`, `Q=s_Q/Z^99`, one must additionally establish

```text
P_x Q_y - P_y Q_x = kappa,       kappa in C*.
```

The lattice's effective boundary vector for ramification does not supply
this polynomial identity or rule out interior critical curves.

## Stop and review boundary

The requested first fixture is a family of marked-surface possibilities,
not one surface with all blowup centres fixed. The 47 essential smooth
centres, or an argument quantifying over them, are absent. Accordingly no
`h^0(F_P)=1` claim, base-point-free realization, simultaneous polynomial
pair, constant-Jacobian obstruction, or JC2 conclusion is returned.

The next distinct action is to specify those marked points (including
exact infinitely near charts), or to prove an invariant statement over
their parameter space. The resulting section spaces and fixed components
can then be computed before attempting the Jacobian equations. Arbitrarily
choosing those points would test a new specialization and would not
decide the existing fixture at all allowed choices.

`check_class_reconstruction.py` uses the already reviewed closed fixture
and operation ledger as frozen inputs. It independently converts strict
boundary classes to total-transform classes and cross-checks the
multiplicity formula, pairings, essential-point counts, and a small
polynomial pencil. It includes deliberately wrong pullback and
multiplicity mutations. This is author arithmetic validation, not fresh
independent mathematical review. No repository gate, Lean run, commit,
push, or authoritative-state edit was made by this worker.
