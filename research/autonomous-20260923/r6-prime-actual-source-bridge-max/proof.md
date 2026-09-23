# Actual-source entrance for the signed prime-companion cap

23 September 2026. **AUTHOR REPAIR; fresh independent review required.**
Owner: Astra Max, after the Low packet's actual-source composition failed
review. Exact base revision, input hashes and worktree patch are in
`freeze.json` and `inputs.json`. No authoritative status is changed here.

This repairs one source-to-contract implication. The signed cap arithmetic
in Theorem P of `../r6-prime-signed-consumer-low/proof.md` is reused only at
the conditional scope passed by its fresh Luna review; it is not re-audited
or enlarged here. The missing dependency is the later, independently
reviewed, infinity-free SP1/SP3 producer, followed by the reviewed CAP-SI
contract extension. The old source-extension review alone was insufficient
as a reference for that composition.

## 1. Exact implication and original carrier

**Theorem A (actual entrance).** Let a polynomial Keller map
`F=(P,Q):X=A2_C -> A2_C` have field degree `mu>1`. Suppose its complete
reduced nonproper divisor `C` is irreducible, has a finite birational
polynomial normalization

    nu:A1 -> C,    t |-> (p(t),q(t)),
    deg p=4, deg q=2s,    s>=5 odd,

and intrinsic finite branch excess

    I=sum_beta(mult(beta)-1)=1.

In the literal normalized end coordinate `u=q^(-1/(2s))`, let `j` be the
first odd exponent of `u^4 p`, and assume `1<=j<4s`. Then the same actual
source supplies the full smooth one-prime residue-one marked-cap contract
of CAP-SI and Bridge B, with actual end

    J=C_(2,a)(T(2,s)),    a=4s-j>0,
    c_inf=a+2s-3,        B_cap=2a-c_inf=2s+3-j.

In particular every such hypothetical source supplies one common
compactification and level collar, all retained end pieces, and a specified
missing normal-disk cap whose filling is the original source `S3`. Its
actual cap meridian satisfies

    pi_*(m_M)=e m_1,
    pi_*(lambda)=-ell_1-c_inf m_1,                       (A1)

where `mu=2e`, `e>=2`, and `(m_1,ell_1)` is the positive meridian and
preferred longitude of the literal target cable. On the distinguished
lifted cable component its primitive fibre is

    h_*=(B_cap/G)m_M-(e/G)lambda,
    G=gcd(e,B_cap),                                    (A2)

with the usual `G=e` convention at `B_cap=0`. The complete covering
decomposition and every actual retained filling are those of Bridge B
Section 4, not a replacement chosen from their numerical invariants.

**Corollary C (composition with the already reviewed conditional P).**
For every odd prime `s>=5`, no source in Theorem A has
`j=2s+1` or `j=2s+5`. Hence the actual `(4,14), I=1` sectors `j=15` and
`j=19` are excluded at every normal index. No cusp cutoff is required.
This corollary is an author-level repaired composition until independently
reviewed. It does not exclude the remaining `(4,14)` end levels.

All maps are kept on

    R=C[P,Q] subset S=C[x,y], L=Frac(S),
    A=integral closure of R in L,
    X=Spec S -> Y=Spec A -> Spec R.

The lowercase curve parametrization is not a new Keller pair. The retained
and missing labels, cover, and connector are those of this original finite
normalizer. The decisive plane inputs are its full source `S3` boundary
and the reviewed plane-source Euler and branch-separation identities.
Nothing here transfers to the three-dimensional control.

## 2. Exact reviewed dependencies and what each produces

The following are theorem statements at their recorded review scope, not
inferences from their presence in the repository. `inputs.json` pins every
listed proof and review.

1. **SP:** `research/coord-20260922/bb1-r6-sp-producers/proof.md`, Sections
   1--2, with `bb2-r6-sp-composition-review/review.md`, Sections 1--2 and 5.
   For a complete irreducible A1-normalized actual divisor with `I=1`, at
   **every** infinity type, it supplies `mu=2e`, `e>=2`, smooth actual `Y`,
   exactly one omitted `M=A1`, residue degree one, and `Y-M=X`. It also
   supplies SP4, although the nonprimitive cap construction does not need
   global fibre centrality. Its node-free alternative is already excluded.
   The review expressly says the marked cap is a separate CAP-SI consumer.
2. **SI:** `research/coord-20260922/w7r3-r6a-cap-si-scope-audit/proof.md`,
   Sections 1--3, and `review-opus/review.md`, Sections 1--2 and 4. Given
   SP1/SP3, actual C/201--202 and C/126, and normalization degrees
   `(m'r,m's)`, it constructs the full marked cap on that source. All its
   compactification and collar clauses are independent of the coprime
   degree frame. Its Lemma A' constructs the literal cable when
   `gcd(m',j)=1`. Its review leaves SP1/SP3 as inputs; SP supplies them here.
   The two inherited qualifications are `2<=r<s` and positive `a`.
3. **RC:** the relative marked-collar proof
   `R1-TUBE/slack-one-445e31a3-astra/03-marked-collar-repair.md`, with its
   `review-marked-cap-3bacfcbf/review.md`, and the independently reconstructed
   source contract in `review-cap-contract-second-20260921-db811329/review.md`.
   These establish the common level flow, fixed corner, relative normal
   bundle, and specified source-sphere filling at their original scope.
   We use the coprime-free clauses identified and reviewed in SI; we do
   **not** import RC's coprime Lemma A or its global-fibre divisibility.
4. **BB:** `SI-stein-trace/bridge-b-astra/proof.md`, Sections 0--4, with
   `review-luna-20260922/review.md`. This consumes that literal cap and
   the two-pair cable. It gives (A1)--(A2), regular retained fillings, and
   the full source-star decomposition, including negative `B_cap`.
5. **P:** `../r6-prime-signed-consumer-low/proof.md`, Theorem P, at exactly
   the conditional scope passed by `review-luna/review.md`. No statement
   from its failed actual-source Theorem C is imported.

For the actual-source inputs, C/201--202 supplies the finite normalizer,
unchanged source, no isolated omissions, and full source-infinity boundary.
C/126 and SP's reviewed composition apply at that actual-source scope.
The older `review-luna-full-8037da93` failure concerned invoking the cap
without these later adapters; it is retained as the reason this explicit
composition is necessary.

The predicate match is exact: here `m'=2`, `r=2`, the companion exponent
is the same odd `s`, `gcd(r,s)=1`, `gcd(m',j)=1`, and `a=4s-j>0` by the
displayed hypotheses. No upper bound on arbitrary `j`, no SP1/SP3 theorem
at `I>=2`, and no new global meridian rewhiskering is assumed.

## 3. Reconstructing the same-source compactification and collar

SP uses the actual complete divisor, so it retains every finite branch and
contact, and gives exactly one global omitted component. Its infinity-free
conclusions are smooth `Y`, `M=A1`, `Y-M=X`, normal index `e`, normalized
residue degree one, and `mu=2e`. These are precisely SP1/SP3 in SI.

For clarity, the following reconstruction records the geometric objects
behind that predicate match. Normalize `P2_target` in `L` and resolve only
over target infinity. This leaves the smooth finite open `Y` unchanged.
Resolve the reduced infinity boundary and the closure of `M`, and separate
all retained ends by further blowups over target infinity. On the resulting
smooth projective surface `V`,

    bar_pi^(-1)(A2_target)=Y,
    B_infty=V-Y,
    D=V-X=B_infty union Mbar.

Since `M=A1`, the normalization of its projective closure is `P1` with
exactly one point outside `M`. Embedded resolution makes `Mbar=P1` smooth
and transverse to `B_infty` at that one point, away from boundary crossings.
Residue degree one identifies the normalized end with the end of `C`, so
the pole orders there are exactly `(4,2s)`, without a residue multiplier.
All blowups are outside `Y`; no finite retained/missing intersection or
contact is removed. Every retained end remains marked and separated.

The full divisor `D` is the boundary of the same original `A2`. Comparing
`V` with `P2_source` by a common resolution uses only point blowups outside
that open plane. Full reduced-boundary blowups preserve the outer plumbing
boundary: at a smooth boundary point they add the exceptional leaf, and
at a crossing they insert the exceptional vertex. Thus the boundary of
a regular neighborhood of the entire `D` is the actual oriented `S3`.
This uses the reviewed source-boundary argument, not a determinant test.
The surface factorization premise was also checked directly in the primary
[Stacks Project, Lemmas 54.17.1--2](https://stacks.math.columbia.edu/tag/0C5Q):
both statements and their proofs were read on 23 September 2026. Here the
surfaces are smooth, proper, and birational over `C`; resolution can be
taken outside their common open `X`.

At the unique corner choose axes `B_infty={u=0}`, `Mbar={w=0}` and
`Mbar^2=-b`. The reviewed local integration and adjunction, which use
`dP wedge dQ` with generic normal order `e-1`, give

    Q=u^(-2s),
    P=u^(-4)(A0(u)+u^k w^e),
    A0(0)!=0,    k=eb+2s+3.                             (3.1)

Projective regularity forces `k+2s-4>=0`; consequently `P/Q` is uniformly
small on a sufficiently small entire product corner. Choose the positive
homogeneous target exhaustion used in RC, equal to `|Q|^2` there. If
`Sigma` is a sufficiently large level, its actual inverse `W=pi^(-1)(Sigma)`
is smooth and compact. On every SNC boundary chart its logarithm has the
same principal part as a plumbing exhaustion:

    -2 sum_i a_i log|u_i| + (smooth function),    a_i>0.

Choose the plumbing metric equal to that exhaustion on the entire marked
corner. The difference of the two logarithmic exhaustions vanishes there.
The RC level-flow construction is therefore the identity on the whole
`(u,w)` corner; it also preserves every separated retained end. This is
the same-carrier comparison `W ~= boundary N(B_infty)` relative to all
marked ends. It permits no extra normal twist.

At fixed small `|u|=epsilon`, the literal target tube is

    (u,eta) |-> (u^(-4)(A0(u)+eta),u^(-2s)).             (3.2)

For equal target `Q`, the root ratios are `zeta^(2s)=1`. Ratios other than
`+1,-1` separate at the nonzero constant term. The ratio `-1` separates
at the first odd coefficient, by `2a_j u^j+O(u^(j+1))`. Choose an integer
`m` with `k+em>j`, then choose `rho=epsilon^m` and tube radius
`delta=epsilon^k rho^e` below the actual separation bound. Properness and
finite-map component separation identify its missing inverse component as

    |u|=epsilon, |w|<=rho,    eta=u^k w^e.               (3.3)

Its degree is `e`. All other inverse components are the actual retained
tubes. Their total sheet count is `mu-e=e`; an individual retained
longitude orbit may have more than one sheet. We do not split these
orbits into fictitious degree-one solid tori.

## 4. The specified cap and literal cable framing

Let `Delta` be `Mbar` minus its infinity disk. It is a closed disk. Its
normal disk bundle is chosen to agree with (3.3) along its boundary
collar. Restoring every retained tube first, attaching this bundle replaces
`S1 times int(D2)` in `W` by `D2 times S1` on the same torus `T_M`.
The resulting manifold is `boundary N(D)=S3` from Section 3. Every finite
retained/missing intersection is inside this bundle and remains restored;
it does not puncture `Delta` or remove an end piece.

Write `h0` for the positive `w`-circle and `d0` for the positive `u`-circle
on `T_M`. The finite-disk normal frame has transition `w_f=u^b w` up to
a unit of zero winding. The actual inserted solid-torus meridian is

    m_M=h0,    lambda=d0-b h0.                          (4.1)

The common level flow fixes both coordinates, so this is the literal
attaching slope, not a post hoc choice. If `N` is `W` with the missing
end tube removed and all retained tubes restored, then

    N(lambda)=S3_source,    N(m_M)=W.

The inserted solid torus has a core knot `K_cap` in that source sphere.
Thus `N` is its actual exterior. The two slopes have distance one, so
`W=S3_n(K_cap)` for its resulting integral surgery coefficient `n`.
The relative disk-bundle construction is precisely the CAP-SI trace
attachment; no classification of an abstract filling is involved.

For the cable recognition, use SI Lemma A' on the moving centres

    A_t(u)=(1-t)A0(u)+t(A0(0)+a_j u^j).

The separation just proved is uniform in `t`: the first odd coefficient
is unchanged. SI's relative moving-disk vector field therefore fixes
both `Q` and the labelled `eta` and identifies the literal end with the
two-pair model. Since `gcd(2,j)=1`, that model is
`C_(2,4s-j)(T(2,s))`. Its fibre on the original small tube is

    h_C=h_eta-j m_1,

where `h_eta` is one negative `u` turn with `eta` fixed and `m_1` is the
positive complex `eta`-circle. The companion's preferred-longitude
convention is kept by this relative isotopy. In particular no coprime
monomialization of the original `(4,2s)` end is used.

The literal equation (3.3) now gives

    pi_*(h0)=e m_1,
    pi_*(d0)=-h_eta+k m_1,
    pi_*(lambda)=-h_eta+(2s+3)m_1.                     (4.2)

The BB writhe conversion reads

    h_eta=ell_1+(c_inf+2s+3)m_1,
    c_inf=2(s-1)+(a-1)=a+2s-3.

Substitution in (4.2) proves (A1). Equivalently,
`h_C=ell_1+2a m_1`; its action on the missing meridian `e`-cycle is the
power `B_cap=2a-c_inf`. Centrality is used only on its transitive
**cable-component** orbit. BB then gives primitive fibre (A2), with
the signed numerator `B_cap` retained. No centrality of the entire
iterated-knot group or global fibre-degree assertion is inserted.

Drill all actual retained tubes again and take the entire inverse image
of the cable/companion torus. This recovers a genuine finite cover of the
whole target exterior, of degree `mu=2e`. Restore all actual source
fillings, including (4.1), to obtain the same `S3`. BB Section 4 then
applies exactly: the incidence graph is a tree; every purely retained
cable component becomes a solid-torus leaf; all companion covers remain;
and each has its actual edge map and all adjoining retained leaves.
This supplies every full-piece premise of conditional P. It proves
Theorem A.

## 5. Signed `(4,14)` check and composition

The following table checks the two requested entrances directly in the
literal frame; it is exact arithmetic, not a separate source model.

| degree pair | j | a | c_inf | k-j | pi_*(lambda) | B_cap |
|---|---:|---:|---:|---|---|---:|
| (4,14) | 15 | 13 | 24 | eb+2 | -ell_1-24 m_1 | 2 |
| (4,14) | 19 | 9 | 20 | eb-2 | -ell_1-20 m_1 | -2 |

For general prime `s>=5`, the two stated levels give `a=2s-1` or `2s-5`,
both positive, and `B_cap=+2` or `-2`. Thus `B_cap!=0` and
`gcd(e,B_cap)<=2` for every `e>=2`. The already reviewed conditional
Theorem P applies to the exact cap just constructed and gives a
contradiction. At even `e`, the signed orders are `+1` and `-1`, hence
regular fillings; no exceptional cone is inserted in these cases.
This proves Corollary C as an explicit repaired composition.

## 6. Controls, novelty and remaining scope

The nine-sheet SI end-action control is a target cover/cap package, not
an actual original-plane `I=1` source. It does not supply SP's `mu=2e`
and `Y-M=A2` conclusion. A globally etale control on `C* times C` has
the wrong original source and cannot supply the plane source Euler
identity or the full `S3` boundary. The three-dimensional control lacks
the plane branch and surface-boundary inputs. None is contradicted.
The explicit `(4,14)` polynomial-curve witnesses in the Low packet and
their independently checked literal exponents still exist; they are
not Keller sources and are consistent with this exclusion.

An arbitrary meridian twist of the cap is also excluded as a proof move:
replacing `lambda` by `lambda+r m_M` would change its image by `re m_1`.
The fixed common `(u,w)` collar and normal transition in (4.1) fix `r=0`.
Likewise, the compactification cannot discard finite retained/missing
contacts or any companion cover. Sections 3--4 keep them all.

The mathematical content added here is the explicit actual-source
composition at the requested larger degree profile. Its ingredients
already had reviewed all-degree scopes; it is not a new compactification
classification. The Low packet's conditional P and Claude's broader
author packet are preserved unchanged. No proof is claimed for `I>=2`,
several missing primes, singular actual `Y`, reducible support, deeper
iterated cables, the other `(4,14)` levels, or unrestricted JC2.

The next checkpoint is fresh independent review of SP -> SI -> BB -> P,
especially the later infinity-free SP producer, literal collar/longitude,
and complete sheet and filling retention. No numerical scan is needed to
verify this geometric implication, and none substitutes for that review.
