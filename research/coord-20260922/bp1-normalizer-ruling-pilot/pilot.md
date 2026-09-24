# Normalizer ruling pilot

24 September 2026. Bounded falsify/repair pass; no authoritative status change.

**MODE: REPAIR (mechanism substitution; not promotion).** The literature-only
inference does not cover the actual normalizer. The repository already has a
plane-specific author proof of the desired ruling, with independent review
still pending.

## Exact claim and scope

For an actual plane Keller pair, let `R=C[P,Q]` inside `S=C[x,y]`, let `A` be
the integral closure of `R` in `C(x,y)`, and set `Y=Spec(A)`. The source
`U=Spec(S)=A^2` is open in the full finite normalizer `Y`; `Y` is affine and
normal, but it is not known smooth. The source-native claim in
`docs/full-normalization-ruling.md` is stronger than abstract affine
`A^1`-ruledness: for a generic linear source coordinate `t=ax+by`, there is a
morphism

```text
tau : Y -> P^1,       tau|U=t,       tau^(-1)(A^1)=U.
```

Thus every missing curve is vertical, the finite-base fibers are the actual
source lines `t=c`, and the infinity fiber is `sum_j m_j E_j` with `m_j>0`.
It may be nonreduced or disconnected. This supplies no second polynomial
coordinate in `A`, no finite-etale triviality, and no inverse.

## First literature implication and scope mismatch

The primary Miyanishi--Tsunoda PDF supports the monotonicity step
`U=A^2 open-in Y_reg => kappa_bar(Y_reg)=-infinity`: its opening discussion
states that a dominant quasi-finite separable map between smooth resoluble
surfaces transfers `kappa_bar=-infinity` from source to target. But `Y_reg`
need not be affine, and for this rational surface Theorem 0.1 (print p.196)
only gives affine-ruledness when the surface is connected at infinity; that
boundary hypothesis is not supplied for `Y_reg`. The same theorem says
rational surfaces with disconnected boundary are not always affine-ruled.
Theorem 0.2 (p.196) gives an `A^1_*`-fiber space and affine-uniruledness only
under extra rationality, boundary-matrix, and non-ruledness hypotheses. Its
Theorem 0.3 (p.197) is also the wrong map direction: it assumes a finite
surjection `A^2 -> X`, whereas here `Y -> A^2` is finite and `A^2 -> Y` is
the source open immersion.

Gurjar--Miyanishi 2005 defines a log-affine surface to be normal affine with
at worst quotient singularities (p.33). Theorem 2.9 (pp.38--39) assumes
`ML(Y)=C`; its proof starts from two `G_a` actions and their `A^1`-fibrations.
Neither quotient singularities nor a nontrivial locally nilpotent derivation
on the actual `Y` is established. Their log-Q-homology-plane route also
requires `H_i(Y;Q)=0` for every `i>0` and, in Theorem 2.10 (pp.39--40), a
finite cyclic group at infinity. No such topological `H_1` or infinity-group
contract is present here. Affineness gives `H^1(Y,O_Y)=0`, which is a
different condition.

## Repository-native repair

The direct proof in `docs/full-normalization-ruling.md` avoids those surface
classification hypotheses. On the resolved projective source, all blowup
centers lie over the source line at infinity, so their images form a finite
set `T`. Choose the base point of the linear source pencil outside `T`.
The strict transform of the source infinity line maps into target infinity;
therefore the pencil is a morphism on `W^o=q^(-1)(A^2_target)` and takes the
value infinity on every point of `W^o\U`. For the proper birational map
`rho:W^o->Y`, each fiber over `U` is a singleton and every fiber over `Y\U`
is sent to infinity. The graph image in `Y x P^1` is proper with singleton
fibers, hence finite; it is birational and `Y` is normal, so it is the graph
of `tau`. This also places every omitted curve in the infinity fiber without
discarding singular points or boundary components.

The genuinely two-dimensional step is avoidance of finitely many points on
the source line at infinity. In the repository's 3D finite-normalization
control, exceptional centers can be curves in the source infinity plane, so
this pencil argument does not transfer. The 3D control remains noninvertible
despite a smooth finite-free normalization. Any JC2 use of the ruling still
needs a separate step producing all four polynomial inverse identities.

## First gap, evidence, and next checkpoint

No invalid bridge was found in this bounded pass through the displayed
projective-pencil and graph-descent argument. The first evidence gap is that
`docs/full-normalization-ruling.md` is explicitly `AUTHOR-PROOF` with
independent review pending. The theorem should stay at that status until a
fresh review checks the exact `W^o -> Y` source contract and graph descent,
including fibers over singular points. The ruling result is not a JC2
conclusion.

Frozen inputs: checkout `578b8dcd95a5a1691793f8d6edc6cd1216dbfb2c`;
`docs/full-normalization-ruling.md` SHA-256
`21ddae401fbf860874a4654ce8efd43249c154367f7a4ca1c1eed2bd2554f3fc`;
`docs/plane-boundary-and-fibers.md` SHA-256
`4fc3e88112d05c9cdf11b7e5200691613541f8c5bbb6acf5697a91506565aa7d`.
The canonical PDFs were already present locally and were read from text
extraction: Miyanishi--Tsunoda PDF SHA-256
`509cc0904be9aa427693910013eec1813005d7c5d79ff8dc6b45b703edcf7c6d`,
Gurjar--Miyanishi PDF SHA-256
`e8a13f9dfc2488abf1465ddeb0fec4f306202d35be021075ea69612974d68907`.
Extracted source text is retained beside this report.
