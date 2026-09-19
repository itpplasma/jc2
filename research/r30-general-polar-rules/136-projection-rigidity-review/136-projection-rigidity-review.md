# Independent review 136: projection rigidity and discriminant budget

19 September 2026. This is a bounded audit of
`frontier-survivor-gluing-20260919/06-projection-rigidity-and-discriminant-budget.md`.
It checks the two-rational-components import, the generic-line
Riemann--Hurwitz/discriminant argument, same-value tangency compression, the
`Y_a` gcd/derivative calculation, and the stated transport-rank boundary. It
does not classify finite normalizers, prove the open rank-independence claim,
or audit unrelated literature.

## Frozen inputs and verdict

The packet and named upstream inputs were frozen at
`HEAD=85c411cb85fa7f4676013ecf031e4e95e27714ae`.

| input | SHA-256 |
|---|---|
| `frontier-survivor-gluing-20260919/06-projection-rigidity-and-discriminant-budget.md` | `c6fb6cd4c8062e3664cd89318ee24913b8bae5985015b329229b6ff9060f7631` |
| `frontier-cross-domain-20260919/08-boundary-degree-versus-sheet-degree.md` | `78c0d3f8f699cd8fedeef2b6a0ddfc8086c05bc9f8093088f175d8e81013c02d` |
| `frontier-native-fiber-trace-20260919/02-finite-normalizer-and-surface-control.md` | `8cd6b36d00cd0401b7d520f3661cac2bd99966912e0a0fc9bfc98796b3ee3faa` |
| `125-boundary-degree-review/125-boundary-degree-review.md` | `d5821daa35f615e6ca032d4083c37102e936ea027ed974ac06a643d54987d5a8` |
| `native-mate-pencil-and-source-bridge-20260919.md` | `7f3150c983f21ff9d4144281afd4a7fc21e34a79b1b891c5da4c6c78620a72c4` |
| `109-native-pencil-cutoff-review/109-native-pencil-cutoff-review.md` | `c59af017039e6fd2c201f266514d3976c09385671ffa031f51b96bb75ae7f607` |

The worktree had concurrent controller edits in PLAN, the graph, the route
ledger, and neighboring reviews. This review did not edit those files.

VERDICT: PASS WITH SCOPE

The Chau import, generic-line bound, one-value tangency compression, and
`Y_a` gcd calculation are valid at their stated hypotheses. The packet's
central limitation is correctly retained: the transported tangency relations
may be dependent, and no source-derived lower-rank bound is proved. The
abstract tangency lemma should be read with connectedness of the etale cover
over the complement (or an irreducible normal source); the actual smooth
integral `Y_a` application has this condition.

## Chau's two-rational-components import

The cited source is Nguyen Van Chau, arXiv:0804.3172v3, Theorem 2,
`https://arxiv.org/html/0804.3172`. Its main theorem says that a Keller pair
whose **two** polynomial components have rational generic fibres is
invertible. The paper's definition allows affine punctures: rational means
the smooth generic complex fibre has genus zero. It does not assert that one
rational component alone suffices, and the packet does not make that mistake.

For a nonzero affine target linear form `ell`, `ell(P,Q)` is a polynomial
submersion. The reviewed constant-field/source bridge in the frozen native
mate note gives relative algebraic closedness and geometric integrality of
its generic fibre, so the generic-line curve used below is the compactified
normalization of the same generic fibre, up to deleting finitely many
boundary points. Two independent directions can be chosen from the nonempty
open set of general directions. Their pullbacks are an invertible linear
target change of `(P,Q)`, hence remain a Keller pair. Thus rationality of the
two generic fibres really does meet Chau's two-component hypothesis, and
invertibility of the changed pair implies invertibility of the original pair.

This import is conditional only on the stated generic-line adapter; it is not
a one-component or arbitrary-fibre assertion.

## Theorem A: generic-line Riemann--Hurwitz and discriminant

Let `S` be the integral normalization of the target affine plane in the
source function field and `Y=Spec(S)`. For a branch component `D_j`, the
coefficient

~~~text
r_j = sum_(E_i over D_j) (e_i - 1) f_i
~~~

is the tame codimension-one discriminant/different coefficient. Here `e_i`
is the DVR ramification index and `f_i` the residue-field degree. Unramified
nonproper components contribute zero. For a sufficiently general affine
line `L`, all source singular images, branch-curve singularities, and
exceptional boundary-map points are avoided, and `C=pi^(-1)(L)` is smooth.
The open part `C intersect X` is a generic fibre of a nonzero linear
submersion; the constant-field bridge makes it geometrically integral. A
general line contains no boundary divisor, so this dense open forces `C` to
be connected and irreducible.

The degree of `C -> L` is `N`. Transverse base change at each `D_j` gives
finite curve ramification total

~~~text
R = deg Delta_pi = sum_j r_j deg(D_j).
~~~

If `g` is the genus of the smooth projective completion of `C` and `n_infty`
is its number of points over the line at infinity, affine Riemann--Hurwitz is

~~~text
chi(C) = N - R = 2 - 2g - n_infty.
~~~

This is the correct finite-ramification formula: the omitted infinity
ramification is `N-n_infty`, so it has already been accounted for. Deleting
the finite boundary points from `C` to obtain the original `X` fibre does not
change the projective genus.

If `R <= N`, the equation forces `g=0` (with `n_infty` equal to one or two).
The same argument holds on an open set of line directions because the
transversality and degree conditions are open and the discriminant degree is
fixed. Two nonparallel directions therefore give two rational generic
components, and Chau makes the Keller pair invertible. For a noninvertible
pair this proves

~~~text
R >= N+1,
~~~

and equivalently `R=N+2g+n_infty-2` with `g>=1` for every general line. The
claim is a necessary inequality, not an assertion that every special line
has positive genus.

The discriminant coefficient is the maximal finite-flat discriminant, not an
arbitrary monogenic-order discriminant with index factors. This distinction
is correctly retained in the packet.

## Theorem B: compression at one projection value

Let `D` be irreducible with normalization `A1_s`, and let
`U=A(s), V=B(s)` with `d_A=deg A>0`. Birationality gives
`C(A,B)=C(s)`. Hence `C[s]` is finite over `C[A]`, `B` is integral over
`C[A]`, and the monic minimal equation of `B` over `C(A)` lies in
`C[U][V]` with `V`-degree `d_A`. Gauss irreducibility identifies this
equation with `D`; no extra reducible equation is being used.

The full complement is generated by `d_A` generic vertical-fibre meridians.
The monic root-bound section over the whole `U`-plane kills base-loop
generators after the finitely many critical vertical fibres are filled, and
general-position perturbation gives surjectivity from the regular-
projection complement. This is the needed no-new-generators form of affine
Zariski--van Kampen.

At a smooth point `p` over one fixed value `z`, a local ramification index
`e_p` of `D -> A1_U` produces `e_p` nearby fibre punctures. In the local
complement of the smooth branch, all their positively oriented meridians are
the same generator. Disjoint polydiscs for the finitely many smooth points
over this *same* `z` permit these local bases to be chosen simultaneously;
after transport to the global basepoint, each cluster eliminates `e_p-1`
generators. Singular points over `z` are simply left uncompressed.

Every remaining fibre meridian is conjugate to a generic meridian of the
irreducible curve, hence is a transposition under the packet's one-
transposition hypothesis. A transposition-generated transitive action on `N`
sheets has a connected edge graph and needs at least `N-1` edges. Thus

~~~text
N <= d_A - T_z + 1,
T_z = sum_(smooth p over z) (e_p-1).
~~~

The inequality is correctly local to one value `z`. Summing `T_z` over
different values would require a global Hurwitz-transport independence
theorem and is not justified; the packet explicitly rejects that move.

For reuse outside the `Y_a` application, “connected finite cover” should mean
that the finite etale cover over `A2 minus D` is connected, or else the source
should be assumed irreducible normal. The actual `Y_a` source is smooth and
integral, so deleting the branch divisor leaves a connected dense open.

## `Y_a`: gcd of derivatives and critical-value distribution

Under the frozen packet-08 contract, `Y_a` is smooth, the full ramification
divisor is the reduced line `E`, `E -> D^nu` is an isomorphism, and

~~~text
N = 3 + C_exc,
C_exc = sum_(p in E) (mu_p - 2).
~~~

Facts (A)--(C) therefore give the one generic ramified point of index two on
the irreducible branch `D`, so Theorems A and B apply. The contract includes
finite-etale-over-the-complement via purity, not merely codimension-one
branch support.

Write the boundary parametrization as `(A(s),B(s))`, and choose a generic
linear projection `A_lambda` with
`d=deg A_lambda=max(deg A,deg B)`. At a smooth noncuspidal point of `E`, the
boundary map is immersed, so `gcd(A',B')` has order zero. At a cusp, use the
local finite map `(u,v) -> (u,g(u,v))`, with smooth reduced ramification
`E={u-phi(v)=0}` and `ord(phi)=m>=2`. Reducedness gives
`g_v=unit*(u-phi(v))`, so

~~~text
mu_p = length C[[v]]/(g(0,v)-g(0,0)) = m+1.
~~~

On `E`, the first image coordinate has order `m`; after subtracting its
constant tangent slope, the second has order `m+1`, because
`d(g_u|E)/dv` is a unit at the cusp. Their derivative gcd consequently has
order `m-1=mu_p-2`. Since `s` is a uniformizer of `E` globally, summing gives

~~~text
deg gcd(A',B') = C_exc.
~~~

For a generic projection direction, no tangent at a node/other singular image
or leading cusp cancellation is introduced. Thus all zeros of `A_lambda'/W`
are smooth projection critical points, with total multiplicity

~~~text
T = d - 1 - C_exc.
~~~

Using `N=3+C_exc`, Theorem B gives `T_z <= d-N+1=T-1` for every value `z`.
Therefore at least two distinct smooth critical values occur, and Theorem A
gives `d>=N+1`, hence `T>=3`. These are valid necessary constraints; they do
not classify nonmonomial cusps.

The local monomial family `(A,B)=(s^m,s^(m+1))` has `C_exc=m-1`, `N=m+2`,
and `d_A=m`, so Theorem B gives `m+2<=m+1`, a contradiction. The local
calculation is consistent with the finite plane control
`(u,v)->(u,v^3+uv)`: that control has source complement `A2` minus its
ramification curve and is not a Keller map from the full source plane.

## Transport-rank candidate and exact open bridge

At a generic fibre, the `d` meridians have transposition roots
`alpha_i=e_a-e_b`. Connectedness gives

~~~text
rank_Q [alpha_1 ... alpha_d] = N-1,
dim ker_Q Q = d-N+1.
~~~

Hurwitz moves and orientation changes act by recorded unimodular column
changes. A smooth tangency cluster of size `e` gives `e-1` equal-transposition
relations, so each transported relation vector lies in `ker_Q Q`. This proves
only the tautological upper bound that their span has rank at most `d-N+1`.

FIRST OPEN BRIDGE: no source-level theorem forces the `T=d-N+2` transported
relations to be independent, or otherwise gives a rank lower bound exceeding
`d-N+1`. A branch-point tree for `A(s)` does not control the global conjugating
paths, so raw untransported edge counting cannot close the route. A genuine
dependence is possible and must either be explained by the same source or be
ruled out using additional retained labels/source algebra.

At mission level, the `Y_a` conclusions remain conditional on an actual finite
map from this particular surface. They do not classify all finite Keller
normalizers or transfer the bound to the general JC2 problem.

## Controls, non-claims, and reopening

The packet correctly keeps the following controls separate: 118/119's bounded
`P=q` reconstruction, 117/120's literal total-degree-two plane classification,
and packet 03's nonfinite affine-in-one-source screen. None supplies the
finite `Y_a` contract or the transport-rank theorem. The result is also scoped
to `a!=0`; no conclusion for `a=0` is asserted.

No CAS or gate run was used in this review. The inequalities and gcd identity
are direct proofs; the Chau import was checked against the cited primary
statement.

REOPENING CONDITION: provide either (i) a source-faithful lower-rank/independence
theorem for the transported tangency relations, with all braid matrices and
retained labels, or (ii) an explicit relation and its source-level geometric
realization. Any use beyond `Y_a` additionally needs a proved source-to-
normalizer contract and all branch components.
