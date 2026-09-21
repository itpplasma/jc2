# Nori/contact-tree audit: arbitrary coprime-degree nodal unions

Date: 2026-09-21. Review scope is §§1--4 only; §§5--6 are left to the
separate reviewer. No repository or Git files were changed.

## Frozen inputs

- Packet `/tmp/astra-cyclic-infinity-wall-source-adapter.md`:
  SHA-256 `dd4749c385fbc1d87ed06d404b33d8f591599f8efb01c01c297e450fddff2b22`.
- Read-only research HEAD: `ea95f6789564ec3080c00603566768da4533685e`.
- C01/C02 exact source/review hashes:
  `382e2294276a3ab379f5776add5e53cc661748fec23088932416be872c825430` /
  `4d4511fb8cedf0a48c313c137e3a45f2f7e4f0fc5687a131de8d72daba52e93d`.
- C06/C08/C11 exact ledger/Nori/review hashes:
  `0dd66023cc7de2b9f894f522599598f5f5455d22f56183c55fb9ebdc43a1d8fb`,
  `28db56c6d80bddff32025e8dd964554acf2502980aaff88ccbc2b153284698c4`,
  `645832324c61cdabbf5a4f0e303b81fea29ac90bd8c5121ee0645d815ae0218c`.
- C16/C18 translated-family control hashes:
  `4e19dd9c8d7432cf896538fbf252e201d38e915126f623723761000a381c83c5` /
  `08666e9c0d8ac0a4b382a4427f2bb989d6b9710903ae484cd53970e2421cd238`.
- Reviewed abelian Keller consumer:
  `/home/ert/proj/jc2/research/unblock-round-20260920/02-luna-review-abelian-complement.md`,
  SHA-256 `c50e48340f15a3fdc32c987ee15a1bea1a912cb85a68eebb555f6ef62b852323`.

The source-labelled §§5--6 controls are not re-audited here.

## Verdict

**PASS, scoped to §§1--4, the displayed `lambda_i` positivity, the full
actual nodal union, and the imported Nori/abelian-complement theorem.** The
simultaneous contact-tree argument includes branches that separate before
their individual resolution is complete, and includes the terminal C--C--E
separation centers. No missed smooth cost was found.

The first unsupported statement outside this scope is the universal claim
that an arbitrary Keller nonproper divisor supplies this nodal coprime
parametrization and satisfies the strict margins. The packet does not make
that claim.

## Individual and simultaneous infinity resolution

For every component, `z=1/t` gives the same coprime order pair

    (ord u, ord v)=(s-r,s),

so its one-branch resolution against the line at infinity has the same
subtractive Euclidean multiplicity/proximity list. C01/C02 verify

    sum m_a^2 = A=s(s-r),
    sum m_a = 2s-r-1,

including the final multiplicity-one blowup. Coefficients can move centers
or tangent directions but cannot change this one-Puiseux-pair list.

If two branches separate before the individual terminal stage, their shared
Noether contribution is strictly less than `A`; distinct infinitely-near
points cannot rejoin. Each branch then completes its own remaining Euclidean
centers independently, all already included in its own `A`. If they remain
at common centers, equal order pairs force the same multiplicity and
proximity stage for both; one cannot finish while the other has an
unfinished different stage. Thus `I_ij>A` is equivalent to sharing the
whole individual list and leaving residual contact

    kappa_ij = I_ij-A > 0.

This addresses the stage-synchronization issue rather than silently
assembling pairwise resolutions.

## Extra contact and terminal centers

After the individual list, every strict branch is smooth and transverse to
one smooth boundary component. At a common boundary point write
`y=f_i(x)`; the residual pair contact is
`kappa_ij=ord_x(f_i-f_j)`. The actual power series give a compatible
coefficient-cluster tree, so a cluster is blown up once per shared Taylor
coefficient. Branch `i` is present for exactly

    max_j kappa_ij = lambda_i

of these extra centers. This remains true for three or more branches:
pairwise contact numbers are not independently patched; they are realized
by the same Taylor series.

The count includes the potentially missed final smooth center. For
`kappa=1`, two C branches are already transverse to each other but meet the
same boundary point, making a C--C--E triple. One blowup sends the two C
branches to distinct points of the new exceptional and sends the old
boundary strict transform to the other chart point. For larger contact,
subsequent blowups repeat this coefficient separation. Hence no extra `+1`
beyond `lambda_i` is needed, and the final full boundary is SNC with all
C--E intersections distinct and transverse.

Consequently each component loses exactly `A+lambda_i` squares:

    C_i^2=s^2-A-lambda_i=rs-lambda_i,
    C_i^2-2nu=r+s-1-lambda_i,
    2nu=(r-1)(s-1).

The maximum is essential: a common smooth center is charged once per
component, not once per pair.

## Nori applicability

C08's primary Nori scope, as checked in C11, is componentwise: the strict
transform union must be a reduced nodal divisor, the full boundary must meet
it transversely at smooth points, and every component must satisfy
`C_i^2>2*nodes(C_i)`, where the node count is the component's self-node
count; transverse intersections with other components are union nodes, not
extra self-node terms. The packet's hypotheses and terminal centers meet
these conditions. All affine nodes are left untouched, and all infinity
C--C--E incidences are resolved.

The strict bound `lambda_i<r+s-1` gives every Nori inequality. Since all
blowups are at infinity and `E` is the full reduced transform of the line at
infinity and every exceptional divisor,

    X minus E = A2,
    X minus (C union E) = A2 minus D.

Thus Nori's abelian-kernel conclusion is the whole affine complement group.
Its abelianization is freely generated by the `h` component meridians, so

    pi_1(A2 minus D)=Z^h.

C06/C11 independently support the same global-center bookkeeping: the
linear cost is `sum m`, with zero off-component entries and terminal ones;
no pairwise square-cost or partial-boundary shortcut is being used.

For `h>=2`, the positivity is equivalent to the finite-intersection test
`I_fin=s^2-I_ij>(r-1)(s-1)` for every pair, since
`A+(r+s-1)=s^2-(r-1)(s-1)`. For `h=1`, `lambda=0` and the margin is already
positive.

## Actual source consequence, minimized

Use the reviewed abelian-complement Keller consumer directly. If this
complete reduced `D` were the actual nonproper set of a Keller map, its
finite etale complement cover has transitive monodromy. Transfer on `H_1`
gives at least one retained affine source component over every target
component, hence each target meridian fixes a sheet. In the abelian target
complement, a permutation fixing one sheet fixes every sheet by transitivity
and commutativity. The component meridians generate `Z^h`, so the action is
trivial and the covering degree is one, contradiction.

This route needs only the actual complete Keller source and the reviewed
abelian-complement consumer. The packet's alternative C126 node-support
argument is optional and unnecessary; no extra retained branch hypothesis
should be imposed on the Nori adapter.

## Imported-scope controls and non-claims

C01/C02 certify the coprime one-branch resolution and Nori application;
C06/C11 certify the global center ledger and full-boundary convention; C08
is the primary Nori/Orevkov scope. C16/C18 are only a translated-family
control: their vertical-translate theorem must not be used as a proof for
arbitrary component shapes. The packet's arbitrary-shape step is instead
its actual local power-series contact tree.

Sections 5--6 (the wall examples, exact root-of-unity calculations, and
controls) were not reviewed here. No claim is made for non-coprime degrees,
non-nodal affine unions, positive-genus components, multiple infinity
branches, partial boundaries, or a universal Keller resolution/JC2 theorem.

Reopen if an allegedly shared branch can finish at a different Euclidean
stage, if residual Taylor contact needs a cost beyond `max kappa`, if a
terminal C--C--E blowup is omitted, if any component margin is nonpositive,
or if the full-boundary Nori identification is not available.
