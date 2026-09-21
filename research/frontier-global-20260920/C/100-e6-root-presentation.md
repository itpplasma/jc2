# The degree-five E6 presentation is B5

21 September 2026. DISCOVER / author proof; fresh independent review pending.
Source pin: `b2035b8d493c21422072ba9faacb17ff2a82cc6c`.
Scratch only; no authoritative edits or promotion.

## Result and exact scope

The compact presentation isolated by Sol is exactly the standard B5
presentation on the same ordered generators:

    <a,b,c,d | [d,a], [d,b], cdc=dcd,
               Pa=bP, Pb=cP; P=abc>  ~=  B5,
    (a,b,c,d) |-> (sigma1,sigma2,sigma3,sigma4).            (1)

Moreover the original five ZVK words in `G_e6_cusp45_full.g` have exactly
the same normal closure as these relators. This latter statement uses the
explicit conjugation calculation below, not a finite-group fingerprint
or an unrecorded change of generators.

This settles the group-presentation implication K in Sol's packet. The
certified-ZVK source identification and any identification of this basis
with the literal root-map basis are separate source inputs. Merely checking
that a proposed braid substitution kills the relators does not prove that
the substitution is the geometric root map.

## Short proof of the compact presentation

All calculations take place in the group on the left of (1). Set

    q=P^-1 d P.

Since `PaP^-1=b` and d commutes with b,

    q a q^-1 = P^-1 d b d^-1 P = P^-1 b P = a.           (2)

Since d commutes with a,b and braids with c,

    q = c^-1 b^-1 a^-1 d a b c
      = c^-1 d c
      = d c d^-1.                                       (3)

Combining (2)--(3), then conjugating by d^-1 and using that d commutes
with a, gives `c a c^-1=a`. Thus `[a,c]=1`.

The remaining two missing Artin relations now cancel directly:

    Pa=bP:  a b c a = b a b c
            a b a c = b a b c  =>  aba=bab;

    Pb=cP:  a b c b = c a b c
            a b c b = a c b c  =>  bcb=cbc.

Together with the three initial relations involving d, these are all six
standard B5 relations. Conversely, standard B5 satisfies the five original
compact relations: the distant commutations and cd braid are explicit,
and the two displayed calculations run backward for Pa=bP and Pb=cP.
The two identity-on-generators homomorphisms are inverse. This proves (1).

## Exact reduction of the exported ZVK words

Use the original ordered free generators `a=F.1,b=F.2,c=F.3,d=F.4` and
set `P=abc`, `h=P^-1 a P`, `K=ab`. Direct free-word comparison identifies
the exported relators, in their original order, with

    r1 = d^-1 h d h d^-1 h^-1,
    r2 = d^-1 (P^-1 b P) d (P^-1 b^-1 P),
    r3 = d^-1 (P^-1 c P) d (P^-1 c^-1 P),
    r4 = c P b^-1 P^-1,
    r5 = P a P^-1 b^-1.                                 (4)

Thus r4,r5 give `Pb=cP, Pa=bP`. Substitution into r2,r3 gives
`d^-1 a d=a` and `d^-1 b d=b`, respectively. The first relation is

    h d h=d h d.                                        (5)

It is important that the visible generator here is h, not c. The exact
bridge is

    h a b = P^-1 a P a b
          = P^-1 a b P b
          = P^-1 a b c P
          = P.

Consequently

    h = P b^-1 a^-1 = K c K^-1.                         (6)

Because d commutes with K, conjugating (5) by K^-1 gives `cdc=dcd`.
Every step reverses: from the compact relations, (6) holds, the first
original relator follows by conjugating the cd braid, and r2--r5 follow
as displayed. No meridian was inverted, relabelled or replaced.

## Literal root-map consequence and marking boundary

If the ZVK identification supplies `pi1(A2\D) ~= G` with the original
exported group, then (1) gives an abstract isomorphism with B5. If, in
addition, the literal root map is independently known to be onto B5,
its injectivity follows from the usual Hopfianity of B5: compose it with
any abstract B5-to-G isomorphism to obtain a surjective B5 endomorphism.
The same general Hopfian argument is explicitly distinguished from basis
transport in the reviewed quartic packets C/26 and C/63.

This conditional consequence uses the classical input that B5 is finitely
generated and residually finite, hence Hopfian; the present packet neither
reproves nor newly reviews that input. It is an alternative to asserting
that the exported meridians already coincide with a chosen root-chain basis.
No peripheral words or common normal framing follow from the abstract
isomorphism. The peripheral-generation task remains independent.

## Evidence, exact oracle and negative control

The source files below match the displayed pin (`git diff <pin> -- <paths>`
returned no output). The common path prefix is
`research/unblock-round-20260920/torsion/sage/`:

    G_e6_cusp45_full.g
      ed057fc941b0e532832d4820c036ae3f0fbc58dd9727afc3cf2573bb282e7498
    strata_curves.sage
      bc6d0737c32107cf107918cfc2834951b355785d7c057a3929ea34e590db56a8

The latter script selects `p'=t^2(t-1), q'=t^3(t-1)` for `e6_cusp45` and
exports the unsimplified `Curve(F).fundamental_group` presentation. This
packet did not rerun or independently audit Sage's ZVK source computation.
Sol's contextual packet `/tmp/sol-e6-root-adapter.md` was read at hash
`1cb1aac722a53a74c4bd1b2a09d4a58fc3b7d8bafd148bf964639600c6e0766c`.

Executed, exit 0:

    python /tmp/astra-e6-root-kernel-check.py
    gap -q /tmp/astra-e6-root-kernel-source.g

The first script checks 34 nontrivial free-word steps. Each successive
equality has difference freely conjugate to an original relator, its inverse,
or a previously proved relation. Thus this is a universal normal-closure
certificate, not a bounded quotient test. The GAP script independently
reads the actual repository export and verifies (4) by free-group equality.
GAP's optional packagemanager warning did not affect its core calculations.

The negative control removes only r1. The local presentation has the torus
form `U^3=V^4`, with `P=V`, `a=UV^-1`, `b=VaV^-1`, `c=V^2aV^-2`.
Take `U=(1 2 3)`, `V=(1 2 4 5)` in S5 and `d=1`. Then r2--r5 hold,
but r1 fails and a,c do not commute. Both scripts verify these assertions
using their own permutation conventions. This proves the ordinary-cusp
braid with d is genuinely used; local E6 relations alone do not suffice.
The checker also rejects a deliberate unsupported one-step distant
commutation certificate.

Script hashes:

    astra-e6-root-kernel-check.py
      6320d0114f941595cd50cd5f43bdd7887cf145b34bbca830c24e1c0ed470a9fc
    astra-e6-root-kernel-source.g
      8c6e1375071770e725efb56de5962932309db2d4f8a5a5ccd8813eebc0af9c3b

MODE / RESULT: DISCOVER / complete exact presentation isomorphism.
FIRST GAP: none in K; fresh independent review pending.
SURVIVING CONDITIONAL SUFFIX: the source presentation and a literal root
epimorphism, with the standard Hopfian input, give literal root injectivity.
EXTERNAL GAPS: source/ZVK applicability, marked paths, peripheral saturation,
and propagation within the one-E6 stratum.
NON-CLAIMS: an all-degree degeneration theorem, peripheral equality, or JC2.
