# Hostile review: torsion/42 §6 deepest special-infinity uniform claim

**VERDICT: FAIL WITH SCOPE.**  The algebraic degree calculation and the
universal-space conclusion are conditionally sound, but C/283 does not supply
the certificate dichotomy in the nonprimitive special-infinity degrees, and
notes 35/40 with C/119--125 do not yet supply the claimed actual-member
transfer.  Consequently §6 is not an actual Keller-source exclusion.

## Freeze

Research checkout at review: `5cfdd4bac3f196cd2f37980efc314c75f0bb8c9d`
(`origin/main` agreed at inspection).  Relevant content hashes (SHA-256 of
the blobs at that commit) are:

```text
torsion/42-deepest-special-infinity-normal-form.md
  f1fa8a384d3f235be03c6b9a749b0b0f9aad789335e6dc960f4294e46fc8e40e
C/primitive-projection-certificate-20260921.md
  6a60312220de7732289e32c1685cac2d2a1e902e1543c617bd41890da76b3966
C/indecomposable-conductor-dichotomy-20260921.md
  587f2705be56eed118fd4e74cfc8a305174f758c092bba298b9826ed6402f26
C/283-luna-review-indecomposable-conductor-dichotomy.md
  07e14303507e70ca54d1a3843063ee4ffe1341d8eb52cf852136f710b064491f
torsion/35-special-infinity-levels-theorem.md
  892a710565f9a6963238d83ed0c42e0a076ffd84f148b8f666564ff01c33f2bb
torsion/40-nonordinary-member-adapter.md
  b7dd263e1843343a8ea900d6d487c9e6bdc79881a800aa14c8583316d14046e4
C/119-luna-review-universal-cusp-groups.md
  0a7c87c2655b1f074308e8ca36dcafaf1a84d1a6fdc64c541658703dad494f2a
C/121-luna-review-nonprimitive-codimension.md
  a767e74b2c70157e185fbee87d644dfc28175bbe2721591b6e628e43842fc12c
C/122-directional-member-repair.md
  ba1eedfdf366e9955625a3eee71b089608460f6fb077687e0f32b04c1e881528
C/123-luna-review-directional-member.md
  3eaf42c4038bf71df9661e0b1a9cf1bf5e99ae4c54f8efca2dc063aa9a619345
C/124-universal-affine-cusp-groups.md
  766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9
C/125-luna-review-universal-affine-cusp-groups.md
  2156ddbf99e70623a49dff7e118dab9e93c69fd8eedd6e2db3348dfd9b07d1b0
C/243-luna-review-nonordinary-member-adapter.md
  5ba2a1c9665d3ebf902322f24530f0fc04a264b43aacd460adc721a795f41a5f
```

## Terminal claim audited

For `N=m' r`, `M=m' s`, `r>=3`, `m'>=2`, `gcd(r,s)=1`, and indecomposable
`p` of degree `N`, §6 claims that the deepest fixed-`p` level has a
general-position `N`-line slice, hence the literal universal complement has
group `Z`, and that every level-exact member with the prescribed generic
affine singularities has abelian complement.

## First bad bridge: C/283 is not applicable to the special-infinity pair

C/283's reviewed input is the primitive-projection certificate with
`deg(p)=r_0`, `deg(q)=s_0`, and `gcd(r_0,s_0)=1`.  In §6 the actual degrees
are

```text
deg(p)=N=m' r,   deg(q)=M=m' s,   gcd(N,M)=m'>1.
```

Thus C/283's unit-circle determinant theorem cannot be applied to the
deepest-level pair.  At infinity, with `t_i(U)=U zeta_N^i+O(1)`,

```text
Pol(w)(t_i) ~ U^m'      zeta_N^(i m'),
q(t_i)    ~ U^(m' s)   zeta_N^(i m' s).
```

The leading values repeat in blocks of `m'` roots.  In particular, for
`j=i+r`, both leading values agree.  C/283's proof requires distinct values
of the `q`-power on every relevant root triple; that hypothesis fails before
any lower-order calculation.  For example `(r,s,m')=(3,4,2)` gives
`(N,M)=(6,8)`, and both displayed leading powers are powers of the same
third root of unity.  This does **not** disprove a later nonprimitive
certificate theorem; it proves that C/283 is not that theorem.

There are two different results called “Theorem P” in the notes.  The older
note-39 pair-separation theorem is independent of `q` and might be usable for
the `(P)` part, but it is not the reviewed C/283 certificate theorem.  If §6
means the C/283 theorem, its first invocation is out of scope.  If it means
note 39, the section must cite and independently review that theorem rather
than attribute the step to C/283.  Neither reading establishes `(T)` for
`m'>1`.

## What does pass algebraically

The fixed-`p` normal form in §2 is correct after the C/277 repair.  In the
deepest level, `Pol(w^j)` is an allowed direction for `1<=j<=s-1`, and

```text
deg Pol(w)   = m',
deg Pol(w^2) = 2m'.
```

For `r>=3`, the residues `0,m',2m' (mod N=m'r)` are distinct.  Therefore
`1,Pol(w),Pol(w^2)` are linearly independent over `C[p]`; the generic
evaluation module of `L=q+L0` has rank at least three.  This is a valid
rank calculation, but it is not itself the all-triples condition `(T)`.

If the following is supplied as a separate hypothesis:

> whenever `(T)` fails on every squarefree `p`-fibre, the evaluation module
> has rank at most two,

then rank `>=3` proves that `(T)` holds on some squarefree fibre.  The
pair-separation condition `(P)` is likewise open on the squarefree base.  A
nonempty `(P)` open, a nonempty `(T)` open, and the squarefree open subset of
the irreducible affine `u`-line meet.  Hence the common-fibre line certificate
argument is logically correct **conditional on both dichotomies**.

## Universal-space suffix

For the literal full affine deepest-level family `L` (not an exact-gcd open
subset), C/119/C/125 supply the repaired base-line/fibre-surjection lemma:
the resultant is monic in the target fibre coordinate, vertical discriminant
divisors are nonempty connected principal opens, and a slice containing one
whole good fibre surjects onto the universal complement group.  Hattori then
gives `pi_1` of the certificate slice as `Z^N` (here `N=m'r`), so the
universal group is abelian.  The irreducible root-incidence image has one
meridian and hence `H_1=Z`; therefore the universal group is `Z`.

This suffix needs the literal family to be stated explicitly and should also
record why its resultant support is reduced (for example, the elementary
lemma that indecomposable `p` makes every polynomial pair `(p,q)` birational,
or else work with the reduced support).  These are repairable interface
clarifications, not a source exclusion.  C/119 and C/125 explicitly do not
turn a universal group into a group of an arbitrary physical member.

## First unsupported actual-member bridge

The final sentence of §6—“the member statement is Lemma L in level-exact
form (note 35 section 3, note 40)”—is outside the reviewed scope.

* C/243 passes note 40 only for coprime degrees, fixed-degree/fixed-infinity
  exact profiles, and otherwise ordinary nodes.  Its explicit non-claims
  exclude nonprimitive infinity levels.
* C/121 proves codimension-two deletion in the full universal nonprimitive
  cell, but gives a fixed-`p` countercontrol where the nonbirational locus is
  a divisor.  Indecomposability may remove that particular locus, but §6 does
  not prove the remaining fixed-level exact-profile and `Sigma` hypotheses.
* Note 35 is author-level.  Its level-exact Lemma L assertion still imports
  the nonprimitive member transfer; it is not supplied by C/119--125.  The
  corrected C/119/C/125 result is deliberately universal-space only.

Therefore the conditional chain currently stops at

```text
(P)+(T) certificate
  => pi1(Y_deep,p)=Z          [universal full affine family, conditional]
  -/-> pi1(A2 \ Gamma)=Z      [special-infinity member adapter missing]
  -/-> Keller source contradiction.
```

The source cyclic/retained-sheet contradiction is valid once the actual
member complement is known to be cyclic, but it cannot consume the universal
`Z` statement by itself.

## Minimal repair required

1. Prove a genuinely nonprimitive deepest-level certificate producer for
   `(P)` and `(T)` on the actual `N=m'r` conjugates, or state these as explicit
   hypotheses. C/283 alone cannot provide it.
2. Prove a fixed-`p`, fixed-deepest-level member adapter: constant infinity
   delta on the exact level, no whole-line bifurcation locus, the exact
   discriminant degree, and the repaired directional van Kampen isomorphism
   for the selected member. Include special affine sub-strata, not only the
   generic profile.
3. Record the elementary indecomposable-`p` birationality lemma if using
   reduced-resultant/H1 arguments for all members of `L`.

## Conditional suffix and non-claims

The universal-space statement is a valid conditional consumer of a future
nonprimitive `(P)+(T)` theorem and the fixed-level member adapter.  This
review does not establish the deepest `m'>1` branch, a universal conductor
classification, an actual Keller-source exclusion, or JC2.

**Reopening condition:** reopen after a fresh theorem explicitly covering
`gcd(deg p,deg q)=m'>1` and a fresh member-transfer review at special
infinity; do not promote the present §6 as a C/283 consequence.
