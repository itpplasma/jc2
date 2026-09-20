# General simultaneous Nori intersection/genus ledger

20 September 2026. **PROVED-HERE (author proof; independent review pending).**
Author route: Luna mechanical proof work, with no delegation.  Source pin:
`jc2@a0d1429d37be06d1a2841bc8a28efc0485c280ab`.  This packet is a general
ledger and application interface; it is not a proof that the actual JC2
resolution trees satisfy its positivity inequalities.

The load-bearing prior packet is `C/01-nori-nodal-exclusion.md` (blob
`a18fd24f7bfe1950a7374910139fad9dbb0db0e1`) and its independent review
`C/02-luna-review-nori-nodal-exclusion.md` (blob
`3951f9710ac7b9a141a3d07287ae52cad6126936`).  The imported theorem is Nori,
Proposition 3.27, recorded as `NORI83-P327` in the literature registry
(registry blob `988adf5f64c60143aa57cb4822ddde374f368345`).  The
source/nonproper notation used for the common-infinity case is the framework
packet `research/unblock-round-20260920/00-framework.md` (blob
`e7ad0d214fe34d5cd8f50e0f88bcd7502f1ad1a1`).

## 1. Exact statement and notation

Let

    D = C_1 union ... union C_k subset A^2_C

be a reduced union of distinct irreducible polynomially parametrized rational
curves.  Write `bar C_i` for the projective closure in `P^2`.  Let

    d_i = deg(bar C_i)

be the **projective degree of the image**, not the degree of a possibly
non-proper source parameter.  Equivalently, if a proper normalization has
coordinate degrees `(m'_i r,m'_i s)` in the Chau frame with `r<s`, then
`d_i=m'_i s`; no assumption `m'_i=1` or `gcd(m'_i r,m'_i s)=1` is made.
The proof below uses only that the normalization of `bar C_i` is `P^1`.
Polynomial parametrization gives one place at infinity in the standard
nonproper-set setting, and all components may have the same point of `L_infty`.
The ledger itself also remains valid if a rational component has more than one
place, provided all of its infinity centers are included.

Choose one simultaneous sequence of point blowups

    pi : X -> P^2

resolving `D union L_infty` with the following stopping conditions.

* Every strict transform `C_i` is smooth at infinity and has no finite
  singularities except ordinary self-nodes.
* Every finite intersection of two distinct strict transforms that is retained
  is a transverse intersection of two smooth branches, and no three branches
  meet there.  These are the retained **pair nodes** of the reduced union.
* With `E` the reduced total transform of `L_infty` together with every
  exceptional divisor created by the sequence, each `C_i` meets `E` only at a
  smooth point of `E`, transversely.  In particular, a branch is not left at
  an intersection of two boundary components.

The sequence includes: all finite nonnodal resolution centers; centers needed
to separate nontransverse component pairs or component/boundary contacts;
centers at the common infinity; and the final multiplicity-one blowups needed
for the last transversality/SNC condition.  It is important that this is one
global list of centers, not a different resolution chosen for each component.

Index the global centers by `b`.  If `C_i^(b-1)` is the strict transform just
before the `b`-th blowup, define

    m_{i,b} = mult_{p_b}(C_i^(b-1))  if p_b lies on C_i^(b-1),
              0                       otherwise.

Thus a smooth center on `C_i` has `m_{i,b}=1`, a center required by another
component has `m_{i,b}=0`, and a common center carries one entry for every
component through it.  Let `n_i` be the number of ordinary finite **self**-
nodes of `C_i` left unblown.  A retained transverse pair node is a node of
the union `C=union_i C_i`, but is not a self-node of either component and is
not included in `n_i`.

Then for every `i`,

    C_i^2 - 2 n_i = 3 d_i - 2 - sum_b m_{i,b}.             (L)

The sum is over the global center list, including zero entries.  Consequently
the Nori component inequality is available whenever

    sum_b m_{i,b} < 3 d_i - 2       for every i.           (P)

No assertion is made here that (P) holds for every actual nonproper divisor.
Equality is not enough: Nori requires strict positivity.

## 2. Blowup and genus proof

Let `C_i^(N)` be the final strict transform.  At a center `p_b`, the total
transform identity is

    pi_b^* C_i^(b-1) = C_i^(b) + m_{i,b} E_b,

where the term is absent when `m_{i,b}=0`.  The exceptional curve has
self-intersection `-1`, and the projection formula gives

    (C_i^(b))^2 = (C_i^(b-1))^2 - m_{i,b}^2.

Starting with `(bar C_i)^2=d_i^2` and iterating therefore gives

    C_i^2 = d_i^2 - sum_b m_{i,b}^2.                       (2.1)

This formula explains why centers for another component cannot simply be
discarded: they contribute `0` for `C_i` when off it, but contribute `1` when
the smooth branch of `C_i` passes through the same center.

For a reduced plane curve branch at a point of multiplicity `m`, one point
blowup gives the delta recursion

    delta_p(C) = m(m-1)/2 + sum_{p' over p} delta_{p'}(C').

Apply this recursively to `C_i`, using every center at which its strict
transform passes.  The resolution conditions leave only ordinary self-nodes;
all other singularities, including the one-place infinity singularity, have
been exhausted by the center list.  A smooth separation or terminal center
has `m=1` and contributes zero to delta, as it should.  Since the normalization
of `bar C_i` is `P^1`,

    (d_i-1)(d_i-2)
      = 2 n_i + sum_b m_{i,b}(m_{i,b}-1).                 (2.2)

The pair nodes do not occur in (2.2): they are smooth points of each
individual `C_i`.  They matter below for the assertion that the *union* is a
nodal divisor, not for the arithmetic genus of one component.

Substitute (2.2) into (2.1):

    C_i^2 - 2 n_i
      = d_i^2 - sum_b m_{i,b}^2
        - ((d_i-1)(d_i-2) - sum_b(m_{i,b}^2-m_{i,b}))
      = d_i^2 - (d_i^2-3d_i+2) - sum_b m_{i,b}
      = 3d_i - 2 - sum_b m_{i,b}.

This proves (L), including `m'_i>1`, common infinity, finite nonnodal
resolution, off-component zeros, smooth shared centers, retained pair nodes,
and terminal multiplicity-one centers.  The familiar coprime irreducible
formula is the special case in which the infinity multiplicity sequence is
computed separately and all finite non-node costs are then added.

### Genus repair

Rationality is load-bearing only in (2.2).  If the normalization has genus
`g_i` instead, the exact repaired identities are

    (d_i-1)(d_i-2)
      = 2g_i + 2 n_i + sum_b m_{i,b}(m_{i,b}-1),

and

    C_i^2 - 2 n_i = 3d_i - 2 - sum_b m_{i,b} + 2g_i.

Thus one must not apply (L) to a positive-genus component merely because a
parametrization or a finite arithmetic profile looks rational.

## 3. Exact simultaneous Nori interface

Use the imported form of Nori Proposition 3.27 as follows.  Put

    C = union_i C_i subset X.

Nori applies simultaneously if all of these conditions hold:

1. `X` is smooth projective and `C` is a reduced nodal divisor: the only
   singularities of each component are ordinary self-nodes, and every retained
   component intersection is one transverse two-branch pair node.  No triple
   point or nontransverse pair may remain.
2. `E` is a divisor meeting `C` transversely at smooth points of `E`; the
   construction above ensures this by the terminal multiplicity-one centers.
3. For every component, `C_i^2 > 2 n_i`.  By (L), (P) is a sufficient exact
   test for this condition.

Then

    ker[ pi_1(X minus (C union E)) -> pi_1(X minus E) ]

is abelian (and Nori's finite-index centralizer conclusion is available at
the imported scope).  The theorem is componentwise: all inequalities must
hold at once.  A single failed component does not permit applying Nori to the
whole union.  If a convention for “nodes on `C_i`” counts incident pair nodes
as well as self-nodes, replace `n_i` in the Nori hypothesis by that larger
incidence count; (L) is deliberately stated for self-nodes, the convention
used by the reviewed coprime packet.

## 4. When the base complement is simply connected

Let `S_fin` be the finite set of images in `A^2` of all affine blowup centers.
If `E` is the **full** reduced total transform of `L_infty` and of every
exceptional divisor from every chosen affine or infinity blowup, then

    X minus E  ~=  P^2 minus (L_infty union S_fin)
              ~=  A^2 minus S_fin.                         (4.1)

The first isomorphism is the blowup isomorphism away from the removed total
transform.  A finite subset of complex `A^2` has real codimension four, so
`A^2 minus S_fin` is simply connected (a loop bounds a disk after a general
position perturbation).  Hence in this full-boundary case

    pi_1(X minus E) = 1,

and Nori makes `pi_1(A^2 minus D)`, identified with
`pi_1(X minus (C union E))`, abelian.

This last inference is not valid for a partial boundary.  If exceptional
divisors over some affine centers are omitted from `E`, or if a divisor in
the boundary is retained instead of removed, `X minus E` need not be
`A^2` minus finitely many points and its fundamental group need not vanish.
In that situation Nori still gives an abelian kernel, but not an abelian
whole complement.  Likewise, leaving a common-infinity triple point or a
nontransverse pair unresolved violates the nodal/transversality hypotheses;
the ledger identity alone does not repair that failure.

For an actual Keller map, the reviewed theorem
`UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM` may then consume an abelian
complement when `D` is the **complete** nonproper set.  This is a conditional
consumer of the ledger: the present note neither proves completeness nor
positivity (P) for all source trees, and it does not close JC2.

## 5. Exact arithmetic oracle and controls

`check_general_nori_ledger.py` is an independent integer oracle.  It checks
the self-intersection formula and the genus equation separately for several
component profiles sharing one global center list, including zero entries
off a component, smooth shared centers, a retained pair-node count, terminal
ones, and a degree `d=6=2*3` profile representing `m'>1`.  It also checks the
genus repair for positive genus and deliberate mutations (wrong node count,
wrong off-component zero, omitted terminal metadata, and the tempting
`sum(m^2)` replacement).  It does not construct plane curves or certify an
embedded resolution, so its range is exact arithmetic support for (L), not a
geometric proof.

Run from the research checkout:

    python3 research/frontier-global-20260920/C/check_general_nori_ledger.py

Author replay (Python 3, exact integer arithmetic), script SHA-256
`5d62961751c2e8cda6eeb2b27d1140eac5c5fcfe75b605fe241c74f9be818ba2`, exited
zero with:

    mutation rejected: wrong self-node count
    mutation rejected: off-component zero replaced by one
    mutation rejected: terminal multiplicity-one center omitted
    mutation rejected: sum(m^2) used as the linear cost
    C1 degree-3 rational cusp ledger: d=3, sum(m)=5, n=0, C^2-2n=2
    C2 degree-4 rational component with two retained self-nodes: d=4, sum(m)=5, n=2, C^2-2n=5
    C3 degree-6 (m-prime=2) rational component: d=6, sum(m)=8, n=6, C^2-2n=8
    PASS: 3 global-center rational profiles, pair-node convention, positive-genus repair, and 4 mutations.

This is an arithmetic replay by the author, not an independent geometric
resolution or Nori review.

## 6. Scope and open boundary

This packet supplies the reusable ledger needed before any multi-component
Nori application.  It does not show that a given polynomial Keller pair has a
resolution satisfying (P), does not exclude `m'_i>1` trees, and does not turn
common infinity into componentwise positivity.  Pair nodes are retained only
when they are genuinely transverse and isolated; singular or tangent pair
contacts must be blown up and their smooth-center multiplicities charged.
The remaining universal C theorem is still the source-labelled incompatibility
for all admissible covers and marked trees.
