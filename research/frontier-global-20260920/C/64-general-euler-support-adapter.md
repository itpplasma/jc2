# Generic dual graphs: conditional Euler/support adapter and first gap

21 September 2026. FALSIFY/REPAIR packet at `jc2@4cfc2af6`. No repository
edit, computation, or promotion. This treats only the irreducible
simple-flex/simple-bitangent dual of a polynomial graph.

## Outcome

The desired Euler identity follows from a short general lemma once two
marked geometric inputs are supplied. One proposed input is unnecessarily
strong: the singularities need not be simultaneously identifiable with all
unordered pairs of one fixed Artin chain. Conjugacy of the local pairs,
together with path-independent retained transport, is enough.

The current generic-family packets do **not** supply path-independent
transport. Their first missing implication is

    image(actual oriented normal peripheral group)
       = C_{B_n}(sigma_1).                               (P)

The quartic computes its peripheral generators by explicit path transport
(C/21); their identification with the full centralizer is still under
independent review (C/63). No corresponding all-degree theorem or calculation
is established here. Hence the unconditional generic
adapter cannot presently be derived. Counts of cusps and nodes, or even the
abstract identification of the complement with `B_n`, do not imply (P).

## Exact setup and topology

Let `n=r+1>=4`, and let `D` be the affine dual of the graph of a degree-`n`
polynomial, with precisely

    c=r-1 ordinary cusps,
    nu=binom(r-1,2) ordinary nodes,

and no other affine singularities. Its normalization is `A1`. The number of
normalization points over the affine singular locus is

    beta=c+2nu=(r-1)^2.

Consequently

    chi(D_reg)=1-beta,
    chi(D)=1-nu,
    chi(A2\D)=nu.                                       (1)

The last equality follows by additivity in `A2`: an ordinary cusp does not
identify two normalization points, whereas every node does.

Let an actual connected degree-`mu>1` source cover have retained degree `d`
over `D_reg`. C/31 then gives, without any marking simplification,

    1=mu*nu+d*(1-beta)+sum_(q in Sing D) n_q,            (2)

where `n_q` is the actual local fixed-sheet count with the actual transported
branch-retention condition(s).

## Conditional marked-pair lemma

Assume the complement/root map has been identified with `B_n`, taking an
oriented meridian to a half twist `a`. Assume additionally (P). Let

    R subset Fix(rho(a)),   |R|=d

be the retained set at the chosen smooth normal basepoint. Actual peripheral
monodromy preserves `R`; (P) therefore makes

    R_s := rho(g)R,   where s=gag^-1,                    (3)

independent of the choice of `g`. It is a `B_n`-equivariant family and
`R_s subset Fix(rho(s))`.

Only the following standard local discriminant facts are then needed:

* at an ordinary cusp, the two transverse-slice meridians are half twists
  sharing one endpoint, hence their ordered pair is ambient-conjugate to
  `(sigma_i,sigma_(i+1))`;
* at an ordinary node, the two branch meridians are disjoint half twists,
  hence their ordered pair is ambient-conjugate to
  `(sigma_i,sigma_j)` with `|i-j|>1`.

These assertions follow from the local `A_2` and `A_1 x A_1` discriminant
models. They do not identify different singular points with distinct pairs
in one simultaneous chain.

There is one source-label qualification at a cusp, exactly as in C/59. A
cusp has one analytic branch, not two. If its slice pair is `(s,t)` and its
single branch-retained set is `S_q`, the actual common-frame paths must give

    Fix(rho(<s,t>)) intersect S_q
      = Fix(rho(<s,t>)) intersect R_s
      = Fix(rho(<s,t>)) intersect R_t.                  (C)

This is the compatibility of the two transverse views with the retained
local system on the same smooth analytic branch; it does not assert
`R_s=R_t`. Under (C), the cusp contribution is `|R_s intersect R_t|`.
At a node C/31 already has two branch conditions, so its contribution is
the corresponding intersection directly.

Equivariance in (3) makes all cusp intersections have one common value
`k_adj`, and all node intersections one common value `k_dis`. Thus (2) is

    1=mu*nu-r(r-2)d+(r-1)k_adj+nu*k_dis.                (4)

Here `beta-1=(r-1)^2-1=r(r-2)`.

Choose any standard Artin chain `g_1,...,g_r` and put `R_i=R_(g_i)`. It is
irrelevant whether the individual singularities were marked by these very
pairs. There are `r-1` adjacent and `nu` nonadjacent unordered pairs, so

    sum_(i<j) |R_i intersect R_j|
       =(r-1)k_adj+nu*k_dis.                            (5)

Combining (4)--(5) produces the desired identity.

## Pointwise conversion to support weight

For `x in Omega`, let

    m(x)=#{i:x in R_i},       s(x)=r-m(x).

No point lies in every `R_i`: it would be fixed by all standard generators
and hence by the transitive monodromy group, contrary to `mu>1`. Therefore
`s(x)>=1`. The elementary identity

    binom(r-m-1,2)
      =binom(r-1,2)-(r-2)m+binom(m,2)

and double counting of memberships and pairwise intersections give

    sum_x binom(s(x)-1,2)
      =mu*nu-r(r-2)d+sum_(i<j)|R_i intersect R_j|
      =1.                                                (6)

Let `t(x)=#{i:g_i x != x}`. Since `R_i subset Fix(g_i)`, every standard
generator that moves `x` is an unretained test, so `t(x)<=s(x)`. Monotonicity
of `binom(u-1,2)` for integers `u>=1` yields

    W:=sum_x binom(max(t(x)-1,0),2) <= 1.                (7)

C/60 then contradicts transitivity of the pure-braid image.

## Why the existing generic packets stop before (P)

The graph-dual packet 07 identifies the curve as the two-coefficient slice
of the polynomial discriminant and records the singularity counts. Packets
13--14 seek or assert the abstract complement quotient/isomorphism with
`B_n`. Neither computes the images of the loops in the punctured
normalization under one common normal framing, as C/21 does for the quartic.
An abstract isomorphism `pi_1(A2\D) ~= B_n` identifies a meridian conjugacy
class but does not show that the normal peripheral subgroup maps onto the
entire centralizer of a chosen representative.

A possible repair would prove that the inclusion of this particular smooth
discriminant slice into the smooth locus of the full polynomial discriminant
surjects on the relevant peripheral fundamental group. A generic
quasiprojective Lefschetz theorem cannot simply be cited: the
`(a_1,a_0)` plane with all higher coefficients fixed is a special slice, and
the current note 14 already flags the analogous generic-slice issue for the
complement group itself. Until such a theorem is checked with these exact
hypotheses, (P) remains unsupported.

Nor can (P) be replaced by singularity counts. If the actual peripheral
image is a proper subgroup of the centralizer, two conjugators carrying `a`
to the same half twist can differ by a centralizer element that does not
preserve `R`. Then (3) is not well-defined; cusp/node contributions can vary
between singular points of the same local topological type, and the
replacement of their sum by (5) fails. This is a precise failed inference,
not a counterexample to the geometry of a particular generic polynomial.

## Frontier record

MODE / RESULT: FALSIFY/REPAIR. The simultaneous-all-pairs requirement is
removed, and the exact conditional Euler/support identity is proved.

FIRST GAP: prove the generic all-degree peripheral saturation (P), plus the
actual-path cusp compatibility (C). The latter is the direct generalization
of C/59's repaired cusp lemma; (P) is the new load-bearing obstacle.

SURVIVING CONDITIONAL SUFFIX: (P), (C), the local discriminant pair types,
C/31, and the `B_n` marking imply (6), hence `W<=1`, hence exclusion by C/60
when the pure-braid image is transitive.

NON-CLAIMS: no all-degree peripheral theorem, no generic-slice Lefschetz
import, no simultaneous pair marking, no extension outside the simple-flex/
simple-bitangent graph-dual family, and no JC2 closure.

NEXT DISTINCT ACTION: prove (P) for the special coefficient slice, either by
an exact all-degree braid transport of normalization generators or by a
theorem-level Lefschetz argument for the smooth discriminant peripheral
space with its hypotheses verified.
