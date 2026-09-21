# Independent Luna proof audit: E6 root-kernel interface

VERDICT: PASS, conditional on the stated source and root-map inputs.

The compact five-relator presentation is exactly `B5` on its displayed
ordered generators. The five exported ZVK relators have the same normal
closure, with both inclusions justified: one by the explicit free-word
certificate and the reverse inclusion by direct substitution into the compact
relations. If the certified ZVK identification is accepted and the literal
generic-fibre root map is independently known to be onto `B5`, Hopficity of
`B5` upgrades the root epimorphism to an isomorphism. This does not identify a
protected tuple with a chosen root-chain basis and proves no peripheral claim.

## Frozen evidence

- Review packet `/tmp/astra-e6-root-kernel.md`:
  `7bfb3b7411624cf1658419eb5467b23397b40304ca9f017d36e16f299fd15a3a`
- Free-word checker:
  `/tmp/astra-e6-root-kernel-check.py`,
  `6320d0114f941595cd50cd5f43bdd7887cf145b34bbca830c24e1c0ed470a9fc`
- GAP checker:
  `/tmp/astra-e6-root-kernel-source.g`,
  `8c6e1375071770e725efb56de5962932309db2d4f8a5a5ccd8813eebc0af9c3b`
- Exported ZVK source:
  `G_e6_cusp45_full.g`,
  `ed057fc941b0e532832d4820c036ae3f0fbc58dd9727afc3cf2573bb282e7498`
- Sage source selector `strata_curves.sage`:
  `bc6d0737c32107cf107918cfc2834951b355785d7c057a3929ea34e590db56a8`
- `git diff --quiet b2035b8d493c21422072ba9faacb17ff2a82cc6c -- <the two source paths>`
  returned exit `0`.

## First bad bridge

None in the presentation/word-algebra claim. The imported Sage ZVK
calculation and its geometric applicability are evidence inputs, not
reproved here. The root-map conclusion is correctly conditional on an actual
generic-fibre epimorphism and the classical Hopfian theorem for `B5`; it is
not inferred merely from a finite fingerprint or from substitution into a
proposed braid tuple.

## Compact presentation audit

Let `P=abc` and `q=P^-1 d P`. From `PaP^-1=b`, `PbP^-1=c`, the explicit
relations `[d,a]=[d,b]=1` and `cdc=dcd` give

    q a q^-1 = a,
    q = c^-1 d c = d c d^-1.

Conjugating the first equality and using `[d,a]=1` gives `[a,c]=1`. Then

    Pa=bP  =>  abca=babc  =>  aba=bab,
    Pb=cP  =>  abcb=cabc  =>  bcb=cbc,

after using `[a,c]=1` and cancelling. Thus all six standard Artin relations
for `B5` hold. Conversely, the standard Artin relations give `[d,a]`,
`[d,b]`, `cdc=dcd`, and, using `[a,c]`, `aba=bab`, `bcb=cbc`, give
`Pa=bP` and `Pb=cP`. The identity-on-generators maps are inverse; this is an
abstract presentation isomorphism, not a geometric marking assertion.

## Exported relators and both normal-closure inclusions

With `h=P^-1 aP` and `K=ab`, direct expansion of the original ordered free
generators identifies its five relators as

    r1=d^-1 h d h d^-1 h^-1,
    r2=d^-1(P^-1 bP)d(P^-1 b^-1P),
    r3=d^-1(P^-1 cP)d(P^-1 c^-1P),
    r4=cP b^-1P^-1,
    r5=PaP^-1b^-1.

The GAP source check read the actual exported file and verified these five
words by free-group equality. In the quotient by them, `r4,r5` give the two
`P`-transport relations; `r2,r3` give `[d,a]=[d,b]=1`; and `r1` is exactly
`h d h=d h d`. The key bridge is the free-word identity

    h a b=P^-1 aPab=P^-1abPb=P^-1abcP=P,
    hence h=P b^-1a^-1=KcK^-1.

Since `d` commutes with `K`, conjugating `h d h=d h d` by `K^-1` gives
`cdc=dcd`. This proves every compact relator lies in the normal closure of
the exported relators. Conversely, from the compact relations the same
identity for `h` holds, so `cdc=dcd` gives `r1`, while the two commutations
and the `P` relations give `r2,r3,r4,r5`. This proves the reverse normal-
closure inclusion; no relator inversion or hidden generator replacement is
present.

The supplied Python certificate independently checked 34 nontrivial
free-word steps, each differing by a conjugate of an original or previously
proved relator. It returned:

    Universal free-word certificate: 34 nontrivial steps PASS.

The GAP check returned the exact exported decomposition and its negative
control, with only a non-fatal package-manager warning.

## Negative control

The control uses `U=(1 2 3)`, `V=(1 2 4 5)` in `S5`, with
`a=UV^-1`, `b=VaV^-1`, `c=V^2aV^-2`, `d=1`. It satisfies the local E6
torus relation and the two `P`-transport relations (hence exported `r2--r5`),
but fails `r1`, `[a,c]`, and `cdc=dcd`. Both Python and GAP checks confirm
this. Thus the ordinary-cusp/distant relation is genuinely used; local E6
relations alone do not imply `B5`.

## Literal root-map and Hopfian application

The valid application is: accept the pinned ZVK identification
`pi_1(A2\D) ~= G`, and independently establish from an actual generic
fibre that its four meridians map to half-twists along a spanning tree of the
five roots. Those half-twists generate `B5`, so the literal root map
`rho:G ->> B5` is onto. Let `psi:B5 ->~ G` be the abstract isomorphism above.
Then `rho psi` is a surjective endomorphism of `B5`; finite generation plus
residual finiteness (the standard Hopfian input) makes it injective, and hence
`rho` is injective. No assertion that the protected source tuple is already
the root-chain tuple is needed.

The generic-fibre/root-map argument and Hopfian fact are separate external
inputs. The packet does not independently rerun Sage's ZVK computation, and
the abstract isomorphism supplies no common peripheral framing, centralizer
saturation, or transported normal loops.

## Conditional suffix and nonclaims

Surviving result: the degree-five E6 seed has an abstract `B5` complement
group, and its literal root map is an isomorphism whenever the certified ZVK
source and actual generic-fibre epimorphism are accepted. This is enough for
the group-factorization input, not for peripheral transport or the global
E6-stratum theorem.

NON-CLAIMS: independent certification of Sage's ZVK source/geometry,
identification of protected and root-chain markings, peripheral equality,
full-centralizer transport, propagation across the E6 stratum, an all-degree
degeneration theorem, or JC2 closure.

REOPEN if the exported relators differ at the pinned source, either normal-
closure inclusion is challenged by a free-word counterexample, or the actual
generic-fibre root map is not shown surjective.
