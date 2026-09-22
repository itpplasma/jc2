# Independent Luna review: RED-μ6 profile

Date: 2026-09-22. Review-only note; no author, PLAN, proof-graph, route
ledger, or authoritative file was edited.

## Verdict

**PASS-WITH-SCOPE.** The packet's source-relevant conclusions pass at the
stated actual-source interfaces, with the repairs and boundaries below. The
passport scan itself is only a finite permutation shadow. It does not prove
that a target curve or a Keller source realizes any scanned passport, and it
does not supply P3/joint generation.

The first omitted local hypothesis in the line argument is the extension of
CW (iii) from a smooth tangency (and a transverse node) to a line tangent to
one branch of a node. The extension is elementary: in the local node group

    π_1(B\(β_1∪β_2)) = <m_1,m_2 | [m_1,m_2] = 1>

and a line with branch contacts `i,j` has word `m_1^i m_2^j`. It should be
written explicitly before Lemma T is promoted. Also cite CHAU07-LINECOMP (or
state “no graph component”) at the sentence `N_1≥2`; a degree-one linear
projection would make the component a graph and hence an affine-line
component after a triangular target shear. The target profile already has
intrinsic nodes, so this condition is automatic there. These are local scope
repairs, not counterexamples to the claimed mechanism.

## Freeze and provenance

The requested freeze is

    main@4a5c20c77398dad580c9b52d5eb795b0bd6d5503

(`final-assembly: addendum 8`). The checkout subsequently advanced to
`66af91c31b4587f61e035ac3a61bc032522375b2`, but the packet and reviewed
dependencies below have an empty `git diff` from the requested freeze. The
selected packet/dependency patch digest is
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

Packet SHA-256 values at the freeze:

| file | SHA-256 |
|---|---|
| `README.md` | `0fc6ecdce8501bd13d70d06de52c71b21fa09c8def7f74959261d4ac3263615d` |
| `01-target-and-bridge.md` | `ed940c84b9bad46c4ac993087be519e738ee8ce6057e08b504db487b30b18974` |
| `02-result.md` | `6c8cc2617abebdebebf268e6013a0183a3e2dc785ae92145403d5b2cf87f57d8` |
| `passport_search.py` | `d8777a10a66288c006ab6a802df35826a9dcc49a8ec2d3da5bdb282666d5b302` |
| `line_passport.py` | `f3ed0dbee6394da66adf25c918474ee39f7bf0a91224dcf638e6a0d926b2dd4a` |
| `geometric_test.py` | `9a50bd2ba3afdfd28088cfdb3892323e6464e1b07b34816ce015b328c17d524a` |
| `receipt.txt` | `7055479f62600c00b90e13ef3491e443d85c59d0d1be699668bdd568a15090e9` |

Important dependency SHA-256 values read directly:

| dependency | SHA-256 |
|---|---|
| RED-overlap-credit/02-result.md | `136774f2ee0d9c4ca075a658097d11c27a7ee26625d6e11f7e4b935f81b386ab` |
| RED-two-point-cycle/02-result.md | `ed9da56902a805b337b4560a6f402337f48aacdaa6a040e339d3fd6716bc4c9b` |
| RED-cycle-linking/02-result.md | `5e07341cbe006f408418ecb8ce2355ae9d14999e6f63068857881d88810ee522` |
| CW-two-writings/02-result.md | `9ea6837d47e15ba5e7fbbbb1de73bbed8b3e2800785759f64951913105870ed3` |
| CW two-writings review | `c293b6e01aa9fcb79a1f217370fb0daa5abff512b4eb545ad2787390ede4fc8c` |
| CW follow-up review | `e2dee2dd4c48f0183ed008782cad921f84476209b99b1f02135e4c7efeb06ecd` |
| C/31 | `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0` |
| C/126 review | `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065` |
| C/284 | `0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7` |
| C/285 review | `8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5` |
| C/287 | `ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f` |
| C/288 review | `f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7` |
| C/299 review | `4425574b50598d5951f4529431087f9ece9b330e3ff9b6e191c1548aea179bb4` |
| C/300 review | `0ac4f9f64f38858784c3efbd00e738bfe0764b9a3cae01a5a5f552b119365187` |
| literature registry | `51bafbbf29cf2d227b38107fe7a8ffa0df5c32c35c84133215ee2e8ba445551a` |

## 1. Frame lemma and consumer scope

**Lemma F passes in the C/300 frame.** If the forest edge for the second
node is routed through the actual normal tube of component `C_j`, C/284--285
transports the component retained set, hence its missing set `E_j`, along
that tube. C/126(L) makes the branch missing sets invariant under the local
node group: the branch meridian preserves its own set and the other branch
meridian is trivial on that orbit. Thus both transported node groups lie in
`Stab(E_j)`. For `0<e_j<mu` this stabilizer is intransitive.

This is genuinely same-frame. It does not apply to the loose CC frame, to
independently rewhiskered node permutations, or to an abstract contact graph.
The C/285 review independently confirms that C/284 supplies only the actual
normal-tube connector class, not arbitrary Zariski--van Kampen connectors.

**Theorem P passes as finite evidence.** Replaying `passport_search.py` under
Python 3.14.6 reproduced the packet hash
`423d1148ae9f3793cdaec4a37000152dd1734526b97734a2910c41f70af82ad9` and the
reported counts: in the target profile, dropping only TRANSITIVE gives 9
tube-frame passports (3 leak 0, 6 leak 1) and 12 forest-frame passports (3,
9), while enabling TRANSITIVE gives none. The `mu=7` loose-frame controls
also reproduce. `line_passport.py` and `geometric_test.py` reproduced their
reported hashes and outputs.

The structural reason is source-compatible: C2 meridians are identity for
the `(1,1)` index profile, while C1 smooth-branch meridians are transpositions.
At a C1 intrinsic node the local image is generated by two branch
transpositions, but `n_z=mu-2e_1=0`; a source-budget selection with a common
retained sheet cannot select that point. Every remaining selected local group
fixes that common sheet, so it cannot generate a transitive degree-six image.
The C/287--288 and C/300 consumers therefore cannot close this profile
through the two-node core. This conclusion is conditional on the consumer's
actual source labels and same connector frame; it is not a claim that no
larger core or other consumer exists.

The packet's sentence that the whole cover is a simple six-sheet cover
branched only along C1 is valid after explicitly invoking the reviewed C/299
immersed-source extension and purity for the smooth finite normalization:
there is no codimension-one branch over C2, its meridian is trivial, and the
action factors through `pi_1(A2\C1)`. The packet should add that dependency;
without it this sentence is an unlisted source bridge. A transitive action
generated by transpositions is then `S_6`, but that fact is not a source
exclusion.

## 2. Lemma T: tangent-line deficit

At a generic vertical fibre, C/31 and the profile give one escaping place of
degree 2 and one of degree 1 at each of the `N_1` C1 intersections, and two
degree-one places at each C2 intersection. The affine fibre is smooth and
the generic P-fibre is irreducible by the stated primitivity input. The
degree-six map `\bar Q_a` has finite ramification contribution `N_1`; its
pole ends contribute `6-b_p`. Riemann--Hurwitz gives

    2g-2 = -12 + N_1 + (6-b_p),
    b_p = N_1 - 4 - 2g.                              (T1)

This uses the reviewed CW two-writings local dictionary and not merely a
permutation passport. It also uses the reviewed CI-04 Theorem E at its full
stated scope: pole sections and their orders are constant for every P fibre,
including atypical values. Therefore the tangent-fibre product has the same
`b_p` cycle count.

For a tangent contact of order `i` at a smooth C1 branch, the line meridian
is `m^i`; at a node the local torus word is `m_1^i m_2^j`. Every nontrivial
branch meridian in the profile is a transposition (C2 is identity). Relative
to the generic `N_1` factors, a simple tangency saves at least one factor and
a bitangency or order-four contact saves at least two. A product of `k`
transpositions in `S_6` has at least `6-k` cycles, hence

    b_p >= 8-N_1       (simple tangent),
    b_p >= 10-N_1      (bitangent/order-four).

Combining with (T1) gives `N_1>=6+g` and `N_1>=7+g`, respectively. The
independent oracle rechecked the RH algebra, factor-count inequalities, and
short S6 cycle bounds. The packet's exhaustive line table additionally
shows the sharp `N_1=5` generic/tangent failure and `N_1=6` simple-tangent
survival but bitangent failure.

Two scope repairs are required in the prose:

* CW (iii) explicitly states the smooth tangency and transverse-node cases;
  the tangent-node word used above is an elementary local extension and must
  be stated, not silently attributed to CW.
* The opening `N_1>=2` needs the no-graph input (CHAU07-LINECOMP, or the
  target's `N_1>=1` intrinsic-node hypothesis). The conclusion is otherwise
  valid for the actual profile. The displayed general `rho_i`/
  `rho_i^(2)` formula was not independently reviewed and should remain
  AUTHOR-PROOF.

The earlier RED-overlap-credit review correctly labels its Proposition 5
generic-line inequality AUTHOR-PROOF/novelty-unverified, with a minor `a=0`
proof omission repaired by swapping coordinates. Lemma T is not being
promoted as a consequence of an unreviewed novelty claim: the calculation
above is independently reconstructed from RH, CW, and Theorem E. It remains
a necessary line-data constraint, not an exclusion of the residual class.

## 3. Theorem G and Corollary E1

Theorem G(i) is valid: for a defining equation `c_j` of the other component,
`c_j\circ\phi_i` has degree equal to the finite intersection number, so the
finite number 2 lies in the degree semigroup of each component.

For G(ii), when the one-place degree pair is coprime and `m_i=1`, the
projective closure has degree `e` (after ordering `d<e`) and infinity branch
parametrization with characteristic exponents `(e-d,e)`. Thus

    delta_fin = (d-1)(e-1)/2.

The filtration of `C[t]` by pole degree gives
`#(N\S)=dim_C(C[t]/C[p,q])=delta_fin`; since `<d,e>` is contained in `S`
and has exactly the same gap count, `S=<d,e>`. Consequently `2 in S`
forces `min(d,e)<=2`. This proof needs the recorded one-place and coprime
hypotheses; the packet's random computations are only controls.

For G(iii), after an affine source change a degree-two element is `u=t^2`.
Since `C[t]=C[u]\oplus tC[u]` and the coordinate ring contains `C[u]`, its
odd part is an ideal `t(h(u))`; hence

    C[C_i]=C[u,v],  v=t h(u),  v^2=u h(u)^2.

The only identifications are `t` and `-t` at nonzero roots of `h`; simple
nonzero roots are ordinary nodes, while a root at zero would violate
immersion. This establishes the hyperelliptic-nodal reduction in the
profile's immersed nodal scope. The degree-two element is the restriction
of the other component equation, up to affine normalization.

Corollary G1 and E1 follow: when the degree-six coordinate is below
`2N_1+1`, it has the form `P(u)`; a cubic `P` has a critical value giving
two contacts (or higher contact at a double/zero critical point). Lemma T
then excludes all `m_1 min(d,e)=6` cases with `N_1>=3`. The later
Abhyankar--Moh sentence narrowing the `N_1<=2` residual is explicitly not
reviewed and must remain conditional.

## 4. Marked example

The exact pair is source-independent target geometry, not a Keller
realization. The supplied geometric script and the standalone oracle both
verify:

* C1 is immersed and has four ordinary nodes from the squarefree nonzero
  roots of `h(t^2)=2t^8-6t^4+3`;
* C2 is the stated nodal cubic of type `(2,3)`;
* `c_2\circ\phi_1=t^2-8\sqrt3/9`, giving two finite intersections;
* both intersections are smooth and transverse, and the Chau leading data
  agree;
* `x=P(t^2)` has two vertical bitangent members with contact exactly two at
  both parameter points.

The exact outputs are the packet hash
`8ab1b67d4c76f71cd65069ac19e7a2d0dc0e6bbd07014d3188bdbb1f71b2aaea` and the
independent oracle receipt in this directory. Under the actual Keller
profile, Lemma T plus Theorem E gives generic `(b_p,g)=(2,0)` and the
bitangent gives at least four cycles, so the example is excluded. This is a
valid exclusion of this marked target-divisor configuration only; it is not
an exclusion of the `mu=6` profile or its residual class.

## 5. Status separation and consumer boundary

Reviewed/pass inputs consumed here:

* C/31 local retention/Euler, C/126 branch separation, C/284--285 actual
  tube-frame transport, C/287--288 weighted source budget, C/299 immersed
  extension, and C/300 forest source-Euler consumer, each only at its
  recorded scope;
* CW two-writings follow-up and CI-04 Theorem E, including atypical-fibre
  pole partition constancy.

Author or conditional inputs not promoted by this review:

* RED-overlap-credit's leak bound/closing-edge source control and P3
  generation;
* the general `rho` tangent formula;
* the recalled Abhyankar--Moh residual classification;
* any arbitrary based-core producer, simple-cover realization, or complete
  Keller source for the marked example.

The surviving first open implication is therefore the packet's residual
source problem: exclude an actual `mu=6` Keller source with the profile and
the hyperelliptic-nodal/line-degree restrictions of §6, beginning with the
small `(6,12)+(2,4)` candidate. No passport enumeration or marked target
example closes that bridge.

No full repository gate or Lean run was performed. No commit, staging, or
push was performed.
