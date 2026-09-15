# B16 principal open modulo scaling: a canonical one-variable finite algebra

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF, unreviewed**. Continuation
of `r7-b16-minimal-route-b-gpt-5-6-sol-20260915.md` and
`r7-b16-nb-support-gcd-gpt-5-6-sol-20260915.md`.

This note does not assert the final nonzero-source exclusion. It proves a
strict reduction of that exclusion: after localizing only at the quantity
`b` which is already nonzero on the B16 principal open, the full residual
algebra descends canonically to a finite algebra over ONE polynomial
invariant. The Route-B condition `eta != 0` becomes nilpotence of one
weight-zero element in that algebra. The construction keeps the `m=0`
stratum and does not choose a `(2d-1)`-st root in order to set `b=1`.

```text
TERMINAL CLAIM: (NB_d): no corrected normalized GGV solution with
  b*eta != 0, for every d>=5 and both leading roots.
ESTABLISHED INPUT: R6 residual-module Lemma 2 on main: the complete
  residual algebra is finite over K_d[b,m], with
  wt(b)=2d-1 and wt(m)=d.  Minimal Route B proves
  eta=[y^2]A has wt(eta)=2d-2 and mu0=b*eta/3.
NEW THEOREM: on D(b), the degree-zero algebra C_d is finite over
  K_d[chi], chi=m^(2d-1)/b^d, and (NB_d) is equivalent to nilpotence of
  psi=eta^(2d-1)/b^(2d-2) in C_d.
FIRST GAP AFTER THIS NOTE: prove psi nilpotent.  Equivalently, kill it
  in the generic K_d(chi)-fiber and in the finitely many exceptional
  chi-fibers which remain after a generic certificate.
FALSIFIER: a prime of C_d on which psi is nonzero.
FORBIDDEN: replace m by eta; invert m; drop chi=0; normalize b by choosing
  a root without tracking the residual finite group; infer generic
  nilpotence from finite generation alone.
CHECK: check_r7_b16_scaling_quotient.py (integer/weight normal forms).
```

## 1. Notation and input

Work componentwise over the complete leading-root algebra `K_d`; when it
splits, every statement below is applied to both factors. Put

    R_d = K_d[q_1,...,q_(d-2),m],
    B_d = R_d/I_d,

where `I_d=(R_(2d),...,R_(4d-4))` is the complete residual ideal and `m`
is the miner constant `q(0)=mu3`. Let

    p = 2d-1,
    h = 2d-2 = p-1.

The grading is

    wt(b)=p, wt(m)=d, wt(eta)=h.                              (1)

R6 Lemma 2 (`r6-resj-miner-astra-20260915.md`) proves, without inverting a
coefficient, that `B_d` is a finite graded module over the image of

    S=K_d[b,m].                                               (2)

That proof also permits homogeneous module generators: take homogeneous
components of any finite generating set.

Minimal Route B proves that the exact source-open needed for B16 is

    D(b*eta),                                                 (3)

not `D(b*m)`, and in particular the fiber `m=0` must remain.

The elementary number-theoretic fact driving the quotient is

    gcd(d,p)=gcd(d,2d-1)=1,
    d^(-1) = 2 mod p,                                        (4)

because `2d=p+1`.

## 2. The canonical scaling invariant

Localize only at `b`:

    D_d = B_d[b^(-1)].                                       (5)

This is a Z-graded algebra because `b` is homogeneous and invertible. Let

    C_d = (D_d)_0                                             (6)

be its degree-zero subalgebra. Define

    chi = m^p b^(-d).                                        (7)

Its weight is `pd-dp=0`, so `K_d[chi]` maps to `C_d`.

**Theorem 1 (finite one-variable scaling quotient).** `C_d` is a finite
module, hence a finite algebra, over `K_d[chi]`.

Proof. Choose homogeneous `S`-module generators `v_1,...,v_N` of `B_d`,
with `wt(v_i)=e_i`. For each `i`, there is a unique

    0 <= n_i < p

with

    e_i + d n_i = 0 mod p.                                   (8)

By (4), explicitly `n_i = -2e_i mod p`. Put

    a_i = -(e_i+d n_i)/p in Z,
    w_i = b^(a_i) m^(n_i) v_i in C_d.                         (9)

We claim the finitely many `w_i` generate `C_d` over `K_d[chi]`.
Every homogeneous degree-zero summand of an expression in the `v_i` has
form

    b^a m^n v_i,      a in Z, n>=0,
    ap+nd+e_i=0.                                             (10)

Reducing (10) modulo `p` gives `n=n_i+kp`. Since `0<=n_i<p` and `n>=0`,
necessarily `k>=0`. Equation (10) then gives `a=a_i-kd`, and therefore

    b^a m^n v_i = chi^k w_i.                                 (11)

This proves finite generation. No root of `b` was adjoined, and `m` was
never inverted. QED.

Two elementary but useful consequences are

    D_d=0  iff  C_d=0,                                       (12)

because a nonzero localization contains its degree-zero unit, and

    C_d/(chi) is finite-dimensional over K_d.                (13)

Thus the entire geometric `m=0,b!=0` sector is a finite scheme after the
scaling quotient; it is not a positive-dimensional residual search.

## 3. The Route-B open becomes one nilpotence test

Define the weight-zero element

    psi = eta^p b^(-h) in C_d.                               (14)

Indeed `wt(eta^p)=hp=wt(b^h)`. This invariant, unlike expressions which
multiply eta by a positive power of `m`, detects eta on the required
`m=0` stratum.

**Theorem 2 (exact B16 consumer).** The following are equivalent:

1. `(NB_d)`: `V(I_d) intersect D(b*eta)` is empty;
2. `eta` is nilpotent in `D_d=B_d[b^(-1)]`;
3. `psi` is nilpotent in `C_d`;
4. `psi=0` in the reduced finite `K_d[chi]`-algebra `(C_d)_red`.

Proof. (1)<->(2) is the Nullstellensatz applied after the legal localization
at `b`: emptiness of `D(eta)` is exactly `eta in sqrt(0)`. Since `b` is a
unit in `D_d`, `eta` is nilpotent iff `eta^p b^(-h)=psi` is nilpotent.
The element `psi` lies in `C_d`, and its powers are the same whether
computed in `C_d` or `D_d`, proving (2)<->(3). Finally an element of a
Noetherian ring is nilpotent iff it vanishes in the reduction, giving
(3)<->(4). QED.

Equivalently, `(NB_d)` has a homogeneous certificate of the form

    b^M eta^(pN) in I_d                                      (15)

for some `M,N>=0`. Conversely any (15) proves `(NB_d)`. This is not a
claim of a uniform bound on `M,N`; it is the denominator-cleared form of
the exact invariant nilpotence problem.

The theorem is strictly tailored to B16. It does not demand `b` itself be
nilpotent and therefore does not reintroduce the stronger `(Res_j)` gap.

## 4. A second invariant and the exact m=0 / m!=0 split

There is a smaller eta-normalization on the open `m!=0` sector:

    z = m^2 eta b^(-2) in C_d,                               (16)

because

    2d+h = 4d-2 = 2p.

The three invariants satisfy the exact identity

    z^p = chi^2 psi.                                         (17)

This is equality of monomials, not a residual consequence.

Hence:

- on `chi!=0` (geometrically `m!=0` after `b!=0`), `psi` is nilpotent iff
  `z` is nilpotent;
- on `chi=0`, `z` loses eta information and must NOT replace `psi`.

This is the algebraic reason the `m=0` guard in the preceding Route-B note
is essential. The special fiber is nevertheless finite-dimensional by
(13), so it is an exact finite Artinian subproblem:

    psi nilpotent in C_d/(chi).                               (18)

On the complementary open the target is

    z nilpotent in C_d[chi^(-1)].                             (19)

No source stratum is lost by the pair (18)-(19).

## 5. Generic fiber plus finitely many exceptional invariant values

Let

    F=Frac(K_d[chi])

componentwise, and set `C_gen=C_d tensor F`. It is a finite-dimensional
commutative `F`-algebra.

**Corollary 3 (generic/exceptional reduction).** If `psi` is nilpotent in
`C_gen`, then there exist `N>=1` and a nonzero `f(chi) in K_d[chi]` such
that

    f(chi) psi^N = 0 in C_d.                                 (20)

Consequently a nonzero geometric value of `psi` can occur only above the
finitely many roots of `f`; proving nilpotence in those fibers completes
`(NB_d)`.

Proof. Nilpotence in the localization at the nonzero polynomials means
`psi^N/1=0` for some N. By the definition of localization, some nonzero
`f(chi)` annihilates `psi^N` in `C_d`. Away from `V(f)`, `f` is a unit and
`psi^N=0`. There are finitely many roots over an algebraic closure. QED.

This gives a precise fallback hierarchy:

1. prove generic nilpotence over `K_d(chi)`;
2. extract one denominator `f_d(chi)`;
3. inspect only its finitely many invariant fibers, including `chi=0` if
   it appears.

A proof of generic nilpotence is not supplied here. Finite generation by
itself does not imply it.

## 6. Trace consumer for the many-point lane

Let

    r = dim_F C_gen.

If `r=0`, then the entire `b!=0` solution scheme is already supported over
finitely many chi-values. If `r>0`, multiplication by `psi` is an
`F`-linear endomorphism `M_psi` of `C_gen`.

In characteristic zero,

    psi nilpotent in C_gen

is equivalent to

    Tr(M_psi^k)=0,    k=1,...,r.                              (21)

Reason: after extending to an algebraic closure, the eigenvalues of
multiplication are the values of `psi` at the reduced geometric points,
with algebraic multiplicities. Vanishing of the first `r` power sums is,
by Newton identities, equivalent to characteristic polynomial `T^r`.
That is equivalent to nilpotence of the multiplication operator, hence of
`psi` in the finite algebra.

Thus the existing many-point/trace work has an exact scalar consumer: it
need not prove all low coordinates vanish. It is enough to prove the
finite list (21) as rational identities in the single invariant `chi`.
After denominator clearing, Corollary 3 handles the exceptional fibers.

No claim is made here that the existing trace formulas already imply
(21); that is now the first concrete continuation target.

## 7. Interaction with support-gcd pruning

The previous note proved that any geometric point on `D(b*eta)` has either

- active-drop gcd 1; or
- active-drop gcd 2, with `m!=0`, `d` odd, and the three semigroup
  conditions recorded there.

The scaling quotient preserves active support: multiplying a point by the
weight action rescales nonzero coordinates but does not change which are
zero. Therefore any prime of `C_d` with `psi!=0` is represented by one of
exactly those two support types. In addition:

- the gcd-2 sector lies over `chi!=0`, so it may use the smaller invariant
  `z` in (16);
- the `chi=0` special fiber contains only the gcd-1 Route-B sector.

This is a genuine narrowing of the remaining work, but semigroup necessity
is not promoted to sufficiency.

## 8. First gap and controls

**First gap.** Prove `psi` nilpotent in `C_d` for every `d>=5` and both
leading roots. The preferred continuation is the generic trace criterion
(21), followed by the finite exceptional fibers from (20).

Controls:

- `m=0` is retained as `chi=0`; no inversion of `m` occurs.
- `eta=0,b!=0` remains allowed and simply gives `psi=0`, exactly as minimal
  Route B requires.
- both leading roots are retained componentwise.
- the construction uses the COMPLETE residual algebra from R6 Lemma 2,
  not the prefix ideal and not a partial-row model.
- `C_d` finite over `K_d[chi]` does not imply `psi` nilpotent; Corollary 3
  explicitly assumes generic nilpotence.
- no finite-d computation is extrapolated.
- no positivity, real ordering, coefficient localization, discriminant
  inversion, or root normalization is used.

`check_r7_b16_scaling_quotient.py` verifies (4), all displayed invariant
weights, (17), and the unique residue normal form (8)-(11) for d=3..150
and a large range of generator degrees. The theorem itself is the exact
integer argument above, not an inference from those finite checks.
