# Independent Luna review: CW-two-writings

21 September 2026. This is a review-only packet. It does not edit or promote
the author files, PLAN, the proof graph, or the route ledger.

VERDICT: REPAIR (scoped)

REVIEWED SCOPE: `02-result.md` §§0--4, especially the large-circle/line-word
identity, the surface-normalization to fibre-curve adapter in §2(iii), the
line-basis data contract in §3, Proposition 4.1 and its corrected `b_p`
scope in §4, and the Theorem E novelty boundary in §6. The `mu=7` passport
evaluation and the horizontal statement were checked only to the extent that
they consume this lemma. No universal exclusion is being reviewed or claimed.

## Frozen candidate and dependencies

The review freeze is `git rev-parse HEAD` =
`84f723efcc328809461cc15d68ddd2a7e3c7a6a7`. The selected packet and named
dependencies have no tracked worktree diff at this freeze; the SHA-256 of

```text
git diff --no-ext-diff --binary HEAD -- \
  research/unblock-round-20260920/torsion/workers-20260921/CW-two-writings \
  research/numerics-20260921/hc-cycle-joint \
  research/unblock-round-20260920/torsion/workers-20260921/CI-04-infinity-structure \
  research/unblock-round-20260920/torsion/workers-20260921/CI-03-pencil-keller-field \
  research/frontier-global-20260920/C docs/literature-statements.yaml
```

is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(empty output). Unrelated dirty paths in the shared checkout were excluded.
The packet file hashes are:

```text
README.md              8d9a55706024d2348780f0ad1810b8cca4dea97f5e7131234d113448253a3b32
01-target-and-bridge   652738fa7a639e864b91aaf7d5855df4f762db6455c82f6eb686054b08b7505a
02-result.md           c18ed71fa0b1672193542776c11c11059e945247df02b993a04c3d737bcf79d9
passport_two_writings  aebc90bcf31d5aeb16833267b3e7e5c595fdcea3b644df21eccd5114245d189b
controls_exact.sage    6db075cb8e714b6ebe2ddbe8b2d08ee828cd2434f6749881a0c17358418b8ba3
monodromy_numeric.py   9817c15672cd56e036ce56645ade315fb156109f9cd2a3cfd729d0d1fc6f50eb
receipt.txt            3815acfe0913a06346188cf3818075b494d1926f0d0531c6f76d05aa5f033151
```

I read the HC finite-passport receipt/search, C31 and its C62 review, the
C126 review, the actual-source interface C201/C202, CI-03's fibre dictionary,
the repaired CI-04 Theorem E review, `NOVELTY-chau1999.md`, and the exact
Chau 1999 primary-text locations cited by the packet. The current hashes of
the most load-bearing review inputs are C31
`426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`, C126
`6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`, C202
`ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`, and
the repaired CI-04 review
`32b7ea7b64cd2db4b3ed693ce5f02956e86c77c5d949ab840c4237b0ff2667f6`.

## First bad bridge

The first literal gap is in the first half of §2(i), not in the idea of the
identity:

> the proof chooses `R > R_0`, where the compact part of the completed fibre
> has bounded `Q`-image, but the statement claims the pole cycle type for
> every `R > max |v_j|`.

The missing implication is that the cycle type is unchanged while `R` moves
from the stated value to such a sufficiently large value. This is an exact
repair, so the central mechanism is not failed. A second exposition repair is
needed in §2(iii)(b): say “the reduced curve and its normalization” when
speaking of branches of `pi^{-1}(L_a)`; flatness controls the total degree,
not a claim that an arbitrary scheme-theoretic special fibre is reduced.

## Reconstruction of the repaired lemma

Let `R=C[U,V]` and `S=C[x,y]`, with `F=(P,Q)`, `K=Frac(R)`,
`L=Frac(S)`, and `pi:Y=Spec(A)->A^2` the finite normalization. The
actual-source interface C201/C202 supplies the needed hypotheses: `X=A^2`
is the open `Y\M`, there are no isolated omitted points, the complement
cover over `A^2\D` is the actual connected degree-`mu` cover, and a full SNC
completion of the original source supplies the boundary hypotheses used by
C31/C126. This interface must be named whenever C126(L) is consumed; an
abstract passport does not supply it.

For `L_a={U=a}`, no component of `D` is vertical, so
`S_a=D cap L_a` is finite for every `a`. Since `F` is etale and finite over
the complement of `D`,

```text
q_a : G_a={P=a} -> C,       q_a=Q|_{G_a},
q_a^{-1}(C\S_a) -> C\S_a
```

is the actual finite etale cover of degree `mu`. Its smooth projective
completion has no finite ramification away from `S_a`: affine points are
unramified, and a place at infinity over a finite value lies over `D`.
The places over infinity are the pole ends, with pole orders `n_xi`, and
their orders sum to `mu`.

For a sufficiently large circle `C_R`, a coordinate at a pole end gives
`Q=z^{-n_xi}`. The annular piece over `|V|>R` is a connected cyclic cover of
degree `n_xi`, so positive counterclockwise `V`-rotation acts by one
`n_xi`-cycle (the sign may invert the cycle, never its type). Once `R` is
large enough for all pole discs this proves the pole partition. For the
stated range `R>max|S_a|`, the finite branch values are already all inside
the circle, so radial homotopy through the branch-free annulus identifies its
monodromy with the sufficiently-large-circle monodromy. This is the exact
repair of the first gap.

Choose one base point `v_0` on the outer circle and one connector frame:
nonintersecting arcs `delta_j` from `v_0` to small discs around the distinct
points `v_j` of `S_a`, in their cyclic order. With

```text
gamma_j = delta_j . (positive boundary of the j-th disc) . delta_j^{-1}
rho(gamma . delta) = rho(delta) o rho(gamma),
```

the punctured-disc boundary relation is, up to the declared orientation and
cyclic-rotation convention,

```text
[C_R] = gamma_{j_1} ... gamma_{j_k},
rho(C_R) = rho(gamma_{j_k}) o ... o rho(gamma_{j_1}).
```

Changing the connector system performs Hurwitz/conjugacy changes, while a
single global sheet-frame change conjugates all factors simultaneously. The
cycle type of the product is invariant under these allowed changes. What is
not allowed is to conjugate each local factor independently and then call the
result a line word.

For the local factor at `p=(a,v_j)`, transport the same sheet frame along
`delta_j` into a small target ball. C31(1) and C126(L), under their actual
source hypotheses, give the following decomposition. The affine points of
`F^{-1}(p)` provide `#F^{-1}(p)=mu-m_j` sheets fixed by the whole local group
and retained on every incident branch. The remaining `m_j` sheets split into
the local orbits `O_y` indexed by missing normalization points `y` over `p`.
On each `O_y`, C126(L) kills the normal closure of all target-branch
meridians except the unique branch carrying the missing source branch.
Consequently the line loop acts through that exceptional branch part of its
local word.

The curve calculation is compatible with this orbit statement. Since `Y` is
a normal surface, it is Cohen--Macaulay; finite `pi` to the smooth target is
flat. Base change to the punctured line disc therefore has degree `|O_y|` on
the orbit. On the normalization of the reduced curve
`pi^{-1}(L_a)` at `y`, each place `xi` with
`e_xi=ord_xi(Q-v_j)` contributes one `e_xi`-cycle, and

```text
sum_{xi over y} e_xi = |O_y|.
```

This is a degree statement for the line cover; it does not assign one cycle
to each prime, and it remains valid when a line is tangent to a smooth
branch or meets several branches at a singular point. At a smooth transverse
point the factor is the component meridian. At a smooth contact of order `i`
it is `m^i`; at a transverse node it is `m_1 m_2` in the local torus. Any
order-one escaping cycle is still an escaping cycle, even though it acts
trivially; it must not be silently relabelled retained.

This establishes the corrected local line factor, provided the prime-orbit
marking comes from the actual decomposition/tube orbits and the same
connector frame is used for every factor. Labels chosen after inventing an
abstract permutation action are not a source adapter.

Finally the repaired CI-04 Theorem E gives pole-type `P`-dicriticals as
degree-one sections with fixed `Q`-pole orders on every `P=a`, including
atypical values. Hence the product above has the same cycle type
`(n_1,...,n_{b_p})` for every `a`. Applying the same argument to `(Q,P)` gives
the horizontal partition `(m_1,...,m_{b_q})`.

## What the lemma does and does not add

For an actual fibre `q_a`, the product identity is the ordinary boundary
relation of a finite branched cover of `P^1`; its equality with the pole
permutation is therefore automatic once all finite branch values and one
geometric basis are present. The extra input is not a new contradiction:

* an abstract node passport generally has neither all points of `D cap L_a`
  nor connector paths placing their meridians in one line basis;
* local cycle shapes without a common frame do not determine the product;
* the source theorem supplies the infinity cycle type and its constancy in
  `a`, which a finite node shadow does not supply.

Thus “two writings” is a nonautomatic *data/realization constraint* on a
finite passport, but only a packaging of the existing fibre relation after a
genuine line word is constructed. It is not itself a source exclusion. In
particular, the frozen `mu=7` passport has no `(P1)--(P4)` line passport, so
the identity cannot be evaluated on it. The reported T1--T8 shadows and the
author's controls do not manufacture that missing word.

## Corrected scope of `b_p >= 2`

The packet's correction is mathematically right, with the following exact
boundary. Chau 1999 Theorem A (p. 288; proof p. 298) is an equivalence of
universal assertions. Its usable per-pair statement is Lemma 3.9 (p. 298):

```text
#Pol(f,P)=#Pol(f,Q)=1  =>  deg P | deg Q or deg Q | deg P.
```

By Chau Corollary 3.7, `b_p=#Pol(f,P)` and `b_q=#Pol(f,Q)` after the
Newton--Puiseux/dicritical dictionary. If both are one, the divisibility
permits a target triangular shear, say `Q'=Q-cP^k`, preserving `mu` and the
`P`-fibre pole count while strictly lowering total degree. If the two counts
remain one, repeat; a degree-one endpoint is an automorphism, so a
`mu>1` pair reaches a tame target normalization with

```text
max(b_p,b_q) >= 2.
```

Therefore a counterexample of minimal total degree has `b_p>=2` OR
`b_q>=2`; the original ordering does not imply `b_p>=2`. The vertical
direction can be assumed to have at least two pole ends only after a permitted
coordinate swap/target normalization. This does not justify the stronger
sentence “every counterexample has `b_p>=2`.” The packet's proposed repair of
`CHAU99-THMA`, `R19_FIBRE_AT_INFINITY`, and CI-04(E.3) is the correct scope.

## Theorem E novelty boundary

The primary Chau 1999 text is more precise than the old registry summary
([primary PDF](https://matwbn.icm.edu.pl/ksiazki/apm/apm71/apm7135.pdf)).
On p. 292 it gives a one-to-one correspondence between Newton--Puiseux
types `[phi] in Pi_g` and dicritical horizontal components of a regular
extension. On pp. 296--297, Theorem 3.6(iii) says that a polar `P`-series has
`deg P_phi=1` and `Q_phi` constant nonzero, and Corollary 3.7 says that for
every `c` the number of poles of `Q` on `P=c` is `#Pol(f,P)`. After the lawful
source affine frame in which `P,Q` are monic in `y`, a `P`-dicritical on which
`Q` has a pole is exactly such a polar class, and `deg P_phi` is the degree of
`P` on that dicritical. Thus CI-04's section statement and pole-count part
of (E.1) collide with prior art; they should not be presented as novel.

CI-04's high-`|Q|` tube/ZMT proof is still a useful independent rederivation,
and its constant pole *orders* and resolution-language formulation may add
information beyond the quoted Chau statements. The packet's wording that
the exact novelty of order constancy/trivialization remains to be checked is
appropriate. This review does not promote a novelty claim; the safe status is
“independent rederivation, section/count prior art, order-family novelty
unresolved.”

## Evidence and controls

The author receipt reports the exact `mu=7` passport checks and the A/F2
controls. Those are consistent with the reconstruction: A is fibrewise
etale and satisfies the finite-branch relation, while F2 has critical values
off `D` and its D-only product fails. They are controls, not an independent
source oracle. I did not add an oracle: no finite numerical test can certify
the universal surface-to-line adapter or constancy in `a`.

The packet scripts are not directly replayable in this checkout without
environment repair: `passport_two_writings.py` hard-codes `/home/ert/proj/jc2`
and the current checkout is `/Users/ert/proj/jc2`; the numerical script also
requires an unavailable `numpy` here. The frozen receipt remains author-level
evidence only and does not change the mathematical verdict.

## Conditional suffix that survives

After the radial-homotopy sentence and the reduced-fibre wording are added,
the two-writings lemma is valid for every actual Keller pair, every line
parameter, and both coordinate directions, under the C201/C202 actual-source
interface and the reviewed C31/C126 hypotheses. Its exact consumer is a
source-derived geometric-basis line passport. The current finite `mu=7`
passport remains open and no member of the Keller class is excluded.

UNNECESSARY DEPENDENCIES: The F2/A numerical controls are not used in the
proof; CI-03's completeness assertion for an empty `S_a` is an optional edge
remark, since the main word/pole argument handles nonempty `S_a` and the
empty case is trivial. No Zariski--Lefschetz surjectivity, abstract quotient
action, or arbitrary passport realization is needed.

NON-CLAIMS: no line word is constructed for the HC passport; no implication
from a quotient action to a plane source; no nonabelian complement-group
invariance; no source contradiction; no universal `b_p>=2` claim; and no
novelty promotion for Theorem E's section/count statement.

REOPENING CONDITION: reopen if a consumer drops the actual-source C201/C202
boundary interface, uses separately conjugated local factors as a “line
word,” treats a nonreduced fibre as though its scheme branches were already
normalized, or claims `b_p>=2` in the original coordinate ordering. Reopen
the novelty question if an exact source adapter shows Chau's polar classes do
not coincide with the CI-04 pole dicriticals, or if the order-constancy claim
is found explicitly in the primary literature.
