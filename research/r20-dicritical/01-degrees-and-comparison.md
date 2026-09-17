# Dicriticality, the limit map, and the degree comparison with Chau

17 September 2026. Status: AUTHOR-PROOF, conditional on (H-gen) from
`00-branch-construction.md`. Independent review required. Terminal verdict:
OPEN.

## 1. P-dicriticality is automatic; the real question is Q

Along the branch of note 00 section 3, `P(x(sigma),y(sigma))=p` exactly for
every sigma: `x(sigma)->0`, `y(sigma)->infinity`, `P` has a finite, generically
nonzero, limit. This matches the natural reading of CHAU07-DICRIT's
"horizontal for P ... with exponent zero": P does not blow up or vanish along
phi. We do **not** independently confirm Chau's precise formal wording of
"both exponents zero" (the primary source's own phrasing is terse and was not
re-derived here) — this is a caveat, not a gap that blocks the argument,
because A_f-membership below is verified directly from the PRIMITIVE
definition of A_f (research/literature/01-nonproper-value-set.md section 1:
a sequence in the domain escaping to infinity whose image converges), exactly
as R17 note 12 already does without invoking the dicritical machinery as an
intermediate step. So: **the branch is dicritical for P by direct
verification; whether it is additionally "dicritical" in Chau's own technical
sense is not separately checked.**

The task anticipated dicriticality itself as "the first thing that can fail."
It does not fail here in the way expected — see section 2.

## 2. Q's limit: the differential computation, generalized

`J(P,Q)=kappa` everywhere (Keller pair, CHAU07-LINECOMP: no singular points at
all), so `dQ = -kappa*dx/P_y` holds globally, unchanged from note 12 eq. (13).

**H at a repeated root.** Write `H(X):=(d-n/B)G(X)+(A/B)X G'(X)`, the same
companion polynomial note 12 uses (its eq. before (11)). With `G=C^r`,

    H(X) = C(X)^{r-1} * [ (d-n/B)*C(X) + (Ar/B)*X*C'(X) ].            (5)

Near `X=alpha` (order `mu` in `C`), the bracket's second term dominates
(order `mu-1 < mu`) with leading coefficient `(Ar*mu*alpha/B)*c0`, nonzero
because `alpha!=0` (a chosen NONZERO root) — no genericity needed here. Hence

    ord_X(H at alpha) = (r-1)*mu + (mu-1) = r*mu - 1 = k-1,   EXACTLY.  (6)

This is an unconditional identity given `alpha!=0`; it reduces correctly to
"order 0" (`H(X0)!=0`) at the formal boundary `k=1`, reproducing note 12's
simple-root case. Verified independently by `check_dicritical.py`
(`H_factorization_*`, `H_order_*`: sympy expands (5) directly and computes
the vanishing order at `alpha` by successive differentiation, never using
formula (6) itself).

**P_y along the branch.** Every monomial of P on the face E contributes to
`P_y` at the SAME tau-order `n-B(d-1)` (direct computation: for `(i,j)` on E,
the y-derivative exponent is `Ai-B(d-j-1) = (Ai+Bj)-B(d-1) = n-B(d-1)`,
independent of which face point), with X-coefficient exactly `H(X)`;
off-face terms contribute at strictly higher tau-order. Substituting the
branch `X(tau)-alpha ~ tau^{1/k}` and using (6):

    ord_tau(P_y) = [n-B(d-1)] + (k-1)/k.                                (7)

**Passing to the uniformizer sigma** (`tau=sigma^k`, `x(sigma)` as in note 00
section 3, so `ord_sigma(dx/dsigma)=Ak-1`):

    ord_sigma(dQ/dsigma) = ord_sigma(dx/dsigma) - ord_sigma(P_y)
                          = (Ak-1) - [k*(n-B(d-1)) + (k-1)]
                          = k*M0,                                       (8)

where `M0 := A-1+B(d-1-lambda) >= 0` is the SAME nonnegative-integer face
invariant note 12 introduces (eq. 14) — it depends only on the face data
`A,B,d,lambda`, not on which root `alpha` or its multiplicity. **Since k>=1
and M0>=0, `k*M0>=0` always: Q has a finite limit along the branch
unconditionally**, for every repeated root, not only when `M0>=1`. (An earlier
draft of this computation, done directly in tau-orders instead of the
sigma-uniformizer, mis-tracked the `d(tau)=k*sigma^{k-1}d(sigma)` Jacobian and
suggested a spurious `M0=0` failure mode; the sigma computation in (8),
cross-checked two independent ways and verified symbolically as an abstract
identity in `r,mu,A,B,d,n` by `check_dicritical.py`
(`order_arithmetic_kM0_identity`), is the corrected, load-bearing one.)

So: `q0(p) := lim_{sigma->0} Q(x(sigma),y(sigma))` exists and, by the same
finite-coefficients argument as note 12 section 3 (finitely many Taylor
coefficients of the branch, each polynomial in `p`, feed the sigma^0
coefficient of the finite polynomial Q), `q0 in C[p]`.

## 3. The image curve and its proper parameterization degrees

For every `p` where (H-gen) holds (generically all of C, cofinite by
construction unless `G1(alpha,0;\cdot)` vanishes identically in `p`, a further
degeneracy not excluded here), the branch gives `(p,q0(p)) in A_f` directly
from the definition. As `p` ranges over C, this sweeps

    { (p, q0(p)) : p in C },                                            (9)

a graph over the P-coordinate, properly parameterized by `xi=p` via
`xi -> (xi, q0(xi))` — a closed embedding (the first coordinate is literally
`xi`), hence a bona fide "proper" parameterization in Chau's sense. Since A_f
is a closed curve (JEL93-T15/CHAU04-C1) and (9) is itself a closed irreducible
curve contained in it, (9) equals an entire irreducible component of A_f.

**Degrees: (1, deg q0), independent of k.** This is the key correction to the
programme in research/literature/01-nonproper-value-set.md section 3, which
guessed the image would be parameterized in the shape `xi -> (xi^k, q(xi))`,
i.e. degree `k` in the first coordinate. That ansatz conflates the SOURCE
ramification `k` (how many sheets of the blown-up domain converge on
`alpha`) with the TARGET curve's own intrinsic parameterization degree. The
construction actually carried out here sweeps the image by the TARGET
parameter `p`, not the source parameter `sigma` or `X`; the resulting map has
first-coordinate degree exactly 1 regardless of `k`, because `P` is held
exactly equal to `p` along the whole branch by construction (section 1 of
note 00). `k` never appears in the degree pair; it only controls how the
SOURCE branch is built.

## 4. Comparison with CHAU04-T1

CHAU04-T1 forces `(1,deg q0) = (m r, m s)` for one integer `m>=1`, so
`m*r=1`. Since `r>=2`, this is impossible (`DERIVED_NOGRAPH_*` in
`check_dicritical.py`, and this is exactly DERIVED-NOGRAPH's general form
already registered in `docs/literature-statements.yaml`, applied here to the
parameterization `xi->(p,q0(p))` rather than to note 12's simple-root
construction). If instead `q0` is constant, (9) is the affine line `{Q=q0}`,
isomorphic to C, forbidden outright by CHAU07-LINECOMP without needing
DERIVED-NOGRAPH at all. Either way: **a repeated-face branch satisfying
(H-gen), for generic p, cannot exist** — the same contradiction note 12
reaches for simple roots now reaches every totally-ramified repeated root.

## 5. The r|k conjecture

`k=r*mu` (note 00 section 1) makes `r|k` true for EVERY nonzero root of every
first mixed face, unconditionally — **CONFIRMED**, but as an immediate
corollary of the shared-face theorem alone (`research/r17/
repeated-face-global-closer/03-signed-face-adapter-and-prior-art.md`), not of
the CHAU04-T1 degree comparison this note carries out. The degree comparison
that actually does the excluding is `1` vs `m*r` (section 4), not `k` vs
`m*r`; `r|k` plays no role in the exclusion mechanism once the correct
parameterization (9) is used. The programme's proposed route (compare `k` to
`m*r` directly) is therefore not the operative one; it is superseded by
section 4's DERIVED-NOGRAPH argument.

STATUS: AUTHOR-PROOF (conditional on H-gen, inherited from note 00).
Terminal verdict: OPEN.
