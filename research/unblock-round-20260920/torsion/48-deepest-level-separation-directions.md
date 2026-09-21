# The conjugate-separation direction space of a deepest special-infinity member is the level direction space cut by its tail coefficients; exact reach of the separation cyclicity route on the deepest level

Author: Fable/Claude (geometry lane), 21 September 2026. Status: AUTHOR-PROOF
(elementary Laurent-series algebra) plus exact computations
(`sage/deepest_separation_directions.py`, sympy, exact rationals).
Consumer: PLAN lanes 2 and 3 (deep special infinity; protected deformations).
It reads Astra's `C/infinity-separation-conductor-20260921.md` (AUTHOR-PROOF,
under review) at its literal definitions and does not promote it. JC2 open.

## 0. Contract

    CLAIM: for a birational deepest-level member (p,q) of type (m'r, m's),
           m'>=2, gcd(r,s)=1, the separation space V_inf of Astra's packet is
           contained in the deepest-level direction space L_0 of torsion/42,
           and equals the subspace of L_0 cut by finitely many linear "tail"
           conditions at NEGATIVE z-exponents k in [e_(m'), -1]. Exact count
           and a closed-form sufficient condition for a non-shear direction.
    SOURCE: monic p,q in C[t], z=p^(1/n) (n=m'r), w=z^(m')=p^(1/r), tau(z)
           the inverse branch with p(tau(z))=z^n; deepest normal form
           q=Pol_(>=1)(Qt(w))+c, Qt monic of degree s, Qt(0)=0 (C/277 PASS).
    INPUTS: established: torsion/42 normal form (C/277 scoped PASS);
           author: Astra's definitions (1)--(3) and Theorems A/B (unreviewed);
           this note proves only statements about the linear space V_inf/V.
    DELTA: (i) V_inf subset L_0 always; (ii) the separation conditions from
           divisors d of n with d not | m' are VACUOUS; (iii) the reach of
           Astra's Theorem B on the deepest level is exactly the members
           whose tail conditions plus finite local-algebra conditions leave a
           non-shear level direction; sufficient: delta_bad < s-2-floor((s-1)/r)
           when the t^(-1) tail coefficient of Qt(w) is nonzero.
    FIRST GAP: none in the linear algebra; the source consequence is
           conditional on Astra's Theorem B and its review.
    CONTROLS: C/293's (4,6) member (shear-only, matches: s=3 gives bound 0);
           p=t^4+t, Qt=w^5 (nu_1=0, three conditions, shear-only, matches).
    OUTPUT: this note, the exact script and its data table (section 5);
           consumer: lane 2 (which deepest members still need a corridor/core
           producer) and lane 3 (deepest members are NOT uniformly shear-only).
    CHECK: replay the script; review Propositions 1--3.

## 1. Setting and Astra's space, recalled at the literal definitions

Let `n=deg p`, `deg q=n_2`, `C(p,q)=C(t)`. With `tau(z)=z+O(1)` the inverse
branch of `p^(1/n)`, put `Q(z)=q(tau(z))`, a Laurent series of degree `n_2`.
For every divisor `d>1` of `n`,

    e_d = max{ k : [z^k]Q(z) != 0, d does not divide k }      (1)

(finite by birationality). Astra's space is

    V_inf = { m in C[t], deg m < n_2 :
              [z^k] m(tau(z)) = 0 whenever k >= e_d and d not | k, all d|n, d>1 },

and `V = V_inf intersect I`, where `I` is the subring of `C[t]` preserving the
completed local algebras of the finite non-node singular points (C/265).
Astra's Theorem B (author): if `V` contains `m` not in `C[p]`, then
`pi_1(A2 \ Gamma)=Z` and the curve is excluded as a complete Keller support.

## 2. Deepest members: the tail and the level directions

Let `(p,q)` be a deepest member of type `(m'r, m's)`, `m'>=2`, so
`q = Pol_(>=1)(Qt(w)) + c` with `w = p^(1/r)` (Laurent series in `t`) and
`Qt` monic of degree `s`, `Qt(0)=0`. Substituting `t=tau(z)` and using
`w(tau(z)) = z^(m')` exactly,

    Q(z) = Qt(z^(m')) + c - N_Q(tau(z)),      N_Q := [Qt(w)]_(<=0, in t),   (2)

and `N_Q(tau(z))` has `z`-degree `<= 0` because `tau(z)=z+O(1)` and its inverse
have the same shape. Write `R := c - N_Q(tau(z))` (the tail, degree `<= 0`).

**Lemma 2.1.** For every `d | m'`, `d>1`: `e_d <= -1`; and `e_d = -oo` for
some such `d` is impossible for a birational member.

Proof. The positive part of `Q` has only exponents `m'j`, all divisible by
`d`. The tail has degree `<= 0`, and `k=0` is divisible by `d`. So every
admissible `k` in (1) is `<= -1`. If no admissible `k` existed for some
`d | m'`, then `Q(z)` would be invariant under `z -> zeta_d z`; as `p=z^n` is
invariant too, the `d` conjugate parameters would have equal `(p,q)`, so
`[C(t):C(p,q)] >= d > 1`. QED.

**Lemma 2.2 (vacuous divisors).** If `d | n` and `d` does not divide `m'`,
then `e_d = m's = deg q` and the corresponding conditions in `V_inf` are
vacuous for every direction of degree `< m's`.

Proof. Suppose `d | m's`. Then `d | gcd(m's, m'r) = m' gcd(s,r) = m'`,
contradiction. Hence `d` does not divide `m's`, and `[z^(m's)]Q = 1`, so
`e_d = m's`. A direction has `deg_t m < m's`, and `deg_z m(tau(z)) = deg_t m`,
so no coefficient at `k >= m's` exists. QED.

**Proposition 1 (V_inf lies in the level).** `V_inf` is contained in the
fixed-`p` deepest-level direction space

    L_0 = { Pol_(>=1)(A(w)) + c_0 : A in C[w], deg A <= s-1, A(0)=0, c_0 in C },
    dim L_0 = s.

Proof. Take `d=m'` in (1)--(2): by Lemma 2.1, `e_(m') <= -1`, so every
`m in V_inf` has `[z^k] m(tau(z)) = 0` for ALL positive `k` not divisible by
`m'`. The positive part of `m(tau(z))` is therefore a polynomial `A(z^(m'))`
with `deg A <= (m's-1)/m'`, i.e. `deg A <= s-1`. The C/277 normal-form
argument (nonpositive `z`-degree is preserved by `t <-> z`) then gives
`m = Pol_(>=1)(A(w)) + c_0`. Uniqueness of `(A,c_0)` gives the dimension. QED.

## 3. The exact conditions and their count

For `m = Pol_(>=1)(A(w)) + c_0 in L_0` write `N_A := [A(w)]_(<=0, in t)` and

    m(tau(z)) = A(z^(m')) + c_0 - N_A(tau(z)),        tail_A := -N_A(tau(z)).  (3)

By Lemma 2.2 only `d | m'` contribute, and by Lemma 2.1 all their conditions
sit at negative exponents. Hence

**Proposition 2.** `V_inf = { m in L_0 : [z^k] tail_A = 0 for every k in K }`,
where

    K = union over d | m', d>1, of { k : e_d <= k <= -1, d not | k }.       (4)

In particular `dim V_inf >= s - |K|`, and `|K| <= |min_d e_d|`.

**Proposition 3 (generic tail: one condition).** Let `nu_1 := [t^(-1)] Qt(w(t))`
(the `t^(-1)` coefficient of the Laurent series `Qt(w)`). If `nu_1 != 0`,
then `e_d = -1` for every `d | m'`, `K = {-1}`, and

    V_inf = { Pol_(>=1)(A(w)) + c_0 : [t^(-1)] A(w(t)) = 0 }.

Proof. `[z^(-1)] R = -[t^(-1)] N_Q = -nu_1 != 0` because
`N(tau(z)) = n_0 + n_1 z^(-1) + O(z^(-2))` for `N = n_0 + n_1 t^(-1) + ...`.
Every `d>1` fails to divide `-1`, so `e_d = -1` for all `d | m'`. The single
condition in (4) is `[z^(-1)] tail_A = 0`, i.e. `[t^(-1)] A(w) = 0`. QED.

**Corollary 4 (reach of the separation route on the deepest level).**
The shears in `L_0` are `1, p, ..., p^floor((s-1)/r)`. Under `nu_1 != 0`,
`dim V_inf >= s-1`, so `V_inf` contains a non-shear level direction as soon as

    s - 2 - floor((s-1)/r) >= 1.                                            (5)

The finite local-algebra conditions cut at most `delta_bad := sum_(P bad) delta_P`
further dimensions (each `m in A_P` is `delta_P` conditions, `dim T_P/A_P = delta_P`).
Hence **if `nu_1 != 0` and**

    delta_bad < s - 2 - floor((s-1)/r),                                     (6)

**then `V` contains a direction not in `C[p]`**, and Astra's Theorem B (once
reviewed) gives `pi_1(A2 \ Gamma) = Z` and the source exclusion for that
deepest member. When `nu_1 = 0` the count (4) replaces the single condition;
`|K|` is then the number of non-multiples of the relevant `d` between
`e_d` and `-1`, and (6) becomes `delta_bad + |K| - 1 < s-2-floor((s-1)/r)`.

## 4. What this says about lanes 2 and 3

* The deepest level is NOT uniformly shear-only for the separation family.
  Small types are: for `(m',r,s)=(2,2,3)` the bound (5) is `0`, so every
  `(4,6)` deepest member (C/293's included) is shear-only, as computed.
* The residual deepest members for the separation route are those with
  `delta_bad >= s-2-floor((s-1)/r)` (heavy finite singularities relative to
  `s`), plus the `nu_1=0` stratum with too many tail conditions. This is the
  same "heavy" direction as the R1 rigidity residual of lane 1, and it is
  where the corridor/multi-core producers of lane 2 remain necessary.
* No member adapter is needed on this route: Astra's Theorem A/B works with
  the actual member through C/122 and C/290; the deepest normal form only
  enters through Proposition 1. This bypasses the member-transfer gap that
  C/286 recorded against torsion/42 section 6.
* Nothing here is a Keller-source exclusion by itself: the source suffix is
  Astra's Theorem B, author level.

## 5. Exact data (script `sage/deepest_separation_directions.py`)

Deepest members `q = Pol_(>=1)(Qt(w)) + c` built from `(p, r, Qt)`; bad
parameters are the common roots of `p', q'` (all unibranch in the cases below;
nodes impose no condition). Columns: `e_d` for `d|n`, `dim V_inf`, `dim V`,
number of shears in `L_0`, non-shear directions in `V`; `dim W` is the
C/298 literal protected space for comparison.

    case  (p, r, Qt)                      type      e_d (d|n)         delta_bad  dimV_inf dimV shears nonshear(V)  predicted  dimW
    C293  t^4+4t, 2, w^3+6w               (2,2,3)   e2=-1  e4=6        1 (A2)      2       2     2       0            0          2
    A     t^4+t,  2, w^3                  (2,2,3)   e2=-3  e4=6        0           2       2     2       0            0          2
    B     t^4+t,  2, w^5                  (2,2,5)   e2=-5  e4=10       0           3       3     3       0            nu_1=0     2
    F     t^4+t,  2, w^3+w                (2,2,3)   e2=-1  e4=6        0           2       2     2       0            0          2
    G     t^4+t,  2, w^7                  (2,2,7)   e2=-1  e4=14       0           6       6     4       2            2          2
    H     t^4+t,  2, w^9                  (2,2,9)   e2=-3  e4=18       0           7       7     5       2            nu_1=0     2
    I     t^6+t,  3, w^5                  (2,3,5)   e2=-5  e3=e6=10    0           3       3     2       1            nu_1=0     2
    J     t^6+t,  3, w^7                  (2,3,7)   e2=-1  e3=e6=14    0           6       6     3       3            3          2
    K     t^6+t^4, 2, w^3                 (3,2,3)   e3=-1  e2=e6=9     0           2       2     2       0            0          2
    L     t^6+t^2-3t, 3, w^4              (2,3,4)   e2=-1  e3=e6=8     0           3       3     2       1            1          2
    M     t^4+3t^2+t, 2, w^5              (2,2,5)   e2=-1  e4=10       0           4       4     3       1            1          2
    N     t^4+3t^2+t, 2, w^7              (2,2,7)   e2=-1  e4=14       0           6       6     4       2            2          2
    CODEX t^4+t, 2, w^7+(35/128)w         (2,2,7)   e2=-1  e4=14       3 (3 A2)    6       4     4       0            0 (=2-3<0) 2
    cusp matrix, p=t^4+4t, r=2 (cusps forced at roots of t+1 and/or t^2-t+1; all e2=-1):
    s=5, 1 cusp                                                      1           4       3     3       0            0
    s=5, 2 cusps                                                     2           4       3     3       0            0 (=1-2<0)
    s=7, 1 cusp                                                      1           6       5     4       1            1
    s=7, 2 cusps                                                     2           6       4     4       0            0
    s=7, 3 cusps                                                     3           6       4     4       0            0 (=2-3<0)
    s=9, 1 cusp                                                      1           8       7     5       2            2
    s=9, 2 cusps                                                     2           8       6     5       1            1
    s=9, 3 cusps                                                     3           8       5     5       0            0

"predicted" is `max(0, s-2-floor((s-1)/r)-delta_bad)` from Corollary 4 when
`nu_1 != 0`. In every `nu_1 != 0` case the computed value EQUALS the
prediction: the tail condition and the cusp conditions were independent of
each other and of the shears. When `nu_1 = 0` (B, H, I) the count (4) gives
only `dim V_inf >= s-|K|`; the computed dimensions show that the `|K|`
conditions can be dependent (I: `|K|=3`, rank 2). Every deepest member with
`dim V_inf > shears` and `delta_bad` below the bound therefore carries a
non-shear separation direction; e.g. G, J, L, M, N here, all without cusps,
and the one-cusp `s=7,9` members. The (4,14) member of Codex's
`deepest-rotational-multicore-20260921.md` is exactly a residual member:
its two non-shear level directions are killed by its three cusps.

Receipt: `sage/deepest_separation_directions.receipt.txt` (exact rationals,
Python 3.14, sympy only for polynomial gcd/factorisation); companion
`sage/cusp_matrix.py` constructs the forced-cusp members.

## 6. Non-claims

No review of Astra's Theorems A/B; no claim that (6) covers all deepest
members; no claim about `m'=1`; no multibranch bad points were tested; no
JC2 closure.
