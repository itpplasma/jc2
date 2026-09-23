# B2 surface scope crosswalk

22 September 2026. Source-pinned scope map for Lane F. The coordinate
adapter and corollaries have an [independent scoped pass](review-luna-20260922/review.md);
the cited older exclusions retain their existing reviews. Base:
`5fb673206e91347fda3b56266829a8f804c22e86`.

## Exact identification

Put `a=-4/27`.  The map

```
B_2=C[q,w,r]/(q^2 r-w(w-1)) -> B=C[P,v,W]/(P^2W-v(v-a))
q=P,  w=v/a,  r=W/a^2
```

is a ring isomorphism.  With the old bracket
`{q,w}=q^2,{q,r}=2w-1,{w,r}=2qr`, one has

```
{f,g}_old = a {f,g}_B.                                  (1)
```

For instance, multiplying the current three generator brackets by `a`
gives the displayed old ones.  A current `{F,G}_B=1` is exactly an old
`{F,G/a}_old=1`.  Supports, weights, critical points, and polynomial Poisson
shears therefore transport.  The old arbitrary-pair B2 endpoint and current
full bracket-one endpoint are mathematically identical.

## Reviewed exclusions that transfer to B

All nonzero bracket constants are equivalent by target scaling.  “Arbitrary
mate” means no mate degree/support bound.

| removed first-coordinate class, written in old coordinates | reviewed exact source | boundary |
|---|---|---|
| `f(q)`; in particular fixed `P` | [R15 fixed-q review](../../general-pq-carry-20260911/r15/c0-terminal-duel/01-review-x1-fixed-q.md): for `n>=1`, no `G in B_n` has `{q,G}=1`, hence no nonconstant `f(q)` has a mate. | No mixed-F assertion. |
| Every nonconstant coordinate with all nonconstant weights in one closed halfspace for `wt(q,w,r)=(1,0,-2)`; either coordinate | [R15 C0 halfspace review](../../general-pq-carry-20260911/r15/c0-terminal-duel/03-review-x1-halfspaces-and-jets.md): all-degree W, unrestricted mate, no equivariance. Includes `C[q,w]`, `C[r,w]`, homogeneous coordinates, `r+h(w)`. | A candidate needs both strict signs in each coordinate; only necessary. |
| Polynomial Poisson-shear images of the preceding class | Same review: `q'=q,w'=w+q^2h(q),r'=r+(2w-1)h(q)+q^2h(q)^2`. | No theorem normalizes every mixed coordinate this way. |
| `A r+b(q)w+c(q)`, `A in C^*` constant | Same review: all-degree affine-r theorem R. | Constant `A` is required; no division by `A(q)`. |
| `gamma+q^{-alpha}H(w)+q^beta K(w)`, `alpha,beta>=1`, `H,K!=0`, and historical membership `[w(w-1)]^ceil(alpha/2) divides H` | [D0 two-layer review](../../frontier-parallel-20260920/D0/02-two-layer-critical-algebra-luna-review.md): arbitrary profiles/mate, repeated and common roots, and Poisson-automorphism images. | Exactly two nonzero weight layers. |
| `q^{-alpha}H(w)+C(w)+q^beta K(w)` with the same hypotheses and arbitrary `C(w)` | [D0 balanced-three-layer review](../../frontier-parallel-20260920/D0/02-balanced-three-layer-no-mate-luna-review.md). | A Bn theorem; it does not transfer to the distinct old Rn surface. |
| `q^8r^6+lambda r+mu q^b+sigma(2w-1)`, `b>=2`, `lambda*mu*sigma!=0` | [D0 reflection review](../../frontier-parallel-20260920/D0/06-reflection-odd-asymmetric-closure-luna-review.md). | A named B2 constructor family. |

The reviewed D0-07 monic/time-form specialization is usable only with its
literal condition: `q^n F` monic in `w` of degree at least two and
`H_0(0,w)` squarefree; see [review](../../frontier-parallel-20260920/D0/07-parameter-onset-and-all-degree-monic-obstruction-luna-review.md).

These conditions apply to the entire constant pencil of a hypothetical
pair. Indeed, if `{F,G}=1` and `(b,c)!=(0,0)`, choose `d,e` with
`be-cd=1`. Then `bF+cG` has mate `dF+eG`. Thus every such first coordinate,
also after a regular Poisson shear, must have both strict weight signs and
at least three distinct **nonzero** weights. Two nonzero weights of
opposite signs, with any weight-zero polynomial added, are exactly the
reviewed balanced-three-layer family. This is a necessary condition;
no theorem reduces every pencil to that family.

## Evidence that is not an unbounded exclusion

The first bilinear support, its `+q^2` enlargement, and fixed-F dual
certificates are finite-support results only ([03](../../general-pq-carry-20260911/r15/x1-poisson-counterexample/03-bilinear-search.md), [08](../../general-pq-carry-20260911/r15/x1-poisson-counterexample/08-expanded-bilinear-support.md), [02](../../general-pq-carry-20260911/r15/x1-poisson-counterexample/02-linear-mate-search.md)).
The monomial-r and separated-potential families remain AUTHOR-PROOF pending
independent review ([09](../../general-pq-carry-20260911/r15/x1-poisson-counterexample/09-monomial-r-unbounded-obstruction.md), [10](../../general-pq-carry-20260911/r15/x1-poisson-counterexample/10-separated-potential-obstruction.md)).
Finite q-adic compatibility cannot become polynomial descent: the reviewed
`G_N` solves every prescribed finite thickening of fixed q, although no global
mate exists ([R15 C0 §3](../../general-pq-carry-20260911/r15/c0-terminal-duel/03-review-x1-halfspaces-and-jets.md)).

## Linear differential obstructions already pass

On the old B2 carrier put `omega=dq wedge dw/q^2`. The reviewed two-plane
atlas extends this to a nowhere-zero regular form. The
[older coframe note](../../general-pq-carry-20260911/r15/u1-gordian-synthesis/01-common-slice-structure.md)
gives the following explicit identities, reconstructed here at `n=2`:

```
eta=(2w-1)dr-4r dw,
dq wedge eta=((2w-1)^2-4q^2r)omega=omega,
d eta=12qr omega,
alpha=q d(r(2w-1))-6w d(qr),
d alpha=omega.
```

The last equality is also the
[reviewed sum-of-brackets identity](../../general-pq-carry-20260911/r15/c0-terminal-duel/01-review-x1-fixed-q.md).
Thus the differential module already has a regular basis with one exact
row, and the symplectic form is exact. Neither is a pair of exact rows:
`eta` is not closed, and `d alpha` expresses a sum of two brackets.
An obstruction using only module freeness or the class `[omega]` cannot
exclude the endpoint. The missing condition concerns a single pair of
polynomial functions. This distinction is the useful trace/coframe bridge
to keep, rather than another scalar exactness test.

## Endpoint and F-specific input

The old polynomial decoder is already independently passed: a B2
bracket-one pair gives a plane Keller map with fixed collision
([R15 decoder review](../../general-pq-carry-20260911/r15/c0-terminal-duel/04-decoder-and-gate-review.md)).  It is sufficient only.

What is new for F is the reviewed exact intersection in the particular
rational Keller model, `C[s,t] intersect C(P,Q)=B`, making arbitrary rational
target pole repair equivalent to an arbitrary bracket-one pair in this B
([proof](../../autonomous-20260922/rational-deformation/proof.md), [review](../../autonomous-20260922/rational-deformation/review-luna/review.md)).
It does not make the old support exclusions exhaustive.  The surviving gap is
an arbitrary mixed pair outside the listed classes, with both signs in both
coordinates and no proved shear/finite-layer reduction. Current ownership
is in `PLAN.md`; the incoming `f933fb8b` checkpoint leaves it unassigned.

The old decoder has generic degree two at `n=2` and misses a curve; the
new cubic decoder has one-point complement. Their opposite direction
`A2 -> Spec(B2)` must not be confused with the required map back to `A2`.
The new finite-complement result does not convert either map to a finite
map, and supplies no finite-cover transfer for cohomology.

The incoming [two-chart review](../../autonomous-20260922/danielewski-bracket/review-luna/review.md)
strengthens the boundary of this handoff: even a smooth affine extension
with both plane charts, disjoint added boundary, a fibration and an exact
effective canonical form exists. A continuation still needs the actual
finite plane map and coordinate pair. Its independent chart argument also
raises the endpoint degree to `delta>=4`, with cubic decoding degree at
least twelve. Its separate completion deduction remains conditional on BD.
This paragraph reconciles the incoming result; it changes no proof above.

## Literature and next useful implications

Dubouloz's *Surfaces de Danielewski et Conjecture Jacobienne*, Basel workshop,
12--13 November 2009, [program p. 2](https://dubouloz.perso.math.cnrs.fr/GdTs/GdTAutos/Prog-Basel-09-11.pdf),
already singles out `x^2 z=y^2-1` and explains that the differential
cohomological methods discussed there do not immediately decide whether
it admits an etale morphism to the plane. Our surface is exactly this one
under `x=q, y=2w-1, z=4r`. Read depth: the full abstract and rendered p. 2;
download SHA-256 `b97a28d832703e66ce874b83de2cf07254ecc28078ffc45b128e05b6f36c47f7`.
This establishes historical overlap, not a theorem excluding maps or a
certificate of the problem's present literature status. No full lecture
proof or universal nonexistence theorem was located in this bounded check.

The publisher preview of Peretz's [*Etale exoticity of the Pinchuk surface*](https://www.sciencedirect.com/science/article/abs/pii/S0893965910004908),
Appl. Math. Lett. 24 (2011), 850--853, discusses `XZ=Y(Y+1)` in Theorem
2.11 and explicitly distinguishes the scope of Theorem 2.9 in Remark 2.10.
That is an exponent-one equation, not the displayed B2 equation. The
preview loses several mathematical expressions; no theorem from it is
imported here. A title or the word Danielewski supplies no missing adapter.

The useful choices for a future F author are consequently:

| Intake | Exact implication and carrier | Information beyond controls / first checkpoint |
|---|---|---|
| P1 / DEPTH, currently unassigned | Exclude or construct an arbitrary bracket-one pencil in B2 | Use full polynomial membership and the coupled bracket identity beyond the affine-extension control; a new all-degree relation on genuinely mixed layers, or a certified pair outside every reviewed class |
| P2 / PROBE, no separate assignment | Prove a lawful target change or surface automorphism puts some pencil member in an excluded class | Name a strictly decreasing invariant and cover zero coefficients; no classification of all submersions or such reduction is presently supplied |
| P2 / CONDITIONAL TOOL | Reuse the [Cassou-Nogues chart-ring description](../cassou-ring-scope/01-primary-adapter-audit.md) for the entire A1 `q=1` subclass, after lawful source shear | Exploit the exact Jacobian to pass from the explicitly generated source intersection to integrality over literal `C[A,B]`; neither equality of these rings nor universal `q` coverage is supplied |
| Retired replacement | Fixed-coordinate repairs, extra finite thickenings, free coframes or `[omega]=0` alone | Existing exact controls or displayed identities already satisfy these tests |

These are admissions and exclusions of proposed implications, not success
probabilities or new assignments. Even an unrestricted B2 no-pair theorem
would close this construction family; an adapter from every hypothetical
Keller source to B2 would still be required for a proof of JC2.
