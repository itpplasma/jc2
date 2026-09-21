# Independent audit: E6 quartic marked-producer algebra and source scope

VERDICT: PASS (scoped to the stated triangular support theorem and the
conditional original-source Euler composition)

REVIEWED INPUTS:

- Candidate:
  `/home/ert/proj/jc2-scratch.WuqWEE/astra-e6-quartic-marked-producer.md`
  SHA-256 `f55c4a0d946444db1c2e549d233309a8e70bdfdbd835c79d47de1ca54f306306`.
- Certificate:
  `/home/ert/proj/jc2-scratch.WuqWEE/astra-e6-marking-certificate.py`
  SHA-256 `8031aca1c3b905f4618ec100f6d52baa74910e20aab01b916c4b864d3d391b86`.

I reviewed the finite-word certificate independently (`python3` exit 0),
the support replacement in section 6, and the conditional source/Euler
ledger in section 7.  The real quartic/pencil geometry in sections 1--3 is
conditional input here; this report does not re-review it.  The strict C211
arm-membership assertion is not used.

FIRST BAD BRIDGE: none in this conditional scope.

## Word and peripheral inputs

The certificate passes mutual basis inverses, inverse automorphisms, the
boundary word, all six raw insertion words, and the deliberate wrong-sign
controls.  The listed table (4.2) directly implies the five relations used
later:

    Z^-1 s = P s P^-1,
    B^-1 t = A t A^-1,
    C^-1 t = D t D^-1,

and

    Z = D^-1(s C s^-1)D C^-1D,
    DZD^-1 = A^-1(s B s^-1)A B^-1A.

The first three are equivalent respectively to `S(P)=ZP`, `T(A)=BA`, and
`T(D)=CD`; the last two are rearrangements of `S(C)` and `S(B)`.  Thus no
strict arm subgroup or guessed ADE presentation is being smuggled in.

The support proof needs the geometric statement that each pair
`(s,q^-1s)` or `(t,q^-1t)` consists of positive conjugate meridians and has
disjoint moved supports.  This is explicitly assumed in section 6 and is
the exact output required from the separate geometry/C126 interfaces.

## Triangular support replacement

Let `u=|Supp(s)|` and `w=|Supp(t)|`.  For `q` in `{Z,A,D}`, put
`c_q=q^-1s`.  Disjointness and conjugacy give `|Supp(c_q)|=u`, and
`q=s c_q^-1`, so `|Supp(q)|=2u`.  Similarly every `q` in `{P,B,C}` has
support size `2w` and contains `Supp(t)`.

The elementary containment used in the packet is valid: if `E` and `g(E)`
are disjoint, then both are in `Supp(g)`, since a fixed point of `g` would
make the two sets intersect.  Applying this to the first two leaf relations
gives

    2u <= |Supp(P)|=2w,
    2w <= |Supp(A)|=2u,

so `u=w`.  The carrier of each leaf `P,A,D` therefore has size `2u` and
contains both `Supp(s)` and `Supp(t)`: one inclusion comes from its `s`- or
`t`-pair, and the other from the opposite pair when the leaf is `A` or `D`.
This last sentence should remain explicit, since it is where the two
three-element pair families meet.

For `E_D=Supp(D)`, the word `C=tDt^-1D^-1` is supported in `E_D`, and the
displayed word for `Z` is supported there as well.  Since `C` and `Z` both
have size `2u`,

    E_D=Supp(C)=Supp(Z).

The relation `Z=sPs^-1P^-1` puts `Supp(Z)` inside `Supp(P)`, giving
`Supp(P)=E_D`.  The word `B=tAt^-1A^-1` puts `Supp(B)` inside
`E_A=Supp(A)`.  The second internal-arm relation puts
`Supp(DZD^-1)` inside `E_A`; because `D` preserves `E_D=Supp(Z)`, this
is `E_D subset E_A`.  Equal cardinalities give `E_A=E_D`.  Hence all eight
generators are supported in the same invariant set `E_D`.

If `u=0`, every generator is the identity, contradicting transitivity for
`mu>1`.  Otherwise transitivity forces `E_D=Omega`, so
`mu=2u` and

    |Fix(s)|=|Fix(t)|=mu/2.

Every containment is support containment followed by an explicitly stated
cardinality equality; no unsupported equality of subgroups is used.  This is
an exact repair of the unavailable strict-spider arm step.

## Original-source and Euler scope

Assume, as section 7 does, that the two displayed affine quartics are the
complete nonproper-value divisor of an actual Keller map, with no omitted
components.  Over its affine complement `U`, properness plus etaleness gives
an actual finite unramified cover of degree `mu`; the source complement is
connected, so its monodromy action on the original `mu` sheets is transitive.
This is not an auxiliary action or a quotient.  Under the imported C31/C126
actual-source interfaces, the six node pairs have the disjoint supports and
retained labels required above, and same-component irreducibility makes each
branch pair conjugate.

For each quartic with three nodes, its normalization is `A^1`, so the smooth
stratum has Euler characteristic `1-6=-5`.  The two affine components are
disjoint, hence `chi(U)=1-(-2)-(-2)=5`.  With literal retained degrees
`d_- , d_+`, C31 gives the source ledger, while C126 gives
`2d_i-mu` at each of the three nodes on component `i`:

    1 = 5mu - 5(d_-+d_+) + 3(2d_--mu) + 3(2d_+-mu)
      = d_-+d_+-mu.

Thus `d_-+d_+=mu+1`.  C31's retained labels satisfy
`d_-<=|Fix(s)|` and `d_+<=|Fix(t)|`; the triangular theorem gives the reverse
bound `d_-+d_+<=mu`, contradiction.  The Euler arithmetic uses the original
source and complete divisor, not a guessed filling or virtual cover.

## CONDITIONAL SUFFIX THAT SURVIVES

The stated degree-`mu>1` exclusion follows conditional on the exact real
marking/table, complete-divisor hypothesis, and the reviewed actual C31/C126
interfaces.  Degree one is outside this packet, as it says.

## NON-CLAIMS / REOPENING CONDITION

This report does not certify the quartic real double, simultaneous vanishing
curves, infinity collar, positive geometric node signs, or the derivation of
(4.2); those are separate producer/geometry obligations.  Reopen if any
pair is not an actual positive conjugate meridian pair, if C126 support
separation is unavailable, if the divisor is not complete on the original
Keller source, or if extra affine components/omitted boundary pieces appear.
No repository or Git state was edited.
