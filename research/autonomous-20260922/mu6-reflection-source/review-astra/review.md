# Independent Astra review: reflection-source obstruction

22 September 2026. Review independent of the candidate author. Only this
review directory was written. No author proof, authoritative state, staging,
commit, or push was changed.

VERDICT: PASS, with the stated actual-source scope.

REVIEWED SCOPE: Smooth irreducibility of `Y_R`; impossibility of a lift of
the target reflection to the finite normalizer or source field; failure of
full monodromy-kernel invariance; the exact equal-sign subgroup of
`S6 x S6`; and the connected degree-36 reflected fibre product and
irreducibility of its normalization. The actual marked degree-six profile
and the reviewed common reflection remain hypotheses.

FIRST BAD BRIDGE: none. The completion at infinity and the deduction
`sigma(M)=M` are valid. Neither preservation of the whole original plane
nor preservation of all missing primes is assumed.

## Frozen inputs

```text
base/observed HEAD: 4bf6992e6c5577dfd34301ce336bffeda775a045
candidate SHA256: bb87ab746839de56e034d2453afb3750aac83dfb516fb2fd1a8c7cf4cad7d0b6
dev/null patch SHA256: c323730b644098f2feb2cfaec302912b5996cacd321cddb16dc5f42e92120497
joint theorem SHA256: a5a660541fbb4f13fbc3ae3cb150dd15429bedff8af919e7b2760b28abd1c0f1
joint Astra review SHA256: b2712796ae3b3dc56eee68e2316915a395e26cac581f9cc8662032b8f94acb15
RED target SHA256: ed940c84b9bad46c4ac993087be519e738ee8ce6057e08b504db487b30b18974
RED result SHA256: bab5c1350c7091362e000f73c393491cb8286b9a3c086589efc2765275ea095d
RED scoped review SHA256: 9bf96649704cfe3365bd5a7a5e9589c4d61f78554617411ccac24227c718f549
immersed extension SHA256: d74d8cf2be6751ae8bb0208108bbdb21deb7e140a0bdeb9a13077fb172dc6573
immersed review SHA256: 4425574b50598d5951f4529431087f9ece9b330e3ff9b6e191c1548aea179bb4
```

The candidate and patch hashes were recomputed. The unchanged joint/RED
dossier was reused. The exact
`research/frontier-global-20260920/C/immersed-source-extension-20260921.md`
and `299-luna-review-immersed-source-extension.md` were read in full, as
was RED's `01-target-and-bridge.md`; all displayed dependency hashes were
verified. The four-point node fibre is within the reviewed local scope:
each of `E,M` has one point over each normalization branch, local degrees
are `2,2,1,1`, and their sum six leaves no other fibre point.

## Reconstruction

**Primitivity.** The argument for `Q=y o F` is sound. Normalizing `C[Q]`
in its relative algebraic closure gives a finite normal affine curve whose
ring lies in `C[X]`. A suitable affine line maps nonconstantly to it. The
projective completion is therefore rational, and every omitted point must
have a preimage at the one omitted point of that affine line. There is
exactly one omitted point, so the ring is `C[h]` and `Q=p(h)`. A critical
value of the polynomial `p` would give `dQ=0` on a nonempty fibre of the
nonconstant polynomial `h`. Thus `deg p=1`. The generic fibre is
geometrically integral, and general complex fibres are connected. The same
generic function field is used for `Y`; no surrogate cover is introduced.

**The completion controls every end.** The zero fibre of
`t H(t^2)` has only simple roots. Its proper polynomial map therefore
splits into finitely many analytic sections over a sufficiently small
disc `Delta`, with uniformly bounded parameter and x-values. The branch
divisor of the finite map `pi` is exactly `C1`; hence an exterior product
`{|x|>L} x Delta` contains no branch point. Every connected component of
its finite covering corresponds to a finite-index subgroup of `Z`, so it
is the cyclic cover `z=w^e`, with the other coordinate `s=y`. A covering
isomorphism here is holomorphic in the pulled-back covering charts.

Adjoining `w=0` fills every exterior component by one smooth section.
These charts glue to the actual affine cover; distinct new sections have
disjoint exterior neighbourhoods. Properness can also be checked directly:
a sequence over a compact subset of `Delta` either has bounded x and is
controlled by the original finite map, or tends to x-infinity and has a
subsequence in one of the finitely many filled cyclic charts. There are
no additional ends with bounded x. Thus the glued map is finite over
`P1 x Delta`, and its projection to `Delta` is proper.

In the affine part, `y o pi` is a submersion. At ramified points, the
reviewed chart `(u,v)->(u^2,v)` has a nonzero derivative in the branch
direction because the normalization's y-projection is unramified over
`Delta`. At a node these are separate charts at separate points. At the
new ends the projection is simply `(w,s)->s`. Consequently the compact
family is a proper smooth submersion. The candidate's horizontal-flow
argument gives local triviality; generic connectedness propagates to the
zero fibre. Removing finitely many points from that connected smooth
complex curve preserves connectedness. Its affine zero fibre is smooth,
so its irreducible components are disjoint; connectedness proves `Y_R`
irreducible. No constancy theorem for a nonproper submersion is used.

**The marked-prime argument uses precisely the required information.**
At a C1 node, reflection interchanges its two branches, so any lift must
interchange the two ramified points. If it fixed an unramified point over
R, the local inverse of `pi` would identify the lift with the reflection,
fixing an analytic open subset of `Y_R`. Irreducibility would force the
whole curve to be fixed, contradicting the ramified-point exchange.

The only unramified node points are `m_plus,m_minus`, so the lift must
exchange them. The unique inverse branch germ at `m_minus` is the M germ
there. Hence `sigma(M)` shares a nonempty analytic germ with M, and the
two irreducible algebraic curves coincide. Their map to `C1^nu` identifies
the restriction with `t->-t`. Its point over `t=0` is fixed and has the
reviewed degree-one local chart, producing the forbidden unramified fixed
point. No assumption that the lift has order two is needed for this
argument. The equivalence with a source-field lift follows because a
field automorphism over the target reflection preserves its integral
closure in both directions.

**The monodromy conclusion uses the full cover.** Both representations
are onto S6. Normal generation by meridians suffices to identify their
abelian sign characters. Equal kernels would produce an automorphism of
S6 preserving the transposition class. The star argument is correct:
a pairwise intersecting family of edges without a common vertex is
contained in a triangle, so the five-element families recover exactly
the six vertex stars. Their pairwise intersections recover every
transposition, proving that the automorphism is inner.

The resulting equivalence of six-sheet topological covers is algebraic.
This implicit classical step is available at exactly the required scope:
the base `T minus C1` is smooth over C, and finite étale covers are fully
faithfully identified with their analytic covers. I checked
[Milne, LEC210, Theorem 3.4, printed p28, and Theorem 21.3 proof Step 2, printed p126](https://www.jmilne.org/math/CourseNotes/LEC210.pdf).
The algebraic covering isomorphism extends to the same Y by integral
closure, contradicting the non-lift theorem.

For the joint image, the two projected kernels are normal subgroups of
S6 contained in A6 and have equal order. Simplicity of A6 leaves only
the trivial/trivial and A6/A6 cases. The former is the excluded graph
case. The latter contains `A6 x A6` and an odd-odd element, hence gives
exactly the equal-sign subgroup. This group is transitive on the 36
ordered pairs, proving connectedness of the reflected étale fibre product.

For the assertion about the **whole** fibre product, one automatic step
may usefully be made explicit in the author text: smooth finite Y over
the regular surface T is flat by miracle flatness. The fibre-product
algebra is therefore finite flat, hence torsion-free over `C[T]`. Its
generic algebra is the field given by the connected degree-36 étale
cover, so the entire algebra injects into that field. It is integral,
and its normalization is irreducible. In particular no extra vertical
component is being discarded. This needs no new hypothesis or replacement
of a decisive map.

## Independent exact controls

[`independent_oracle.py`](./independent_oracle.py) imports neither the
candidate nor a source packet. It was run successfully with

```text
/Users/ert/code/infra/.venv/bin/python -B research/autonomous-20260922/mu6-reflection-source/review-astra/independent_oracle.py
oracle SHA256: 7f4862a97f2af4e40203cab19e4b21715e1785088a6416441587d596bcddb9c9
Python 3.14.6; SymPy 1.14.0
result: 12 check PASS lines, one terminal PASS line, zero failures
```

The controls verify the smooth cover `w^2=x^2 y+1`, including that its
y-map is a submersion despite its disconnected zero fibre, the connected
general `C*` fibre and its escaping branch. They verify the singular
`w^2=ab` mutation and its two intersecting transverse-fibre lines.
Permutation multiplication independently recovers the six stars; an
orbit calculation on only 36 points gives one orbit for equal-sign
product generators and two orbits, of sizes 6 and 30, for the diagonal
equal-kernel mutation. No large permutation-group enumeration was used.
These checks do not prove the completion or construct any Keller source.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: all stated conclusions pass under the
frozen actual-source hypotheses and the now-reviewed joint reflection.

UNNECESSARY DEPENDENCIES: the seven-node bound and descended degree pair
are unused; one intrinsic node suffices. Once the reflection, finite
branch projection and exact local marking are supplied, no source-level
symmetry, complete-boundary invariance, general semigroup classification,
or exceptional-outer-automorphism classification is needed.

NON-CLAIMS: the degree-six profile is not excluded. Kernel invariance is
an unproduced additional input. No universal JC2 statement, realization
of the geometric control by a Keller source, or novelty determination is
established. Promotion remains with the controller.

REOPENING CONDITION: a changed branch-projection hypothesis, a defect or
change in the exact node fibre/local separation, a changed common
reflection, or a changed actual-source dependency. A producer of kernel
invariance is new mathematical work, not a missing step proved here.
