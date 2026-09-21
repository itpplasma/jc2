# Frozen independent reconstruction: the two-block universal theorem

**Verdict: PASS AT EXACT SCOPE.** This verdict concerns the **Two-block theorem
and its proof in sections 1–4** of the frozen note, for arbitrary polynomial
coordinate degrees, including noncoprime degrees. It does not certify the
whole note's later canonical/quartic applications or unrestricted JC2.

**Review identity:** GPT-6 Astra Pro, separate nonauthor session, 21 September
2026. The frozen note also credits GPT-6 Astra Pro. This is additional
session-independent, same-model reconstruction, **not a fresh Luna Max review
and not the repository's required promotion gate**. The present session did
not author or modify the frozen candidate. No model identity is relabelled.

**Delivery status: NOT PUSHED.** No GitHub write/commit action is exposed by
the connector tools available in this session. The complete new-file patch
is supplied separately. No author proof, PLAN, graph, or other worker's
file was edited. Actual remote commits by this session: **none**.

## 1. Selection, immutable freeze, and authority

Initial main resolved through the GitHub connector:
`41532917e118acf92b36458a76da0586e16f6b2e`.

Frozen source commit:
`9bb6e5951cd4a5c24a2dcc872dfa319e6d46c697`.

Frozen source path:
`research/frontier-global-20260920/C/two-block-cyclicity-quartic-rigidity-20260921.md`.

Frozen Git blob: `c0db4deef5491452fbf03d0f6ffdd747de8fdc44`.
The provenance record identifies the author's original checkpoint as
`a09ec8084be7f337a3b63ac5fc70ccdad94c17c6`. Git blob identity is the proof
freeze; no uncomputed local SHA-256 of the author file is claimed.

The live queue and tree were inspected before selection. Torsion/42 section
6 was rejected as a review target after finding the existing C/286 negative
review. C/290 already covers the all-coprime canonical parallel-slice
application, not this arbitrary-polynomial noncoprime universal theorem.
C/298–301 separately cover protected noncoprime families; they do not assert
the selected unrestricted-family theorem. The concurrent independent review
reservation is for `ir-collision-9bb6e595-astra`, not this candidate. No
remote reservation could be posted without write tools; the local lane name
is unique. The review does not claim an exclusive lock.

AGENTS, PLAN, the target, workflow, relevant graph slices, route controls,
and literature/novelty policy were read. `freeze.json` distinguishes the
candidate, consulted scope records, and controls. A citation to an existing
review below is not a claim that this session has re-reviewed its full
ancestor chain. Such source applications remain conditional in this packet.

## 2. Original problem, stated before the candidate's reasoning

For **every** `P,Q in C[x,y]` with
`P_x Q_y - P_y Q_x = kappa in C*`, the repository target is to construct
`g1,g2 in C[r,s]` and establish separately

    g1(P(x,y),Q(x,y)) = x,
    g2(P(x,y),Q(x,y)) = y,
    P(g1(r,s),g2(r,s)) = r,
    Q(g1(r,s),g2(r,s)) = s.

There are no degree, genericity, properness, or birationality hypotheses on
this target. The alternative is an exact noninvertible characteristic-zero
Keller pair. A curve-complement theorem, by itself, supplies neither result.

The candidate's letters `p,q` are **normalization coordinate polynomials of
a plane curve**, not the original Keller pair `P,Q`. Its projection degree
`N = [C(t):C(p)] = deg p` is not the Keller source degree
`mu = [C(x,y):C(P,Q)]`.

### Exact selected theorem

For every triple `p,q,m in C[t]`, with `p` monic and

    K = C(p),  E = C(t),
    K(q) = E,
    [K(m):K] = 2,

let

    D = image((tau,t) -> (tau,p(t),q(t)+tau*m(t))) subset C^3,
    Y = C^3 minus D.

Then `pi1(Y) = Z`.

The field-degree premise implies that `p` is nonconstant and
`N = deg p = 2k`, `k >= 1`. The theorem concerns the **entire affine
parameter line** and the entire incidence complement. It does not concern
an exact-gcd parameter open, a single member, a reduced number of formal
infinity directions, a freely assigned finite permutation representation,
or an asserted affine-plane source realization.

## 3. Dependency-complete reconstruction

The following proof reconstructs sections 1–4 without importing a
canonical conductor theorem, a special-infinity member adapter,
Oka–Sakamoto, Hattori, or any JC2 implication.

### 3.1 Finite incidence, full projection degree, and a good fibre

The ring `C[tau,t]` is finite over
`C[tau,p(t),q(t)+tau*m(t)]`: adjoining `t` suffices, and `t` satisfies the
monic equation `p(t)-u=0`. Thus the incidence map is finite onto its closed
image. Its image has dimension two, is irreducible, and is a hypersurface
in `C^3`.

Characteristic zero gives separability. On a nonempty open subset of the
`u` line, `p(t)=u` has `N` distinct roots. Because `K(q)=E`, the `N`
embeddings have distinct `q` values on a further nonempty open. The degree
two intermediate field `K(m)` has two embeddings over `K`, each extended
by exactly `k=[E:K(m)]` embeddings of `E`. Consequently, after deleting
another finite set of `u` values, the `m` values are exactly two distinct
numbers `a,b`, each repeated on `k` roots. This is a statement about all
`N=2k` actual conjugates, not a rank-two truncation of them.

Choose one `u0` in the intersection of these opens. Denote the corresponding
root blocks by `A,B` and their `q` values by `q_i`. The full fibre `tau=0,
u=u0` has `N` distinct punctures.

### 3.2 Literal product coordinates and based factor inclusions

Inside the whole affine plane `u=u0`, the removed set is

    v = q_i + a*tau   (i in A),
    v = q_j + b*tau   (j in B).

The map

    X = v-a*tau,  Z = v-b*tau

is an affine linear isomorphism, since `a != b`. It identifies the
complement with

    (C minus {q_i : i in A}) x (C minus {q_j : j in B}).

In particular its group is `H = F_k x F_k`. This is not an abstract
product fingerprint: the two projections and both factor markings are
specified by actual coordinate functions. The product formula for the
fundamental group is Hatcher, Proposition 1.12, p. 34; it also follows
directly by projecting loops and homotopies to the two factors.

Use one common basepoint in the vertical fibre `tau=0`. Choose a standard
system of based positive meridians for all its distinct punctures. An
`A` meridian projects to a meridian in the `X` factor and to a null loop in
the `Z` factor; in the latter, the point it circles is not removed.
Conjugation by its projected approach path does not change nullity. After
forgetting the other punctures, these `A` meridians generate the first free
factor. The analogous assertion holds for `B`. Thus the single vertical
fibre realizes the **marked** factor subgroups in this one common frame.

### 3.3 The entire generic fibre surjects onto pi1(Y)

The norm polynomial

    f(tau,u,v) = Res_t(p(t)-u, v-q(t)-tau*m(t))
               = v^N + a_(N-1)(tau,u)*v^(N-1) + ... + a_0(tau,u)

is monic in `v`. It is squarefree on the selected fibre, so its
`v` discriminant is a nonzero polynomial in `(tau,u)`.

On the complement `B0` of this discriminant in `C^2_(tau,u)`, the
projection from `Y` is a locally trivial bundle of `N`-punctured complex
lines. Local trivializations follow by continuously separating and moving
the distinct roots in small disjoint disks.

There is a continuous section over **all** of `C^2`:

    v = 2 + sum_(j=0)^(N-1) |a_j(tau,u)|.

For a monic polynomial every root has modulus less than this number.
For example, for `R=2+sum |a_j|`, the lower terms on `|v|=R` have total
modulus at most `(sum |a_j|) R^(N-1) < R^N`. The section therefore avoids
`D`, even at discriminant parameters, and is defined on a contractible
base.

An arbitrary loop in `Y` can be perturbed, fixing its basepoint, off the
inverse image of the discriminant. This inverse image is a complex
algebraic subset of positive codimension in the smooth manifold `Y`;
stratified general position for a one-dimensional loop avoids its
real-codimension-at-least-two strata. No assertion that arbitrary
*homotopies* avoid this set is needed.

For the punctured-line bundle, homotopy lifting shows that its group is
generated by the image of a fibre group and the section's lifts of base
loops: after removing a section lift, the projected loop is nullhomotopic,
and its nullhomotopy lifts to a fibre loop. In `Y`, every section lift
contracts using the same section over `C^2`. Hence the chosen fibre group
surjects onto `G=pi1(Y)`. As that fibre lies in the product slice of 3.2,
there is also a surjection `H -> G`.

Let `N_A,N_B` be the images of the two factors of `H`. They generate `G`,
commute with each other, and are both normal in `G`. Normality follows
from the surjection and normality of the factors in the actual direct
product; it has not been inferred from a permutation partition.

### 3.4 An actual base loop fuses the two normal images

Restrict to `tau=0` and remove all the finite exceptional `u` values used
above. The root cover of `p` is connected: its total space is the complex
`t` line with finitely many points removed. Its monodromy is therefore
transitive. It preserves the two blocks defined by the intermediate field,
so some actual loop in this punctured `u` line interchanges them. One
could also use the full `N`-cycle at infinity; no unproved classification
of polynomial monodromy is needed.

Transport along this loop is an actual motion of the `q` punctures. It
sends each positive based meridian to a conjugate of the meridian at the
transported root. The conjugating word lies in the **same vertical-fibre
group**. The section lift of the base loop contracts in `Y` by 3.3, so
in `G` an original `A` meridian equals a conjugate of a `B` meridian,
and conversely.

Since `N_B` is normal, every such conjugate still belongs to `N_B`.
The `A` meridians generate `N_A`, giving `N_A subset N_B`; the reverse
inclusion follows identically. Consequently

    N_A = N_B = G,  and  [N_A,N_B]=1,

so `G` is abelian. This is the decisive based argument. It uses neither
independent rewhiskering of a generating tuple nor a guessed source tube.
An abstract automorphism swapping two factors would not suffice: the
section supplies actual relations in this same group.

### 3.5 Infinite cyclic, not merely abelian or finite cyclic

Here is a direct replacement for an unexpanded appeal to the hypersurface
`H1` theorem. The irreducible hypersurface `D` has a connected smooth
locus. Positive meridians at its smooth points are conjugate, by transport
along paths in that locus and small normal-circle tubes. Every puncture
of the selected good fibre is such a smooth transverse point, and their
meridians generate `G` by 3.3. Since `G` is abelian, it is generated by one
positive meridian and is cyclic.

Let `f_red` be a reduced irreducible equation for `D`. The map
`f_red:Y -> C*` sends a small positive meridian to winding number one.
Thus the cyclic generator has infinite order, proving `G=Z`.

This proof also handles `k=1`. It does not require every specialized
parametrization to remain birational; special resultants can have repeated
factors even when the full incidence support is irreducible.

**No bad bridge was found in the selected theorem.** None of these steps
assumes the missing JC2 source implication.

## 4. Exact obstruction to extending the verdict to an arbitrary member

Consider the actual polynomial data

    p=t^4,  q=t^8+t^5,  m=t^2.

They satisfy every premise of the selected theorem:

    (q-p^2)/p = t,
    K(m)=C(t^2),  [K(m):C(t^4)]=2,
    [C(t):C(p)]=4.

The displayed coordinate degrees are `(4,8)`, not coprime. All parameters
are nevertheless birational: after the invertible target shear
`w=v-u^2`, the pair is `(t^4,t^5+tau*t^2)`, of degrees 4 and 5 with
nonzero leading coefficients for every `tau`. Its normalization degree
therefore divides both 4 and 5 and equals one.

By the reconstructed theorem, the full family complement has group `Z`.
But its initial member is carried by the same shear to

    u=t^4,  w=t^5,  hence w^4=u^5.

Its complement is nonabelian. To check the geometric adapter to the
standard knot-group calculation, use positive weighted scaling
`(u,w) -> (lambda^4*u,lambda^5*w)`. Each orbit away from the origin meets
`S^3` once, because its squared norm is strictly increasing from zero to
infinity. This gives a deformation retraction of the complement onto the
complement in `S^3` of the curve's link. On the link,
`u=r^4*exp(4i theta), w=r^5*exp(5i theta)`, where the single positive
`r` satisfies `r^8+r^10=1`. It is the standard `(4,5)` torus knot on a
Clifford torus. Hatcher's Example 1.24, pp. 47–48, applies at these exact
coprime positive exponents and gives

    pi1(C^2 minus Gamma_0) = <a,b | a^4=b^5>.

For a finite nonabelian certificate, map `a` to `(1234)` and `b` to
`(12345)`. The relation is satisfied and the images do not commute;
the independent checker also finds that they generate `S5` of order 120.

Therefore the source-independent implication

    pi1(full family complement)=Z
        => pi1(every individual member complement)=Z

**FAILS**, even when every member is birational. This is a control against
an overextended application, **not a counterexample to the frozen theorem**.

The missing protected hypothesis is explicit. At the initial finite cusp
the embedded local ring is `C[[t^4,t^5]]`; the actual original ring
`C[[t^4,t^8+t^5]]` is the same ring. Its semigroup has gaps
`1,2,3,6,7,11`, so `t^2` does not belong to it. The chosen direction is not
a legal finite-local protected direction. Birationality alone does not
preserve the original singularity profile.

This is not an actual Keller source or a JC2 counterexample. It proves
only that a proposed intermediate lemma quantified over all such
polynomial families cannot omit its member-transfer hypotheses.

## 5. Required controls: what they do and do not test here

**C/285 S3 rewhiskering.** The pair `(12),(23)` generates `S3`; conjugating
only the second by `(13)` makes both entries `(12)`, leaving order two.
The checker reproduces this and confirms that simultaneous conjugation
preserves the order-six image. It invalidates arbitrary connector
realignment, not step 3.4, where the factor images are normal in one
already constructed quotient and the actual base loop supplies relations.

**C/295–296 polynomial local-core control.** The actual discriminant curve
of `z^5+z^2+az+b` has tube image `S2 x S3` in its root action; allowed
independent tube rewhiskerings can put all finite local images in `S4`
fixing the fifth sheet. The divided difference, discriminant, squarefree
collision polynomial and group orders `12,24,120` were independently
recomputed. The control refutes the universal EVERY-connector generation
claim, not existential generation or JC2. The selected theorem instead
uses a literal product slice and contractible base loops in the full
universal space; it makes no Keller retained-tube claim.

**C/277 actual N-sheet controls.** The checker recomputes the nonbirational
non-exact-power example, the strict contact-degree inequality, and the
rank-two evaluation on three roots of a genuinely squarefree four-point
fibre. The proof here retains `N=deg p=2k`; the two slope values are not
substituted for two sheets. In the nonbirational example `K(q)=E` fails.
For `p=t^4+t`, `m=t^2` generates the entire degree-four extension, not a
quadratic intermediate field. These are not counterexamples satisfying
the selected theorem's full premises.

**Protected shear-only example.** The exact original infinity-ring jet
calculation for `(p,q)=(t^4+t,t^6+(3/2)t^3)` gives
`W=span(1,p)`. The checker uses the literal series at certified conductor
cutoff 14; cutoff 7 falsely accepts `t^2`, and a mutation detects this.
No direction in the actual shear-only space has the required degree-two+intermediate field. This blocks an automatic direction producer. The
particular calibration is already excluded elsewhere; it is not evidence
for a Keller counterexample or for a universal impossibility of other routes.

**C/99 reducible marked-product control.** Its two actual mixed-color
meridians have a nonidentity commutator with matrix
`[[17,-4],[-4,1]]`, independently recomputed here. It blocks inferring a
marked product from separate component root maps. It does not satisfy
the literal two-parallel-block affine-coordinate product of step 3.2.

**Dropped group hypotheses.** With both factor images equal to `S3`,
normality and fusion alone do not imply abelianity. With `S3 x S3`,
normal commuting factors and a swapping automorphism do not imply the
fusion relations. Both are checked independently and match the two
indispensable hypotheses used in step 3.4.

**Exceptional members.** For `p=t^6,q=t^2+t^3,m=t^3`, the selected theorem's
premises hold. At `tau=-1`, the normalization degree becomes two and the
resultant is `(v^3-u)^2`. This is a valid universal-family input, not a
counterexample to the theorem. It confirms that demanding birationality
of every parameter would be an unnecessary new hypothesis for sections
1–4, though it matters to separate member adapters.

The irreducible full incidence support, the actual normalization degree,
complete parameter line, and the fixed-member support are never identified
merely because a permutation computation agrees.

## 6. Computation specification, execution, and limitations

`test_two_block_independent.py` was written independently in this session.
It uses exact rational polynomial arithmetic and an independently coded
finite-permutation closure routine, not the author's checker or expected
output text. There is no external checker data: the exact polynomials and
permutations are explicit in the script and this report.

Actual execution: Python **3.13.5**, SymPy **1.14.0**; **20/20 tests passed**.
Six separate-process corrupted-certificate runs each failed exactly the
intended test and exited one. They alter the author-slice intercept, the
cusp quotient order, specialized resultant multiplicity, the rewhiskered
generation claim, the protected direction, and the conductor cutoff.
`py_compile` passed. See `execution.json`, `mutations.json`, and the six
individual mutation receipts for actual outputs and checker hash.

The tests replay the frozen author's exact example and selected published
controls by independently specified calculations. **They are not a
byte-for-byte replay of an upstream checker.** No repository-wide gate,
Lean build, all-degree enumeration, topology kernel, or actual source
realization test was executed. The universal proof is Section 3, not the
finite test suite. A matching expected integer by itself is not used to
certify geometry or universality.

## 7. Four separate conclusions

| Question | Verdict | Exact scope |
|---|---|---|
| Selected theorem as stated | **PASS AT EXACT SCOPE** | Sections 1–4; all polynomial triples with the stated initial primitive and quadratic intermediate-field conditions; full affine universal space. |
| Intended actual-source use | **REPAIR REQUIRED** for an unrestricted extension | A real member-transfer/source adapter is needed. The naive universal-to-member bridge is explicitly refuted in Section 4. The note's later coprime application is not re-reviewed here. |
| Computational implementation | **PASS AT EXACT SCOPE** | The independent 20-test exact algebra/group specification and six rejected corrupted certificates, not a computational proof of the topological theorem. |
| Universal coverage and JC2 composition | **REPAIR REQUIRED / OPEN** | No source-specific production/exclusion of the remaining protected-rigid cases, no complete-support coverage, and no original-source degree-one theorem or four identities. |

### Do not reopen an adapter which already exists

C/298 has a scoped review of the original finite-local and literal-infinity
protected member adapter. C/301 has a scoped review of cyclicity and source
composition when a non-shear protected direction exists. They must not be
misreported as wholly missing noncoprime theory. Their critical premise
`W not subset C[p]` is not supplied by this two-block theorem. In fact a
quadratic protected direction would already be a non-shear direction and
would lie in that reviewed conditional class.

The first still-open source implication for the remaining special-infinity
branch is **a source-specific exclusion of the protected-rigid survivors,
or another applicable source-faithful geometric/member construction**.
Merely finding an unrestricted direction outside the protected space does
not solve it. The shear-only controls explain why a source-independent
universal direction assertion is insufficient.

The terminal graph ancestors
`C_20260920_UNIVERSAL_SOURCE_LABELLED_INCOMPATIBILITY` and
`ORIGINAL_DEGREE_ONE` remain untouched. The reviewed conditional
`DEGREE_ONE_FOUR_IDENTITIES` consumer is not discharged. No retained or
missing source labels, weighted Euler ledger, or T123 end slopes have been
produced by this packet.

## 8. Integration and synchronization boundary

The safe result is an additional proof of the frozen universal theorem,
plus an exact boundary control. The valid suffix is

    primitive initial q + quadratic intermediate direction
      => literal two-block product slice
      => same-frame normal commuting factor images
      => actual null-lift monodromy fusion
      => pi1(full universal complement)=Z.

A new application must separately establish its actual member and source
interfaces. C/298–301 can be used only at their unchanged protected scope;
this review neither replaces their gate nor reviews their full ancestry.
Sections 5–6 of the author note remain outside this selected reconstruction.

`integration.md` proposes evidence attachment only. A fresh Luna Max pass
is still required for promotion. A new mathematical repair or extension
would need its own freeze and a further fresh review; none is folded into
the frozen candidate here.

See `checkpoint.md` and `freeze.json` for the latest checked main. GitHub
comparisons through that checkpoint confirm that the selected candidate and
consulted mathematical control/adapter files are unchanged. PLAN/graph and
other lanes advanced concurrently; none was overwritten. This review is
valid for the frozen theorem, not unspecified future edits.
