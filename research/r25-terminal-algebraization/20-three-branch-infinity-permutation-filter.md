# R25 exact three-branch infinity permutation filter

17 September 2026. **AUTHOR-PROOF / exact finite permutation reduction.** Terminal verdict: **OPEN**.

This note continues the Chau-multiplier-one six-sheet subcase of note 19.  That
note reduces the common infinity germ to three smooth projective branches

```text
L_inf, D_0, D_1
```

with contact matrix

```text
I(L_inf,D_0)=3,
I(L_inf,D_1)=3,
I(D_0,D_1)=q,      q in {4,5,6,7,8,9}.                  (0.1)
```

The missing step was to turn this literal contact tree into an actual braid and
then into constraints on the six-sheet monodromy.  This note does exactly that
at the local infinity germ.  It does **not** yet identify the generic inertia
of the target line at infinity from the RNS source compactification; that is now
the sharp remaining same-map input.

The main output is finite.  If the non-selected transposition is a direct bridge
between the selected three-cycle and one of its fixed sheets, then, after the
mandatory projective sign constraint, the line-at-infinity inertia is unique up
to the stabilizer of the chosen local pair for `q=4,5,6,8,9` and has cycle type

```text
q=4 : (2),
q=5 : (4),
q=6 : (2,2,2),
q=8 : (2),
q=9 : (4).                                               (0.2)
```

Only `q=7` retains a large family.  In particular the first no-affine-bridge
cases `q=6,8,9` have rigid direct-bridge infinity inertia types.  The exact
checker enumerates all `18` support/contact rows in `S_6`.

No inverse or counterexample is claimed.

## 1. Literal local braid from the contact tree

Use local analytic coordinates `(u,v)` at the common projective infinity point
with `L_inf={v=0}`.  Note 19 gives

```text
D_0: v=u^3+O(u^4),
D_1: v=u^3+c u^q+O(u^(q+1)),       c!=0, q>=4.          (1.1)
```

After shrinking the bidisc, the higher terms may be removed through a collision-
free isotopy of the three punctures in each vertical `u`-fiber.  Thus the local
braid is represented by the explicit model

```text
v_1=0,
v_2=u^3,
v_3=u^3+c u^q.                                        (1.2)
```

Let `s_1,s_2` be the standard positive half twists of three ordered punctures,
with strands ordered as `(L_inf,D_0,D_1)`.  Write

```text
Delta^2=(s_1 s_2)^3                                     (1.3)
```

for the full three-strand twist, and `A_23=s_2^2` for the pure full twist of
the two cubic strands.

As `u` goes once positively around zero, multiplication by the common factor
`u^3` performs three rigid turns of the complete three-point configuration.
After dividing out those turns, the residual displacement of `D_1` from `D_0`
is `c u^(q-3)`, hence performs `q-3` additional full turns around `D_0`.
Therefore, up to the harmless simultaneous conjugacy coming from the initial
ordering of the fiber,

```text
boxed:
beta_q=(Delta^2)^3 A_23^(q-3)
      =(s_1 s_2)^9 s_2^(2(q-3)).                        (1.4)
```

Its pairwise linking numbers are exactly `(3,3,q)`, so the word retains the
whole contact matrix rather than only its parity.

This is the standard local van Kampen braid constructed directly from the
explicit analytic branches; no target-only global complement theorem is being
inserted.

## 2. Local van Kampen condition on sheet permutations

Let `(ell,a,b)` be positive meridians in one nearby vertical fiber around
`L_inf,D_0,D_1`.  Filling the central vertical fiber imposes the usual local
van Kampen fixed-point relations

```text
beta_q*(ell,a,b)=(ell,a,b)                               (2.1)
```

under the Artin/Hurwitz action.  For a positive half twist on adjacent group
elements `(x,y)` our convention is

```text
s:(x,y) |-> (x y x^(-1), x).                            (2.2)
```

This convention reproduces note 18 in the two-branch specialization: the pure
braid `s^(2m)` fixes `(a,b)` exactly when

```text
(ab)^m=(ba)^m.                                           (2.3)
```

Push (2.1) through the actual six-sheet monodromy.  After simultaneous
conjugacy put

```text
rho(a)=sigma=(1 2 3),
rho(b)=tau,                                               (2.4)
```

where `tau` is a transposition.  Let

```text
lambda=rho(ell)                                          (2.5)
```

be the inertia permutation around the target line at infinity in the
projective normalization.  It is not assumed to have any particular support or
cycle type at this stage.

Relative to `sigma`, exactly the same three transposition support classes as in
note 18 occur:

```text
F: tau lies entirely on the three sigma-fixed sheets,
I: tau lies entirely inside supp(sigma),
B: tau joins one selected sheet to one sigma-fixed sheet. (2.6)
```

The new local condition is simply

```text
beta_q*(lambda,sigma,tau)=(lambda,sigma,tau).            (2.7)
```

This is a finite equation in `S_6` once `q` and the support class of `tau` are
specified.

## 3. Projective degree relation forces lambda to be odd

The affine complement is the projective complement

```text
A^2-(D_0 union D_1)
 = P^2-(D_0 union D_1 union L_inf).                      (3.1)
```

Both cubics have degree three and `L_inf` has degree one.  The first homology of
this projective complement is generated by the three component meridians with
the degree relation

```text
3[a]+3[b]+[ell]=0.                                       (3.2)
```

Compose the sheet monodromy with the sign character `S_6 -> Z/2`.  A three-
cycle is even and a transposition is odd, so (3.2) gives

```text
0+1+sign(lambda)=0 mod 2.
```

Hence

```text
boxed: lambda is odd.                                    (3.3)
```

This is a same-map projective constraint.  It removes all even solutions of the
local braid equation before any source-infinity analysis.

## 4. Exact S6 classification

The remaining computation is finite and exhaustive.  Fix

```text
sigma=(1 2 3),
```

choose representatives

```text
F: tau=(4 5),
I: tau=(1 2),
B: tau=(3 4),                                             (4.1)
```

and enumerate all `720` possible `lambda in S_6`, retaining only the `360` odd
ones and then imposing (2.7) for the word (1.4).

The checker

```text
research/r25-terminal-algebraization/check_three_branch_infinity_filter.py
```

performs this exact enumeration using only integer permutations and the Hurwitz
action.  It has no symbolic or floating-point oracle and contains the expected
cycle-type count for every row.

Cycle types below omit fixed points.

### Type F: tau entirely on the fixed triple

For every `q=4,...,9` there are `81` odd solutions.  Their cycle types are

```text
(2)       :  3,
(4)       : 18,
(3,2)     : 33,
(2,2,2)   :  3,
(6)       : 24.                                          (4.2)
```

Thus the infinity braid alone is flexible in Type F.

### Type I: tau entirely inside the selected triple

For even `q=4,6,8`, exactly three odd solutions survive and every one is a
single transposition:

```text
q even, Type I => lambda has type (2).                   (4.3)
```

For odd `q=5,7,9`, there are `81` odd solutions with

```text
(2)       :  9,
(4)       : 24,
(3,2)     : 24,
(6)       : 24.                                          (4.4)
```

### Type B: direct selected/fixed bridge

This is the sharpest row.  For five of the six infinity contacts, exactly one
odd `lambda` survives relative to the fixed representative pair, and its cycle
type is forced:

```text
q=4 : 1 solution, lambda type (2),
q=5 : 1 solution, lambda type (4),
q=6 : 1 solution, lambda type (2,2,2),
q=8 : 1 solution, lambda type (2),
q=9 : 1 solution, lambda type (4).                       (4.5)
```

The exceptional value is

```text
q=7: 81 odd solutions, with
  (2)       :  4,
  (4)       : 25,
  (3,2)     : 24,
  (6)       : 24,
  (2,2,2)   :  4.                                       (4.6)
```

The word `unique` in (4.5) is **relative to the fixed simultaneous-conjugacy
normal form** `sigma=(1 2 3), tau=(3 4)`.  It is not a claim that the global
cover has only one labeling.

## 5. Consequence for the no-affine-bridge cases

Note 19 proves that for

```text
q=6,7,8,9                                                (5.1)
```

there is no affine `D_0-D_1` contact of multiplicity divisible by four, hence
no affine Type-B selected/companion bridge.

The local infinity calculation does not by itself prove that the chosen
non-selected meridian must be Type B there: kernel conjugators and the line-
at-infinity inertia can still create global connectivity.  Therefore the
following stronger statement is **not** made:

```text
no affine bridge => tau must be Type B at infinity.      (false inference)
```

What is proved is the exact conditional filter:

```text
if the first direct D_1 transposition bridge is realized in the local infinity
triple, then

q=6 => lambda type (2,2,2),
q=8 => lambda type (2),
q=9 => lambda type (4),

while q=7 remains locally flexible.                       (5.2)
```

This turns the next geometric question into a source-infinity inertia problem:
compute the actual cycle type of `lambda` from the resolved original polynomial
map.  If that cycle type is incompatible with (4.2)--(4.6) for every allowed
support class, the corresponding `q` is excluded immediately.  If it is
compatible, the surviving finite row gives the exact braid passport to feed
into Reidemeister--Schreier and the RNS equations.

## 6. Why lambda is now the correct next invariant

Previous target-only controls left the selected-linking kernel very large, and
note 18 showed that the kernel cannot be replaced by the three raw deck
conjugates of one transposition.  The present calculation does not repeat those
dead ends.  It uses three pieces simultaneously:

```text
- the actual Keller/Chau common infinity 3-jet,
- the exact six-sheet inertia types (3-cycle, transposition),
- the projective degree relation forcing odd line-at-infinity inertia.
```

The only datum still abstract in the local infinity relation is

```text
lambda = generic inertia above the target line at infinity.    (6.1)
```

Unlike another target curve, `lambda` comes from the resolved source
compactification of the **same polynomial map**.  Its cycle lengths are the
ramification indices of the divisors above the generic target line at infinity,
with multiplicities given by residue degrees.  Those are precisely the data the
RNS/resolution machinery can in principle compute.

Therefore the next high-leverage step is no longer a generic complement-group
calculation.  It is:

> compute the generic target-line-at-infinity inertia `lambda` in the terminal
> `(2,3)` RNS sector, first under `mu=6`, and compare its cycle type with the
> exact table (4.2)--(4.6).

This is a finite same-map discriminator.  The local braid side is now closed in
the Chau-multiplier-one subcase.

Terminal verdict: **OPEN**.