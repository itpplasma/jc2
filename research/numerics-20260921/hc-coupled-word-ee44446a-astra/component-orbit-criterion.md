# Component-orbit marking criterion

**Status.** This is a standard finite-cover and normal-tube lemma recorded at
the scope needed by the present control. It is not a Keller theorem, does not
construct a source map, and does not supply any Euler or no-isolated-omission
hypothesis.

## Statement

Let `T` be a smooth connected complex surface, let `C` be an irreducible
curve in `T`, and let

```text
pi:N -> T
```

be a finite map with `N` normal and connected. Remove from `C` a finite set
containing its singular points and every point at which the divisorial local
data of `pi` changes. Write the resulting smooth curve as `C^o`. Choose a
sufficiently small oriented punctured normal tube `P^o -> C^o`, a basepoint,
and a stem from that basepoint to the tube. After shrinking `C^o`, the
restriction of `pi` over `P^o` is etale.

For each prime divisor `Z` of `N` whose image is `C`, let

```text
a_Z = e(Z/C),
f_Z = [k(Z):k(C)]
```

be its normal ramification index and residue degree at the generic point of
`C`. The geometric fibre of the pulled-back cover over a normal circle has a
disjoint orbit `O_Z` of cardinality

```text
|O_Z| = a_Z f_Z.                                           (1)
```

If an open subset of `N` is obtained, at the divisor level, by deleting a
union `E` of prime divisors, then the sheets deleted generically over `C`
form the disjoint union of the corresponding orbits:

```text
R_C(E) = union_{Z in E, pi(Z)=C} O_Z,
|R_C(E)| = sum_{Z in E, pi(Z)=C} a_Z f_Z.                  (2)
```

Thus a component marking is an orbit-sum marking. In particular, if the
normal-tube monodromy on the full fibre is transitive, a divisor-level
deletion over `C` has degree only `0` or the full cover degree over `C`.

This is a generic divisor statement. It neither classifies isolated points
above the deleted finite set nor permits deleting a proper subset of one
prime divisor.

### Residue-one corollary

If a deleted prime has `a_Z=f_Z=1`, its generic sheet is fixed by the whole
normal-tube monodromy. Conversely, a singleton orbit in this tube action is
an unramified residue-one prime. Hence a transitive normal-tube action of
degree greater than one admits no deleted residue-one prime.

The phrase “fixed sheet” refers to this one common based tube frame. It is not
legitimate to choose a fixed letter separately at different points and call
those letters one global prime.

## Proof

At a generic point of `C`, choose a local parameter `t` for `C` in the
smooth surface `T`. For a prime `Z` over `C`, the extension of the associated
discrete valuation has ramification index `a_Z`; after deleting finitely many
points of `C`, the tangential residue extension is finite etale of degree
`f_Z`. In local analytic coordinates, the normal part is therefore modeled,
after an etale change along `C^o`, by

```text
t = u^(a_Z)
```

over a connected degree-`f_Z` cover of `C^o`. Pulling this model back to a
small punctured normal circle gives `a_Z` normal lifts over each of the
`f_Z` residue points, hence `a_Z f_Z` points.

The prime divisor `Z` is irreducible, so its restriction over the connected
curve `C^o` is connected after the finite set has been removed. Its punctured
normal circle bundle is consequently connected as well. The monodromy orbit
of any one of its lifted sheets is therefore the entire set of
`a_Z f_Z` sheets, proving (1). Distinct primes over `C` give disjoint
components over the generic tube, so their orbits are disjoint.

Deleting the whole divisor `Z` removes every one of its normal lifts and no
lift belonging to another generic prime. Taking the union over the deleted
primes gives (2). The transitive and residue-one conclusions follow
immediately. No property of a Keller map was used.

## Application to this control

Here `T=A^2_(U,W)`, `N=A^2_(U,V)`, and `C=C1={U=1}`. Remove the two affine
intersection points to obtain

```text
C1^o = {U=1, W != -1,+1}.
```

The scheme-theoretic pullback is the single prime

```text
pi^(-1)(C1)=V(U-1)=Spec C[V].
```

Its normal index is `a_Z=1`, while the restriction
`W=Q7(1,V)` has degree seven, so `f_Z=7`. The component orbit therefore has
size seven. Equivalently, offsetting `C1^o` to `U=1+epsilon` with the same
stems identifies its two puncture meridians with `x,y`, whose action is the
transitive subgroup `<p,q>`; the normal-fibre meridian is `a`.

Formula (2) gives the only divisor-level missing degrees over the line:

```text
e1 in {0,7},
```

so the requested `e1=1` marking cannot occur on this normalization. This is
an obstruction for the displayed finite cover. The component `C1` is already
an affine line and the map has nonconstant Jacobian, so this application does
not establish applicability to an actual Keller source.
