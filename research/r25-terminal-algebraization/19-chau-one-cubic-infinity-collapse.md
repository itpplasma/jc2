# R25 Chau-multiplier-one cubic infinity collapse

17 September 2026. **AUTHOR-PROOF / conditional six-sheet reduction.** Terminal verdict: **OPEN**.

This note attacks the first concrete infinity subcase left by the local Artin
sheet filter.  It assumes the current minimal six-sheet configuration

```text
e_0=3,  e_1=2,  f_0=f_1=1,  mu=6,  B=0,
```

and, in addition, assumes that the unique non-selected target component `D_1`
has **Chau multiplier one**.  Thus its polynomial normalization has coordinate
degrees `(2,3)`, rather than `(2m,3m)` with `m>1`.

The conclusion is that this subcase is already finite at infinity: `D_1` is a
second rational nodal cubic, the two cubics have infinity contact between four
and nine, and their total affine intersection multiplicity is at most five.
Combining this with note 18 leaves at most one affine selected/companion sheet
bridge, and such a bridge has multiplicity exactly four.

No polynomial inverse or counterexample is claimed.

## 0. Working packet

```text
TERMINAL CLAIM:
  exclude or realize a six-sheet noninvertible Keller survivor in the current
  (r,s)=(2,3) terminal sector.

ESTABLISHED:
  exactly two boundary/image components E_0->D_0 and E_1->D_1;
  (e,f)=(3,1),(2,1), B=0;
  D_0 is the selected rational nodal cubic;
  its node is omitted and D_1 does not pass through it;
  N_other=S_6;
  a finite D_0-D_1 bridge can occur only at intersection multiplicity 0 mod 4;
  a one-vertex D_1 self-edge move can occur only at self-contact 0 mod 3.

FIRST GAP:
  the actual common-infinity braid of D_0 and D_1.

FALSIFIER:
  an allowed multiplier-one D_1 for which the asserted cubic/node/contact
  bounds fail.

FORBIDDEN INFERENCES:
  do not replace the cyclic kernel by the three raw deck conjugates;
  do not treat S_6 as a contradiction;
  do not infer R_inf from affine parity without an infinity calculation.

CHECK:
  derive the projective degree, singularity budget and infinity contact from
  the literal polynomial normalization and Chau leading coefficient.
```

## 1. Normalize the selected cubic

An affine diagonal rescaling of target coordinates puts the selected component
in the form

```text
D_0:  y^2=x(x-1)^2,                                    (1.1)
```

with polynomial normalization

```text
x=w^2,
y=w(w^2-1).                                             (1.2)
```

Its projective closure is

```text
Y^2 Z=X(X-Z)^2.                                         (1.3)
```

It has the unique point at infinity

```text
p_inf=[0:1:0].                                           (1.4)
```

In the chart `Y=1`, put

```text
u=X/Y,
v=Z/Y.
```

Then (1.3) is

```text
v=u(u-v)^2.                                              (1.5)
```

Since the derivative with respect to `v` is nonzero at `(0,0)`, the infinity
branch is smooth and is a graph

```text
v=u^3+O(u^4).                                            (1.6)
```

(In fact the next possible term occurs later; only the displayed 3-jet is
needed.)

## 2. Chau multiplier one forces D_1 to be a cubic smooth at infinity

The imported Chau theorem gives, in the same target frame, a polynomial
normalization of `D_1`.  Under the multiplier-one hypothesis it has

```text
x(t)=a t^2+O(t),
y(t)=b t^3+O(t^2),
a b !=0,                                                 (2.1)
```

and the common Keller infinity coefficient gives

```text
b^2/a^3=1                                               (2.2)
```

after the normalization (1.1).  This is exactly the common `(2,3)` infinity
coefficient in Chau's one-point-at-infinity theorem, not an additional
same-map assumption.

The normalization map is birational.  Indeed, if

```text
[C(t):C(x(t),y(t))]=d,
```

then the pole order at the unique point over infinity of every member of
`C(x(t),y(t))` is divisible by `d`; in particular `d` divides both `2` and
`3`.  Hence `d=1`.

Homogenizing (2.1) to degree three therefore shows

```text
deg D_1=3.                                               (2.3)
```

At `t=infinity`, write `z=1/t`.  In the same projective chart as above,

```text
u=x/y=(a/b)z+O(z^2),
v=1/y=b^(-1)z^3+O(z^4).                                  (2.4)
```

Thus `u` is a local parameter: the projective closure of `D_1` is smooth at
`p_inf`.  Eliminating `z` in (2.4) gives

```text
v=(b^2/a^3)u^3+O(u^4)=u^3+O(u^4).                       (2.5)
```

So `D_0` and `D_1` have the same infinity 3-jet.

## 3. D_1 has exactly one affine ordinary node

The projective closure of `D_1` is an irreducible rational cubic.  Its
arithmetic genus is one and its normalization has genus zero, so the sum of
its delta invariants is exactly one.  Section 2 showed that the infinity point
is smooth.  Hence the entire delta contribution occurs in the affine plane:

```text
sum_(p in D_1 cap A^2) delta_p(D_1)=1.                  (3.1)
```

In the six-sheet case `B=0`, `f_1=1`, and the zero-correction theorem used in
note 16 says that every individual normalization branch of `D_1` is smooth.
Therefore the unique affine delta-one singularity cannot be a cusp.  It is two
smooth branches with intersection multiplicity one, i.e. one ordinary node:

```text
boxed: D_1 is a rational nodal cubic.                    (3.2)
```

Let `p_1` denote this node.  It cannot lie on `D_0`.  The selected node of
`D_0` is already known to be isolated from `D_1`.  At `p_1`, therefore,
`r_(D_1)(p_1)=2`, while if `D_0` also passed through `p_1` then
`r_(D_0)(p_1)=1`.  The exact pointwise fiber formula would give a boundary
length contribution

```text
m_(D_1)*2 + m_(D_0)*1 = 2*2+3=7>mu=6,                  (3.3)
```

impossible in a degree-six finite-flat fiber.  Consequently

```text
p_1 notin D_0.                                           (3.4)
```

Together with isolation of the selected node, every affine `D_0-D_1`
intersection is therefore a contact between two smooth branches.

## 4. Exact infinity/affine intersection budget

Let

```text
q_inf=I_(p_inf)(D_0,D_1).                                (4.1)
```

Equations (1.6) and (2.5) show that two distinct smooth graph germs agree
through degree three.  Hence

```text
q_inf>=4.                                                (4.2)
```

The contact is finite because equality of the two analytic germs would give a
common irreducible algebraic component, contrary to `D_0!=D_1`.

Both curves have degree three and their only common point at infinity is
`p_inf`.  Bezout therefore gives the exact split

```text
I_aff(D_0,D_1)+q_inf=9.                                  (4.3)
```

Thus

```text
boxed:
  4<=q_inf<=9,
  0<=I_aff(D_0,D_1)=9-q_inf<=5.                         (4.4)
```

For the selected full conductor `H_0=gK`, note 18 identified

```text
deg K=I_aff(D_0,D_1),                                   (4.5)
```

so this multiplier-one subcase has the new finite bound

```text
deg K<=5.                                                (4.6)
```

The local infinity contact tree is now explicit.  The line at infinity and the
two cubics are three smooth branches through `p_inf` with pairwise contacts

```text
I(L_inf,D_0)=3,
I(L_inf,D_1)=3,
I(D_0,D_1)=q_inf in {4,5,6,7,8,9}.                      (4.7)
```

Equivalently, under a small loop in the local parameter `u`, the two cubic
branches execute three common turns relative to `L_inf` and remain clustered
for `q_inf-3` additional relative turns before separating.  This is the
literal Puiseux/splice datum that the next infinity calculation must consume.
No assertion about the full affine complement group is made from (4.7) alone.

## 5. The finite bridge alternatives collapse to two cases

At every affine `D_0-D_1` contact of multiplicity `m`, note 18 proves that a
transposition joining the selected three-sheet inertia block to one of its
three fixed sheets is possible only when

```text
4 | m.                                                   (5.1)
```

But the sum of all affine contact multiplicities is at most five by (4.4).
Therefore an affine selected/companion bridge, if one exists, is unique and
has

```text
m=4.                                                     (5.2)
```

It follows immediately that

```text
finite bridge => I_aff in {4,5} => q_inf in {5,4}.       (5.3)
```

More precisely:

```text
q_inf=5:
  I_aff=4, so the bridge contact is the only affine D_0-D_1 intersection;

q_inf=4:
  I_aff=5, so after the bridge exactly one unit of affine intersection remains,
  hence there is exactly one additional transverse D_0-D_1 intersection.
                                                               (5.4)
```

For

```text
q_inf>=6                                                 (5.5)
```

we have `I_aff<=3`, so **no affine D_0-D_1 event can bridge the selected and
companion sheet triples at all**.

The only self-identification of `D_1` is its ordinary node, whose two branches
meet with multiplicity one.  The self-intersection part of note 18 therefore
says that its two transposition edges are either equal or disjoint; they cannot
share exactly one vertex.  In particular the unique finite self-node cannot
supply a one-vertex edge-growth move.

Thus, in the four cases `q_inf=6,7,8,9`, every selected/companion connectivity
required by `N_other=S_6` must be supplied by the common-infinity topology.  In
the cases `q_inf=4,5`, finite geometry can supply at most the single
multiplicity-four bridge described above.

## 6. Companion-cover passport in the bridge cases

Recall the degree-three retained companion

```text
psi_C:C^nu -> D_0^nu=A^1
```

and

```text
2g_C=R_int+R_inf,
```

where `R_int` is the number of odd affine `D_0-D_1` contact multiplicities.
The multiplicity-four bridge itself is even and contributes nothing to
`R_int`.

Hence the two possible affine-bridge cases have the sharpened passports

```text
q_inf=5:
  contacts [4],
  R_int=0,
  2g_C=R_inf;

q_inf=4:
  contacts [4,1],
  R_int=1,
  2g_C=1+R_inf.                                         (6.1)
```

For a degree-three map a single point above infinity contributes at most two to
the ramification divisor, and the total `R_inf` is at most two.  Therefore the
second line forces

```text
q_inf=4 with an affine bridge => R_inf=1 and g_C=1.      (6.2)
```

while the first leaves only

```text
(R_inf,g_C)=(0,0) or (2,1).                              (6.3)
```

The step `R_inf<=2` uses only that there is one target point at infinity and a
degree-three cover: the sum of `e_p-1` over one fiber is at most `3-1`.
No local cyclic model at infinity has been assumed.

## 7. Revised exact next attack

The multiplier-one six-sheet subcase is no longer an unbounded plane-curve
problem.  The next computation has only six possible infinity contacts

```text
q_inf in {4,5,6,7,8,9},                                 (7.1)
```

with the three-branch infinity splice data `(3,3,q_inf)`.

The highest-value finite test is now:

1. compute the local/projective van Kampen relation of the three smooth infinity
   branches `L_inf,D_0,D_1` with contacts `(3,3,q_inf)`;
2. combine it with the ordinary nodes of `D_0,D_1` and the affine contact
   partition of `9-q_inf`;
3. push those relations to the actual six-sheet representation with
   `rho(m_0)` a 3-cycle and `rho(m_1)` a transposition;
4. require the selected-linking kernel image to be all `S_6`;
5. in the only finite-bridge cases, simultaneously enforce the companion
   passports (6.1)--(6.3).

For `q_inf>=6`, any successful `S_6` realization must manufacture the first
selected/companion bridge at infinity.  That is the cleanest subcase to test
first.  If all four values `6,7,8,9` fail, only the two explicit
multiplicity-four finite-bridge passports remain.

This reduction is conditional only on `mu=6` and Chau multiplier one for the
unique non-selected component.  It does not address multiplier `m>1` and does
not close unrestricted JC2.