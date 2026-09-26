> Superseded on 14 September 2026: this is the paper-frontier checkpoint of the earlier direct route, retained as a record. The live plan is `PLAN.md` (the corner machine); the live obstruction records are the notes cited there.

# Paper frontier checkpoint

9 September 2026. Input `fd6f1900c69abab43d0746c3bfc4950ad52b03a7`.
Unrestricted JC2 remains OPEN. These are producer endpoints and direct
calculations, not independently reviewed terminal proofs. The source
correction at that commit withdraws a false exclusion of the rank route;
it supplies no new rank bound.

## The required inequality

For the actual finite normalization, retain

    mu = 1 + sum_j e_j f_j + B,
    r_P = N + n_inf - nu_P - 1 >= 0.

Here `B=sum b_j(t)` and `nu_P` is excess fiber components, not the raw number
of reducible fibers. A lower bound on `nu_P` closes this identity only if it
exceeds `N+n_inf-1`, or combines with an independent restriction on `r_P`.
An unspecified bound independent of `N` is not enough.

Kaliman's target-automorphism reduction supplies the common setup:
`(P',Q')=alpha(P,Q)` with every `P'` fiber irreducible. The algebraic adapter
is immediate: `C[P',Q']=C[P,Q]`, so the finite normalization algebra, original
open plane, `N`, and `mu` remain the same. Provided the final coordinate is
nonconstant on every boundary image, the generic-fiber identity becomes

    r_P' = N + n_inf' - 1.

Genus, infinity points, and projection degrees must be recomputed. The
published Kaliman scan has now been checked at pp.45,48–50 using the mirror
provided by the inversion team. The finite-exception choice accommodates
nonverticality on every boundary image. `irreducible-fiber-genus.md` gives
the adapter and a direct unit-group proof of the historical genus-one
exclusion. Genus zero closes the existing argument; the reduced case still
open has genus at least two. No unconditional rationality is established.

## Global sheet connectivity

A local boundary point has `ell=e k+b` sheets. The `k` generic inertia
cycles of length `e` use `k(e-1)` edges. Connecting all these sheets locally
would require at most another `k+b-1` edges. Since a polynomial residue map
of degree `f` has total finite ramification `f-1`, the proposed total is

    sum_j [(e_j-1)f_j+(f_j-1)] + B = mu-1-N.

A connected graph on all `mu` sheets needs at least `mu-1` edges. Thus the
actual missing producer is a proof that the global monodromy can be
generated with these counted local edges. This generation statement has
NOT been proved. Arbitrary based conjugating paths and transport at infinity
are not accounted for by the local count.

A tree of projection permutations is insufficient: Neumann and Norbury's
two full braids `sigma_2^(-2) sigma_1 sigma_2^2` and
`sigma_1^2 sigma_2 sigma_1^(-2)` have a three-strand tree of permutations but
a nonabelian complement group. Their example is explicitly nonalgebraic at
infinity. It excludes the topological tree shortcut, not the actual
polynomial Keller case. Polynomial infinity geometry remains necessary.

## Polynomial integration

Put `delta=(-P_y partial_x+P_x partial_y)/kappa` and
`nabla=(Q_y partial_x-Q_x partial_y)/kappa`. They commute, `delta Q=1`, and
`nabla P=1`. For `M=C[x,y]/delta C[x,y]`, the second derivation descends to
a connection. The two-derivation complex is the plane's de Rham complex;
using `ker delta=C[P]` shows that the induced connection on `M` is bijective.
This does not show `M=0` or finite generation over `C[P]`.

The actual slice calculation gives, for any polynomial `f`,

    A_m(f) = sum_(j=0)^m (-1)^j Q^(j+1) delta^j(f)/(j+1)!,
    delta A_m(f) = f + (-1)^m Q^(m+1) delta^(m+1)(f)/(m+1)!.

The remaining term is not known to vanish or become integrable. Multiplying
by `Q` does not define an action on `M`: if it did, the identity
`f=delta(Qf)-Q delta(f)` would already give `M=0`. Higher integration
identities do not remove this obstruction. A separate team should seek
nonlinear polynomial termination, rather than repeat the displayed sum.

The completed commutative-algebra attempt sharpens this failure. Set
`I=delta S` and `J={a in S : aS subset I}`, where `S=C[x,y]`. Both frame
derivations preserve `I`. Leibniz shows they preserve the ideal `J`, and
`partial_x=P_x nabla+Q_x delta`, `partial_y=P_y nabla+Q_y delta` then show
that both ordinary partial derivatives preserve `J`. Differentiating a
nonzero element of minimal degree proves `J=0` or `J=S`. Consequently,
if `M!=0`, then

    J=0,    {h in S : hI subset I}=C[P].

For the second equality, `hI subset I` implies
`(delta h)f=delta(hf)-h delta(f) in I` for every `f`, hence `delta h in J`.
The converse follows from Leibniz. Thus finite algebra generation of `S`
cannot simply be passed to this quotient by multiplication by source
generators. This is an obstruction calculation, not a proof that `M=0`.

## Shared boundary leading terms

Chau's Theorem 1 supplies genuine compatibility beyond the scalar counts.
After a generic linear change of source coordinates, write
`deg P=deg_y P=Kd`, `deg Q=deg_y Q=Ke`, with `gcd(d,e)=1` and leading
`y` coefficients `A,B`. Every nonproper-image component has a polynomial
parametrization

    (A t^(md)+lower terms, B t^(me)+lower terms).

The same `A,B,d,e` work for all components; `m` can vary. These are the
boundary images of the same finite normalization. The primary theorem and
its proof were inspected. It corrects the earlier exploratory claim that
no compatible leading coefficients were available.

If `d=1`, the target shear `v -> v-(B/A^e)u^e` cancels the displayed leading
term simultaneously on every component; the symmetric statement holds if
`e=1`. Its inverse is the opposite shear. If both exceed one, the common
binomial `B^d u^e-A^e v^d` still cancels, but is not a target coordinate:
its gradient vanishes at the origin. Replacing a coordinate by this
binomial therefore does not give a Keller-preserving reduction. A
universally valid further descent remains unproved. The coefficient order
here follows direct substitution into Theorem 1, not the reversed order
printed in the paper's corollary.

The follow-through is now an exact author calculation in
`target-coordinate-minimum.md`. With normalized degrees
`deg(P|D_i^nu)=m_i d`, `deg(Q|D_i^nu)=m_i e` and `d,e>1`, every polynomial
target coordinate has a pure monomial leading form for weights `(d,e)`.
Consequently, for any nonnegative image weights `c_i`,

    min_H sum_i c_i deg(H|D_i^nu) = min(d,e) sum_i c_i m_i.

The minimum includes arbitrary sequences with temporary degree increases.
It is already attained by the coordinate of smaller weight. Thus another
target-coordinate search cannot reduce this number; the global producer
must constrain its explicit value using the actual finite normalization.

## Local monodromy retained by the quotient

The completed braid producer identifies another precise limitation. With
the project's UR and ZC inputs, the actual permutation representation of
`pi_1(A2 minus D)` factors through the Orevkov quotient exactly when `B=0`.
That quotient kills the commutator subgroups of local curve-complement
groups at singular points.

Indeed, if `b>0`, UR gives `e>1`. The connected local normal summand has
`ell=e k+b` sheets. Its selected-branch meridian has nontrivial `e`-cycles
and `b` fixed sheets. A transitive abelian permutation group has no
nonidentity element fixing a sheet, so this local image is nonabelian.
The target point must be singular in `D`: a smooth local divisor has cyclic
complement group. Thus a local commutator survives in the actual action.
Conversely, `B=0` and ZC make every boundary summand a smooth cyclic cover;
retained summands are local isomorphisms. The full local image lies in a
product of cyclic groups, so all local commutators act trivially.

Consequently an abelian Orevkov quotient cannot replace the full monodromy
in positive-correction cases. Its erased actions and their conjugates must
be retained in any proof of the proposed global edge bound.

## Sources and work allocation

The source-line calculation in `exact-chord-potential.md` constructs a
global regular potential on the actual collision space. This withdraws the
scratch attempt's alleged primitive and residue obstructions. At an
escaping endpoint with unequal positive coordinate pole orders, the same
potential necessarily has a pole on the finite endpoint normalization.
The remaining question is global boundary exclusion, not exactness.

- T. Shioda, *Some remarks on elliptic curves over function fields*,
  Astérisque 209 (1992), 99–114, equation (3.3) and remark, pp.109–110.
  [Primary PDF](https://numdam.org/item/AST_1992__209__99_0.pdf).
  Checked for the correction in `generic-fiber-mordell-weil.md`.
- S. Friedland, *Some finitely generated modules and cohomologies and the
  Jacobian conjecture*, Ann. Polon. Math. 76 (2001), 101–112, definition
  (0.4), Theorem 1 and Corollary 2, pp.102–106.
  [Primary PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/85208).
  Checked: finite `C[P]` generation implies trivial monodromy; with
  irreducible fibers it gives a coordinate. Finiteness remains unproved.
- W. Neumann and P. Norbury, *The Orevkov invariant of an affine plane
  curve*, arXiv:math/0110286v1 (26 October 2001), p.19.
  [Primary PDF](https://arxiv.org/pdf/math/0110286v1).
  Checked full braid words and the explicitly nonalgebraic scope above.
- S. Kaliman, *On the Jacobian conjecture*, Proc. AMS 117 (1993), 45–51,
  [DOI](https://doi.org/10.1090/S0002-9939-1993-1106179-7).
  The controller subsequently checked the
  [published-paper mirror](https://scispace.com/pdf/on-the-jacobian-conjecture-2ke8cndajk.pdf),
  pp.45,48–50. See `irreducible-fiber-genus.md` for the completed adapter
  and Friedland's 1999 provenance for the genus exclusion.
- Nguyen Van Chau, *Note on the Jacobian condition and the non-proper value
  set*, Ann. Polon. Math. 84.3 (2004), 203–210, Theorem 1, pp.203–204,
  proof pp.205–209.
  [Primary PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/85283).
  Checked for the shared leading parametrizations; no degree-divisibility
  theorem is supplied by that statement.
- Nguyen Van Chau, *A Simple Proof of Jung's Theorem on Polynomial
  Automorphisms of C2*, arXiv:math/0408077v1 (5 August 2004), p.1,
  [primary PDF](https://arxiv.org/pdf/math/0408077v1).
  The automorphism-generation theorem is used only for actual target
  automorphisms in `target-coordinate-minimum.md`, never for the unknown
  Keller map.

The global team retains coupled geometry, full braid transport, and the
current commutative-algebra producer. The other team receives
`parallel-inversion-assignment.md` for independent nonlinear inversion.
No proof-map or formal implementation changes are part of this checkpoint.
