# A source-lifted path class has a retained-sheet van Kampen word

24 September 2026. **AUTHOR-PROOF; independent review pending.** This is a
conditional source theorem on the literal split first-free ROW8C carrier:
it applies to any actual Keller map satisfying the frozen source hypotheses.
It does not exhibit such a map and does not close `ROW8C_CONNECTOR`.

## Claim and scope

Keep the literal split first-free G18 chart `t=xy`,
`B=x^3y^2=1+ts`, exact `E` poles `(2,3)`, `P`-leading coefficient
`[s(s-1)]^2`, and the same output coordinates `X=P,Y=Q`, with complete
same-coordinate active-`P` gate `r_i>=2`. Let the actual polynomial Keller
map be `F=(P,Q):A^2 -> A^2`, its complete reduced nonproper divisor `D`,
`U=A^2\D`, the fixed G18 basepoint `b`, the sheet set `Omega=F^{-1}(b)`,
and the same transitive action `rho:pi_1(U,b)->Sym(Omega)`. Keep every
component, prime, and sheet mark,
including the two split `(e,f)=(3,1)` primes, the forced third active
component in the distinct-image case, every inactive component, and all
index-one primes. Do not fill a target component or delete a full-complement
generator.

Let `T0` be a nonempty selected family to which the reviewed fixed-core
consumer applies, and let `A_*` be its common pointwise fixed set. Under its
affordability hypothesis, `A_*` is nonempty (`|A_*|>=1+u`). Fix one actual
sheet `s in A_*`.

**Source-lifted path-class lemma.** Choose an active generic-fibre puncture
`j` whose based meridian `gamma_j` moves `s`, and let `e_j` be the length of
its actual marked cycle containing `s`. The based path class
`tau_j=gamma_j^(-e_j)*alpha_j` ends at the *same point* of the local meridian
circle as G18's `alpha_j` and has lift from `b_s` ending at the same marked
point `q_s`. Its comparison is the explicit G18-frame word

```text
c_j = alpha_j * tau_j^(-1)
```

and simplifies to `gamma_j^(e_j)`.

Every factor here is based at the fixed G18 point `b`; `gamma_j` is the
original `alpha_j*m_j*alpha_j^(-1)` generator, and no basepoint or sheet
relabeling is made.

Since `c_j` is a power of `gamma_j`, it commutes with `gamma_j`; hence
G18's conjugation formula also gives
`tau_j*m_j*tau_j^(-1)=gamma_j`. This chosen comparison changes the access
path class but not the based local meridian subgroup.

This path class satisfies the endpoint condition in G18's conditional
formula. But G18 only states that comparison for a separate component-tube
connector; it does not specify that connector's endpoint, path class, or
source lift. Thus the source does not certify that every same-endpoint path
class is the intended tube. The class above is therefore a source-certified
path-level example, not an identification of that tube. It has an ordered
full-complement van Kampen word

```text
c_j = product_nu a_nu * m_nu^(epsilon_nu) * a_nu^(-1),
epsilon_nu in {+1,-1},
```

in which **every factor fixes `s` on its inverse-transported sheet**. The
local meridians `m_nu` are at smooth points of the complete `D`; their
whiskers `a_nu` are the actual whiskers supplied by one filling disk in the
original source plane. Some `m_nu` may be globally active and move other
labels. The claim concerns only the retained singleton `{s}`, not all of
`A_*`.

This is a same-basepoint, source-derived relation, not a formal permutation
groupoid example. It is chosen after `s`; it does not assert that a previously
prescribed component tube has this relative class.

## Construction in the original plane

The reviewed G18 source interface gives a finite-etale cover
`F^{-1}(U)->U` of degree `mu>1`; its active generic-fibre meridians generate
the transitive source action. Since `s` is fixed by `H0`, some active
meridian `gamma_j` moves `s`, so `gamma_j` is not in `H0`. Its marked cycle
containing `s` has length `e_j>1` and belongs to an actual ramified missing
prime `M_j` over that image component. This uses the full source marks, not a
sheet relabelling.

Choose a point `q_j` on the small positive meridian circle used by `alpha_j`.
Lift `alpha_j` from the actual source point `b_s` over `b` to its endpoint
`q_s` over `q_j`. Since `s` lies in the marked `M_j` cycle, `q_s` lies in its
punctured local sheet sector. Define `tau_j=gamma_j^(-e_j)*alpha_j`. The
initial loop lifts from `b_s` back to `b_s`, because `gamma_j^(e_j)` fixes
`s`; the final `alpha_j` lift therefore ends at the same `q_s`. This is an
actual same-endpoint relative path class with the retained `M_j` boundary
mark, chosen after `s`. It satisfies the formula's same-endpoint path
condition; G18 does not certify that this class is the independently fixed
component tube if that phrase imposes additional geometry.
Path cancellation gives `c_j=gamma_j^(e_j)` in the same based frame.
This is nontrivial in `pi_1(U,b)`: if `f_j` is a reduced equation for the
irreducible component hit by `m_j`, then `f_j:U->C^*` has winding number one
on `gamma_j`, so its winding on `c_j` is `e_j>0`.

The loop `alpha_tilde_j * tau_tilde_j^(-1)` is closed at `b_s` in the
original plane. Since `A^2` is simply connected, fill it by a disk `Delta`
in the original plane, fixing its boundary. Put the disk in general position
relative to

```text
E = (F^(-1)(D))_red.
```

Let `Sigma` contain the singular points and component intersections of `D`,
and the finite critical-point set of `P|B` on every nonvertical irreducible
component `B` of `D`. It is finite. Vertical components remain in the full
divisor; any disk intersection with one contributes a local meridian that
must be retained when reduced to the based vertical generators. Since a
Keller map is etale, hence quasi-finite, `F^(-1)(Sigma)` is finite. Relative
transversality lets us perturb the interior of `Delta`, fixing its boundary,
to avoid this finite set and meet each smooth branch of `E` transversely.
The intersection set is then compact and discrete, hence finite. At every
intersection `z_nu`, `F(z_nu)` lies on exactly one smooth branch of `D`, away
from singular/intersection points and from nonvertical projection-critical
points. Etaleness carries source transversality to transversality of
`F(Delta)` with that branch. The punctured disk maps into `U`.
Choose a noncrossing whisker system in the disk from the boundary basepoint
to its punctures. Its image gives actual based paths `a_nu` and positive
local meridians `m_nu` in the *complete* target complement. The oriented
punctured-disk boundary relation is the displayed word for `c_j` (the order
is the one from this chosen whisker system).

Every `z_nu` lies in the original plane, where `F` is a local biholomorphism.
Thus the corresponding local sheet extends across `D` at `F(z_nu)` and its
local monodromy on that label is trivial. Lift each punctured-disk whisker
from the same base label `b_s`. Its endpoint is the retained local sheet at
the corresponding `z_nu`, so it is exactly the inverse transport
`rho(a_nu)^(-1)({s})` for this factor. The local meridian fixes that sheet,
including when its image is an active meridian moving other labels. With the
project's left-action convention,

```text
rho(m_nu) fixes rho(a_nu)^(-1)(s),
rho(a_nu*m_nu^(epsilon_nu)*a_nu^(-1))(s)=s.
```

So the source filling proves the factorwise certificate on `{s}`, not merely
the whole-word equality `rho(c_j)(s)=s`. It uses the actual original-plane
filling and the retained boundary marking at every disk intersection; no
meridian, component, prime, or sheet is suppressed.

## Consumer test

The equality `rho(c_j)(s)=s` follows already from the marked cycle length
`e_j`. The additional source content is the original-plane filling and its
factorwise certificate on `{s}`, not a theorem about the whole core `A_*`.
The fixed-core budget `(FC)` does not numerically count connector letters.
The disk gives a factorwise certificate on the protected singleton `{s}`,
enough to show that this one connector cannot make the augmented action
transitive. It does not certify zero movement on all of `A_*`:

- adjoining `rho(c_j)` to `H0` leaves `s` fixed and cannot make the action
  transitive;
- if `c_j` rewhiskers groups that fixed `s` before conjugation, the
  conjugated groups still fix `s`;
- the same nontransitivity conclusion holds for any collection of added
  connectors built by this construction using the same `s`.

In the disk-derived factorization, each active local meridian fixes its own
inverse-transported copy of `{s}`. The shorter G18 word `gamma_j^(e_j)` has
repeated active letters `gamma_j`, which need not fix `s` one letter at a
time; only the whole power is known to fix `s` from its marked cycle length.
Neither word's letters are separately charged by `(FC)`, which counts the
selected local groups and not connector letters. In the separate added-loop
consumer, transitivity requires connector supports to cover all of `A_*`;
this single `c_j` misses `s` and cannot meet that necessary condition by
itself. Its prospective added-loop terms are exactly
`support(rho(gamma_j)^(e_j)) intersect A_*` and
`ind(rho(gamma_j)^(e_j))`; the first omits `s`. A different, prescribed tube
may move `s`; its movement remains outside `(FC)` unless a separate consumer
charges it.

**Scoped no-go.** The endpoint-only comparison condition by itself does not
prove an orbit join or put connector movement inside `(FC)`: for every actual
source in scope, the constructed path class satisfies that condition, yet
its based local meridian subgroup is unchanged and its single added loop
fixes `s`. This retires only that endpoint-only implication. It does not
constrain an independently fixed component tube or any other active
connector class.

## Exact boundary, falsifier, and next step

G18 specifies `alpha_j,m_j,gamma_j` and gives its comparison equation only
conditionally: if `alpha_j` is compared with a separate component-tube path
to the same local meridian. It selects no such path or `tau_j` endpoint on
that circle, relative class, source lift, or marked `P`-braid. Thus the construction above supplies
one source-certified path class meeting the endpoint condition, but the
existing source hypotheses do not identify it as the independently intended
tube. The disk word is exact in the same based full-complement group, with
all actual local meridians and whiskers retained; it is not an explicit
reduced word in G18's chosen finite generator alphabet. Expanding those
factors there requires the complete marked-divisor `P`-braid along the disk
whiskers; the current split adapter does not contain that trace. Concretely,
for fixed endpoint `q_j`, based path classes form a `pi_1(U,b)`-torsor: if
`tau'_j=sigma*tau_j`, then `alpha_j*(tau'_j)^(-1)=c_j*sigma^(-1)`. Endpoint
matching therefore does not determine the relative class or its action. If
“component tube” imposes a restricted isotopy class, the actual tube or its
isotopy/marked-braid data is the minimal extra geometric input; G18 states no
such restriction or choice.

**Cheap falsifier for applying the certificate to a prescribed tube:** lift
the fixed `alpha_j` and that tube from the same `s`. If their endpoints over
the same meridian-circle point differ, the aligned closed original-plane
filling used here does not exist with that boundary, so this certificate
does not apply. Even if endpoints match, compare its relative class with
`[gamma_j^(-e_j)*alpha_j]`; a mismatch falsifies the specific equation
`c_j=gamma_j^(e_j)` for that tube. For an endpoint-matched filling, check
that the chosen disk avoids `F^(-1)(Sigma)` and is transverse to `E` at every
intersection; any singular/exceptional hit or tangency invalidates that
disk's meridian word. Independently lift each whisker from `b_s`; a local
meridian moving its endpoint label falsifies the asserted factorwise
transport certificate.

**Next theorem-sized step:** obtain the independently intended component-
tube class, freeze its source lift on every label of `A_*`, compare it with
`[gamma_j^(-e_j)*alpha_j]`, and record the ordered intersections of a
relative filling disk with `F^{-1}(D)`. Expand that marked word in the G18
full-J frame and test every active factor on all of `A_*`. If it moves the
core, prove a separate movement/index bound that is actually charged by a
consumer. Do not infer this data from the seven-sheet census, linking, or
normal generation.

**First gap for ROW8C_CONNECTOR:** the prescribed connector class, its lift
and marked-word data, and a consumer charging any movement on all of `A_*`.
This packet proves existence of a source-selected class whose active factors
fix one protected sheet, not a full-core orbit-joining result.
The seven-sheet `(3)(3)(1)` one-cusp class is untouched. No explicit Keller
source, source countermodel, row-8c exclusion, Q54 identification, or JC2
conclusion is claimed.

## Evidence and review status

- Frozen G18 full-complement generators/source action: `strategy-execution/G18-row8c-fiber-budget-no-go/`.
- Reviewed fixed-core consumer and transport deficit: `connector-20260923/multi-active-fixed-core/`.
- Reviewed actual split-prime adapter, including the distinct-image third active component: `row8c-actual-adapter/`.
- Reviewed actual same-prime nodal tube/longitude relation: `bp1-row8c-nodal-transport-repair/`. It is used only as a source-marking precedent; its longitude is not identified with this `c_j`.
- Prior projection-lasso and full-J active-word reviews remain scoped as recorded; this packet neither repeats nor broadens their no-gos.
- The degree-seven `(3)(3)(1)` classification is not used.

No explicit equation for `F`, finite braid computation, or independent review
is claimed. The conditional construction is a source theorem for any actual
Keller source satisfying the frozen row-8c interface.

## Handoff assessment

- `sharpness_before / sharpness_after`: `L2 / L2`. The universal connector
  question already has the exact missing relative class; this packet adds a
  source-selected path class but does not constrain the independent tube.
- `information_removed`: the endpoint-only path formula admits a class with
  `c_j=gamma_j^(e_j)` and an original-plane disk certificate on one retained
  sheet; it does not supply an orbit-joining action for the intended tube.
- `wall`: `unknown` for the universal ROW8C connector claim.
- `next_test`: obtain the independently specified tube class and its
  all-`A_*` lift/marked full-J word, then apply the separate connector
  support/index consumer.
