# Independent Luna proof audit: C/86 graph-dual finite intersections

VERDICT: PASS, with the stated scope.

The claimed finite affine intersection ledger is proved for every pair of
distinct monic complex polynomials of the same degree `n>=3`; no genericity
of either polynomial, of its critical points, or of the contacts is used.
The source does not prove that the contacts are ordinary nodes, and does not
prove the product-union geometric hypotheses used by C/87.

## Frozen source

- Source: `/home/ert/proj/jc2/research/frontier-global-20260920/C/86-graph-dual-finite-intersection.md`
- Source SHA-256 before reading: `c0bad4ca9aa4a7df4639c7aa3fc8e1d55547b841d0465ca49506102cc1d2a0fa`
- Git blob hash at the same check: `efa1c2ba28152158c3543e7377b294d95ba3f87c`
- The file was untracked in the research worktree; the source SHA was
  rechecked after the audit and was unchanged.

## First bad bridge

None within C/86's stated theorem. In particular, the delicate bridge from
the discriminant pullback degree to *reduced* curve intersection multiplicity
is valid after checking normalization and generic discriminant order below.
The first unsupported downstream upgrade is exactly the one disclaimed by
C/86: treating the ledger as a count of ordinary mutual nodes, or applying
it without separately establishing distinct components, smooth transverse
contacts, and no triples.

## Independent check of the proof

Write

`phi_f(t)=(-f'(t),t f'(t)-f(t))` and
`Delta_g(a,b)=disc_z(g(z)+a z+b)`.

1. The discriminant differential used in (2) is correct. If
   `F_0=(w-1)^2 Q`, with `Q` monic, squarefree, and `Q(1)!=0`, the two
   roots splitting from `1` have squared difference
   `-4 epsilon H(1)/Q(1)+O(epsilon^2)`. Their cross terms contribute
   `Q(1)^4`, so the first differential is
   `-4 H(1)Q(1)^3 disc(Q)`. This applies to all lower-degree monic
   directions used here.

2. The formal valuation computation is uniform in `f`. With `u=1/t`, the
   rescaled polynomial is monic and `P=B+E`, where

       B=P_n+sum c_j u^(n-j)(w^j-jw+j-1),
       P_n=w^n-nw+n-1.

   Every summand in `B` has a double factor `(w-1)^2`; hence
   `B=(w-1)^2 Q(u,w)` in `C[[u]][w]`, with `Q(0,w)=Q_n`. The derivative
   `P_n'=n(w^(n-1)-1)` shows that the only repeated root of `P_n` is `1`,
   and `Q_n(1)=n(n-1)/2` is nonzero; therefore `Q_n` is squarefree.

   If `h=g-f=h_d z^d+...`, then every coefficient of `E` has
   `u`-valuation at least `n-d`, and `E(1)=h_d u^(n-d)+...`. The linear
   discriminant term has nonzero coefficient
   `K=-4 Q_n(1)^3 disc(Q_n)`. All coefficient functions of the linear term
   lie in `C[[u]]`, and every Taylor term quadratic in `E` has valuation at
   least `2(n-d)>n-d` because `d<=n-1`. Thus

       disc_w(P)=K h_d u^(n-d)+O(u^(n-d+1))

   with no possible hidden negative valuation. This also handles constant,
   linear, and highly special `h` without a generic-contact assumption.

3. Root rescaling gives, as a polynomial identity in `t` (first for
   `t!=0`, then by polynomial continuation),

       Delta_g(phi_f(t))=t^(n(n-1)) disc_w(P(1/t,w)).

   The displayed valuation is therefore exactly the degree
   `n(n-1)-(n-d)=n(n-2)+d`, and the pullback is nonzero. Nonzero pullback
   also proves that `D_f` and `D_g` have no common component.

4. The reduced-equation step is sound. The repeated-root incidence for `g`
   is parametrized by `v -> (-g'(v),vg'(v)-g(v))`; it is finite because
   `v` satisfies the monic equation obtained from `g'(v)+a=0`, and it is
   generically one-to-one because at a generic smooth point
   `db/da=-v`. Thus `A1` is the normalization of the affine image. At a
   generic point, `g''(v)!=0` and there is no second double root, so varying
   `b` gives a transverse direction and the discriminant differential is
   nonzero. Consequently `Delta_g` has generic order one on its irreducible
   zero set `D_g`, hence is a scalar times its reduced equation, not a
   positive power. The same holds for `D_f`.

5. For plane curves without a common component, the local intersection
   multiplicity is the sum over normalization branches of the order of the
   other reduced equation. Pulling back to the `t`-normalization of `D_f`
   therefore sums to the degree of the nonzero polynomial above. This
   remains correct at cusps, self-nodes, ramification points, and multiple
   parameter preimages; no smoothness or transversality is silently used.

## Nongeneric and low-degree controls

An independent exact discriminant calculation (SymPy, over exact integer
coefficients; used only as a sanity control) gave the predicted degree for
all `3<=n<=6` and every `0<=d<n`, using a nonspecial `f` and
`g=f+7z^d+3z^(d-1)` where applicable. Deliberately singular controls with
`f=z^n` also agree:

- `n=3,d=0`, `g=z^3+2`: pullback
  `-108(2t^3+1)`, degree `3`.
- `n=4,d=3`, `g=z^4+2z^3`: pullback
  `16 t^8(864t^3-72t^2+128t-243)`, degree `11=4(4-2)+3`.
  The order-eight factor at the singular parameter `t=0` is retained,
  illustrating why normalization orders, rather than only transverse node
  counts, are required.
- `n=5,d=2`, `g=z^5+3z^2`: pullback has degree `17=5(5-2)+2`
  (with a nontrivial factor `t^5` at `t=0`).

The argument itself, rather than these finite controls, covers arbitrary
lower coefficients and every allowed `d`, including vertical translates
(`d=0`).

## Consumer boundary and surviving suffix

With `r=n-1`, the exact formula gives
`I_fin=r^2-1+d >= r^2-1`. C/87 may use this inequality for a pair of
distinct graph-dual components satisfying C/86's monic equal-degree
hypotheses. C/86 does not supply C/87's independent assumptions that all
these finite contacts are smooth transverse ordinary nodes and that no
triple points occur; those remain explicit hypotheses. It also supplies no
peripheral, product-group, marking, or source-Euler conclusion.

REOPEN if the consumer needs n<3, allows nonmonic unequal-leading terms,
identifies the finite ledger with ordinary-node cardinality without a
transversality/no-triples proof, or uses a nonreduced/shared component.
