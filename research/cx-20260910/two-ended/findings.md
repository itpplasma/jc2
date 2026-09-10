# Adversarial settlement of handle.md Section 5

10 September 2026. INDEPENDENT ADVERSARIAL CHECK of
`research/cx-20260910/two-ended/handle.md`, read together with
`research/scalar-tail-descent-20260910/theorems.md` Sections 1-4, 7 and
`research/signed-weight-resonance-20260910/README.md` Sections 1-3.
`handle.md` is not modified. No JC2 statement is proved or refuted here.

## Verdicts

| Check | Verdict |
|---|---|
| 0. Reading of `A_t`, `B_t` | `A_t = dA/dt`, `B_t = dB/dt`. Established from three independent places. |
| 1. Weighted-degree step | **REFUTED as written / PROVED after repair.** The weight is `(n-1)(m-1)`, not `n*m`. With that one substitution the whole step, including the subtle case, is proved (Props. 1-3). |
| 2. Size of the drop | **PROVED and SHARP.** Drop `>= deg gcd(A_*',B_*') = n-1` at each end; attained. Sharpened (TE): `n-1 <= N <= (n-1)(m-2)`. |
| 3. Arithmetic scan | **REFUTED as a producer.** 0 of 323718 admissible sectors excluded, in the literal, the weight-corrected, and the sharpened form. Proved in closed form, not only scanned. |
| 4. Dependence on the strip bound | Stated exactly in Section 4 below. Every arithmetic consequence is conditional on it; none of the algebra is. |
| Section 2 divisibility | **CONFIRMED**, with the degree bookkeeping, and with the extra step the argument actually needs (`deg gcd(A_*',B_*') = n-1`). |

Bottom line: the handle survives as a **correct but empty** necessary condition.
It constrains one integer `N` to a large interval and excludes no sector.

## 0. The reading that drives everything

`handle.md` Section 4 treats `Res_t(A_t,B_t)` as the resultant of `A` and `B`.
It is not. In `theorems.md` the subscript is a partial derivative:

* Section 2 derives `S_A A_t = B_t - sum_l l T_l t^(-l-1)` by differentiating
  `S = B + sum_l T_l t^(-l)` in `t`; so `A_t = dA/dt` and `B_t = dB/dt`.
* The same section computes `det L` by multiplication "modulo the monic
  polynomial `A_t/n`" and gets `Res(A_t,B_t)/n^(m-1)` for its determinant.
  `A_t/n` is monic of degree `n-1` exactly when `A_t = dA/dt`; and
  `Res(A_t,B_t) = lc(A_t)^(deg B_t) prod B_t(roots) = n^(m-1) prod B_t(roots)`
  forces `deg B_t = m-1`.
* Section 3.1's rescaling exponent `L*(n-1)*(m-1)` is the resultant scaling
  exponent for degrees `n-1, m-1`. For degrees `n, m` it would be `L*n*m`
  (group D of `check.py` verifies both).

Group H settles it experimentally on `theorems.md` 3.1's own control
`W = t^2 - v^-2`, `A = W^2+v t`, `B = W^3+(3/2)v t W+(3/8)v^2`:

    Res_t(dA/dt, dB/dt) = -1728 v^5      (the Laurent monomial quoted there)
    Res_t(A, B)         = -(3 v^8+256)/4096   (not a monomial at all)

So `theorems.md` is internally consistent and correct on this point; `handle.md`
Section 4 imported the wrong object's weight.

## 1. CHECK 1 (load-bearing)

### Proposition 1 (weight). REFUTES `handle.md` Section 4 as written.

Let `A = t^n + sum_{j>=2} u_j t^(n-j)`, `B = t^m + sum_{r>=1} v_r t^(m-r)` over
a `Q`-algebra. Then `R(u,v) = Res_t(dA/dt, dB/dt)` is isobaric of weight
`(n-1)*(m-1)` for `wt(u_j)=j`, `wt(v_r)=r` -- **not** `n*m`.

*Proof.* Let `sigma_lam` send `u_j -> lam^j u_j`, `v_r -> lam^r v_r`. Then
`sigma_lam(A)(t) = lam^n A(t/lam)` and `sigma_lam(B)(t) = lam^m B(t/lam)`, hence
`sigma_lam(A)'(t) = lam^(n-1) A'(t/lam)` and `sigma_lam(B)'(t) = lam^(m-1) B'(t/lam)`.
`A'` and `B'` have constant nonzero leading coefficients `n`, `m`, so their
degrees `n-1`, `m-1` are stable. With `Res(cf,dg)=c^(deg g) d^(deg f) Res(f,g)`
and `Res(f(t/lam),g(t/lam)) = lam^(-(deg f)(deg g)) Res(f,g)`,

    Res(sigma A', sigma B') = lam^((n-1)(m-1)) * lam^((m-1)(n-1)) * lam^(-(n-1)(m-1)) * Res(A',B')
                            = lam^((n-1)(m-1)) Res(A',B').   []

`n*m` is the weight of `Res_t(A,B)`, a different polynomial. Verified for
`(n,m) = (2,3), (3,4), (4,6), (3,5), (2,5)`: every monomial of
`Res_t(A_t,B_t)` has weight `(n-1)(m-1)` (2, 6, 15, 8, 4 respectively) and
none has weight `n*m` (6, 12, 24, 15, 10). See `A_weighted_homogeneity` in
`evidence.json`.

### Proposition 2 (symbol). The "subtle point" of CHECK 1 is a non-issue.

Fix `delta` in `(1/Q)Z`, and suppose `u_j, v_r` in `k[z^(1/Q), z^(-1/Q)]` with
`deg_z u_j <= delta*j` and `deg_z v_r <= delta*r`. Put `a_j = [z^(delta j)] u_j`
and `b_r = [z^(delta r)] v_r` (either may be `0`), and form
`A_* = t^n + sum a_j t^(n-j)`, `B_* = t^m + sum b_r t^(m-r)`. Then

    deg_z Res(A',B') <= delta*(n-1)*(m-1),
    [z^(delta (n-1)(m-1))] Res(A',B') = Res(A_*',B_*'),

so equality holds **iff** `Res(A_*',B_*') != 0`.

*Proof.* By Proposition 1, `R = sum_M c_M M` over monomials
`M = prod u_j^(e_j) prod v_r^(f_r)` with `sum j e_j + sum r f_r = (n-1)(m-1)`
*exactly*. Hence `deg_z M <= delta*(n-1)*(m-1)` and
`[z^(delta (n-1)(m-1))] M = prod a_j^(e_j) prod b_r^(f_r)`, term by term.
Summing gives both statements, and the last sum is `R(a,b) = Res(A_*',B_*')`. []

This is exactly the step `handle.md` Section 5.1 asks to be proved "including
when some `u_j` has strictly smaller degree than `delta*j`". No such case is
special: because `Res` is *isobaric*, not merely filtered, the top-weight part
is the entire polynomial, and specialisation to the symbol is monomialwise. A
vanishing `a_j` simply gives `A_*` a zero coefficient. The mirror statement at
`z=0` (`ord_z >= eps*(n-1)(m-1)`, equality iff `Res(A_0',B_0') != 0`) has the
same one-line proof. Both are verified numerically at integer and at rational
`delta` (`3/2, 5/2, 4/3`) and with deliberately vanishing symbol coefficients,
including `A_* = t^n` (group B).

### Proposition 3 (`B`'s coefficients really are bounded). NOT a break.

`B = S_+`, `S = sum_{i=0}^{m+n-2} nu_i A^((m-i)/n)`, `nu_0 = 1`, `nu_i` in `C`.
Then `[t^(m-r)] B = sum_i nu_i P_{r,i}(u)` with `P_{r,i}` isobaric of weight
`r-i` (and `0` for `i>r`).

*Proof.* `A = t^n (1+X)`, `X = sum_j u_j t^(-j)`; `A^((m-i)/n) = t^(m-i)(1+X)^e`,
`e=(m-i)/n`, and `[t^(m-r)]` of that is the coefficient of `t^(-(r-i))` in the
binomial series, a `Q`-combination of `prod u_j^(k_j)` with `sum j k_j = r-i`. []

Consequences, verified symbolically for `(n,m) = (2,3),(3,4),(3,5),(4,6)` with
all `nu_i` retained as free symbols:

* if `delta > 0` then `deg_z v_r <= delta*(r-i) <= delta*r`, and only `i=0`
  can attain `delta*r`; hence `B_* = (A_*^(m/n))_+`;
* if `eps < 0` then `ord_z v_r >= eps*(r-i) >= eps*r`, again with only `i=0`
  attaining; hence `B_0 = (A_0^(m/n))_+`.

So the hypothesis `deg_z v_r <= delta*r` that was flagged as possibly false
**does hold on a branch**, and the `nu_i` corrections are invisible at the
symbol -- but *only* because `delta > 0` and `eps < 0`. Those two sign facts are
supplied by `theorems.md` (11) and by the audit's `eps*M < 0 < L`; `handle.md`
Section 4 uses them silently and should cite them. This is the fourth text
repair the audit already recommended, and it is genuinely load-bearing here.

**CHECK 1 verdict: REFUTED as written (`n*m`), PROVED after replacing `n*m` by
`(n-1)*(m-1)` everywhere in Section 4 and adding the `delta>0`, `eps<0`
citations.** Every downstream inequality changes accordingly.

## 2. CHECK 2: how far the degree drops

### Proposition 4 (drop lemma). Sharp.

Let `O = C[[x]]`, `F, G` in `O[w]` with `deg_w F = n'`, `deg_w G = m'` and unit
leading coefficients, `f = F mod x`, `g = G mod x`, and `Res_w(F,G) != 0`. Then

    ord_x Res_w(F,G) >= deg gcd(f,g).

*Proof.* Over the Puiseux field the roots `alpha_1..alpha_n'` of `F` and
`beta_1..beta_m'` of `G` are integral over `O`, and
`ord Res = sum_{i,k} ord(alpha_i - beta_k)` (unit leading coefficients). Group
roots by their reduction mod `x`: `mu_c` roots of `F` and `nu_c` roots of `G`
reduce to `c`, where `mu_c`, `nu_c` are the multiplicities of `c` in `f`, `g`.
Pairs with different reductions contribute `0`. Within one class, write
`alpha_i = c + theta_i`, `beta_k = c + phi_k`; `theta_i` is a root of a monic
factor of degree `mu_c` over `O`, so its order is a positive rational with
denominator at most `mu_c`, i.e. `ord theta_i >= 1/mu_c`; likewise
`ord phi_k >= 1/nu_c`. Hence
`ord(alpha_i-beta_k) >= min(ord theta_i, ord phi_k) >= 1/max(mu_c,nu_c)`, and
summing over the `mu_c*nu_c` pairs gives at least
`mu_c*nu_c/max(mu_c,nu_c) = min(mu_c,nu_c)`. Summing over `c` gives
`sum_c min(mu_c,nu_c) = deg gcd(f,g)`. []

### Corollary 4a. `deg gcd(A_*',B_*') = n-1` -- full degree.

If `A_* = D^a`, `B_* = D^b` with `1 <= a <= b`, `deg D = g >= 1`, `n = a g`, in
characteristic zero, then `A_*' = a D^(a-1) D'`, `B_*' = b D^(b-1) D'` and

    gcd(A_*',B_*') = D^(a-1) D',   deg = g(a-1) + (g-1) = ag - 1 = n-1.

So `A_*'` divides `B_*'` and the gcd has full degree `n-1 = deg A_*'`; all
subresultants `sr_0,...,sr_(n-2)` of `(A_*',B_*')` vanish. **This, not
`A_* | B_*`, is what the argument needs**, since the resultant in play is the
resultant of the derivatives. `handle.md` Section 2 is correct but proves the
adjacent statement; Corollary 4a supplies the missing line.

Hence **drop `>= n-1` at each end**, and this is attained: for random one-
parameter deformations of `(D^a, D^b)` the observed order is exactly `n-1` in
`(g,a,b) = (2,2,3), (2,3,4), (3,2,3), (2,2,5), (3,2,4), (4,2,3)` (group E), and
40 random instances of the general lemma show no violation.

### Proposition 5 (sharpened (TE)).

In the strip chart `x = z^beta` write `Ahat, Bhat` in `C[x][w]`, monic of
`w`-degrees `n, m`, `uhat_j` in `C[x]` with `deg_x uhat_j <= j`, and
`Res_w(Ahat_w,Bhat_w) = gamma x^N`. Let `deltahat = max_j deg_x(uhat_j)/j` (zero
coefficients omitted), so `0 <= deltahat <= 1`, with denominator `Qhat`
dividing the maximising index, hence `Qhat <= n`. Then

    n-1 <= N <= (n-1)*(m-2).                                      (TE')

*Proof.* Lower: `Ahat(0,w) = D0^(p/d)`, `Bhat(0,w) = D0^(q/d)`
(`signed-weight` Section 4), so `deg gcd(Ahat_w(0,.),Bhat_w(0,.)) = n-1` by
Corollary 4a, and Proposition 4 gives `ord_x Res >= n-1`.
Upper: Proposition 2 in `x` gives `N <= deltahat*(n-1)*(m-1) - drop`, and after
the ramified cover `x = xi^Qhat` the drop is at least `(n-1)/Qhat`. If
`Qhat = 1` then `deltahat <= 1` and `N <= (n-1)(m-1) - (n-1) = (n-1)(m-2)`. If
`Qhat >= 2` then `deltahat <= 1 - 1/Qhat` and

    N <= (1-1/Qhat)(n-1)(m-1) - (n-1)/Qhat = (n-1)(m-1) - (n-1)m/Qhat
      <= (n-1)(m-1) - (n-1)m/n <= (n-1)(m-1) - (n-1).   []

Equivalently, in the `r`-form of `handle.md` (R):

    beta*(n-1) - L(n-1)(m-1) <= r <= beta*(n-1)(m-2) - L(n-1)(m-1).

(TE') is symmetric under `N -> (n-1)(m-1) - N`, i.e. under `x -> 1/x`, as it
must be.

**CHECK 2 verdict: PROVED. Drop `>= n-1` per end, sharp, giving (TE').** The
drop is *not* "much more than one" in any useful sense: it is `n-1` out of a
total weight `(n-1)(m-1)`, a fraction `1/(m-1)` of the available room.

## 3. CHECK 3: the arithmetic scan

Ranges scanned exhaustively (`check.py`, group G): `2 <= beta <= 40`;
`1 <= alpha < beta`, `gcd(alpha,beta)=1`; `1 <= p < q <= 40` with `p` not
dividing `q` and `q` not dividing `p`; all integers `N` in `[0,(n-1)(m-1)]`;
`n = beta p`, `m = beta q`, `L = beta - alpha`. Total **323718** sectors.
`N` is handled by closed-form interval arithmetic, not enumeration.

| Form of (TE) | Condition on `N` | Sectors with no admissible `N` |
|---|---|---|
| literal `handle.md` (weight `n*m`, closed with `eps >= -L`, `delta <= alpha`) | none: all of `0..(n-1)(m-1)` pass | **0 / 323718** |
| weight-corrected (`(n-1)(m-1)`) | `1 <= N <= (n-1)(m-1)-1` | **0 / 323718** |
| sharpened (TE') | `n-1 <= N <= (n-1)(m-2)` | **0 / 323718** |

Restricting to the published constraints -- maximum total degree
`(alpha+beta)*max(p,q) >= 108`, and `gcd` of total degrees
`(alpha+beta)*gcd(p,q) >= 16` and not twice a prime -- leaves **264781**
sectors, of which **0** are excluded by any of the three forms. Adding the
Moskowicz intake filter of `arithmetic-intake.md` (`gcd(p,q) >= 3`, `p,q` not in
`{1,4}` and not prime) leaves **50547** sectors, of which **0** are excluded.
The smallest admissible-`N` count anywhere in the scan is **10**, at
`(alpha,beta,p,q) = (1,2,2,3)` (`n=4, m=6`); typical counts are in the
thousands.

This is not a scan artefact; it is a theorem:

* Literal (TE): `-L*n*m < beta*N - L(n-1)(m-1) < alpha*n*m`. The right
  inequality is implied by `N <= (n-1)(m-1)` because
  `beta(n-1)(m-1) < alpha*n*m + L(n-1)(m-1)`; the left by `N >= 0` because
  `L(n-1)(m-1) - L*n*m < 0`. So (TE) as printed in `handle.md` is **vacuous**:
  every `N` in the stated range satisfies it.
* Weight-corrected: reduces to `0 < beta*N < beta*(n-1)(m-1)`, i.e. it removes
  exactly the two endpoints.
* Sharpened (TE'): `n-1 <= (n-1)(m-2)` iff `m >= 3`, and in the sector
  `m = beta q >= 2*3 = 6`. The count of admissible `N` is `(n-1)(m-3)+1 >= 1`
  always.

To empty the interval one would need `drop_0 + drop_inf > (n-1)(m-1)`, i.e. an
average drop above `(n-1)(m-1)/2`, whereas the symbol data supply exactly `n-1`
per end and that value is attained. The shortfall is a factor `(m-1)/2`.

**CHECK 3 verdict: REFUTED as a producer.** (TE), in its literal, corrected and
sharpened forms, excludes no admissible sector -- 0 of 323718, and 0 of the
264781 that survive the published degree constraints. The two ends do collide
through one integer, exactly as `handle.md` says, but the collision has
`Theta(n m)` room in it. The handle is a correct necessary condition with no
exclusionary content, and it cannot acquire any without a genuinely new input
that forces the two symbol degenerations to be far deeper than
`deg gcd = n-1`, or that pins `N` by some other means.

## 4. CHECK 4: dependence on the unreviewed strip bound

The strip bound is `signed-weight` (1)/(8): `deg_x uhat_j <= j`, equivalently
`-L*j <= ord_z u_j` and `deg_z u_j <= alpha*j`, equivalently `0 <= epshat` and
`deltahat <= 1`. It is an author proof with no independent review.

**Conditional on the strip (all of it):**

* `delta <= alpha` and `eps >= -L`; without both, (TE) has no two-sided bound
  at all and is not a finite condition.
* polynomiality of `Ahat, Bhat` in `x` -- this *is* the strip, since
  `Ahat = x^(Lp) P(x,(w-kappa)/x)` is a polynomial precisely when
  `j - i <= L p` on the support of `P`. Hence the existence of `N`, `N >= 0`,
  and the cap `N <= (n-1)(m-1)` of `theorems.md` 3.1.
* the upper half of (TE'), `N <= (n-1)(m-2)`, and the lower half `N >= n-1`
  (which needs `Res_w(Ahat_w,Bhat_w)` to be a polynomial in `x` at all).
* `theorems.md` (6b) (`E_mark = E`), as that packet already flags. (6a) does not.
* consequently **the entire arithmetic content of `handle.md` Sections 3-5**.

**Independent of the strip:**

* Proposition 1 (weight `(n-1)(m-1)`) and Proposition 2 (symbol/degree lemma) --
  pure isobaric algebra.
* Proposition 3 (`deg_z v_r <= delta*r`, `B_* = (A_*^(m/n))_+`), which needs
  only `delta > 0` resp. `eps < 0`.
* Proposition 4 (drop lemma) and Corollary 4a (`deg gcd(A_*',B_*') = n-1`).
* `handle.md` Section 2's divisibility `A_* | B_*` and its degree bookkeeping.
* `theorems.md` (11) `delta*M > L`, identity (12), the support rule, and (6a).
* `theorems.md` (5a): `Res_t(A_t,B_t)` is a Laurent monomial `gamma z^r`.
* The refutation in CHECK 3 itself: it says (TE) has admissible `N`, and that
  holds a fortiori without the strip, which only widens the interval.

## 5. Independent verification of `handle.md` Section 2

Claimed: `A_* = D_*^(n/g)`, `B_* = D_*^(m/g)`, `g = gcd(n,m)`, `gcd(n/g,m/g)=1`,
`n<m`, therefore `gcd(A_*,B_*) = D_*^(min(n/g,m/g)) = D_*^(n/g) = A_*`, of full
degree `n`.

Confirmed, with the bookkeeping (group F, `2<=beta<=12`, `1<=p<q<=11`):

* `deg D_* = g`, forced by `deg A_* = n = (n/g) deg D_*`; then
  `deg B_* = (m/g) g = m`, consistent with `B_*` monic of degree `m`;
* `g = gcd(n,m) = beta*gcd(p,q) >= beta >= 2`, so `g > 1` as claimed;
* `n < m` gives `n/g < m/g`, so the min is `n/g` and `A_* | B_*`;
* `A_*^(m/n) = D_*^(m/g)` is a polynomial, so `B_* = (A_*^(m/n))_+ = D_*^(m/g)`,
  which is how Section 7 produced `B_*` in the first place -- no circularity;
* `gcd(A_*,B_*) = A_*` has degree `n`, so `sr_0,...,sr_(n-1)` of `(A_*,B_*)` all
  vanish, exactly as claimed.

One correction of use, not of fact: the resultant in Section 4 is
`Res(A_*',B_*')`, so the relevant statement is Corollary 4a,
`gcd(A_*',B_*') = D_*^(n/g-1) D_*'` of degree `n-1`, hence
`sr_0,...,sr_(n-2)` of `(A_*',B_*')` vanish. Section 2's conclusion still
delivers what Section 4 needs, but through this extra line.

## 6. The handle, corrected

Sections 3-5 of `handle.md` should read, with all substitutions applied:

    Res_t(A_t,B_t) is isobaric of weight (n-1)(m-1) in wt(u_j)=j, wt(v_r)=r.
    Res_w(Ahat_w,Bhat_w) = z^(L(n-1)(m-1)) Res_t(A_t,B_t) = gamma x^N,
    r = beta*N - L*(n-1)*(m-1),
    n-1 <= N <= (n-1)*(m-2),                                      (TE')
    n = beta p, m = beta q, L = beta - alpha.

(TE') is correct, is strictly stronger than (TE), is conditional on the strip
bound, and excludes nothing.

## 7. Non-claims

* No sector of JC2 is excluded here, and none is shown to be non-excludable by
  other means. Only *this* inequality is shown to be empty.
* Nothing above validates or invalidates `theorems.md` Section 7's (11)/(12),
  the support rule, `signed-weight` Section 4's `Ahat_0 = D0^(p/d)`, or the
  strip bound itself. They are used as given.
* Proposition 4's sharpness is demonstrated for generic one-parameter
  deformations. An actual Keller branch also satisfies `signed-weight` (12),
  (13) and the Magnus compatibility; those could in principle force a deeper
  degeneration. Nothing here rules that out -- but nothing in `handle.md`
  supplies it either, and closing the gap needs a drop of order `n m / 2`, not
  of order `n`.
* No claim that `N` is otherwise unconstrained: only that the two-ended
  resultant inequality does not constrain it usefully.
* No independent review of this note; no Lean or other formalisation.

## 8. Evidence

`check.py` (SymPy, exact) -- **3134 assertions, 0 failures**, byte-identical
JSON in two fresh processes. Groups: A weight, B symbol lemma (integer and
rational `delta`, vanishing symbol coefficients, both ends), C the `S_+`
coefficient isobarity and the resulting degree/order bounds with all `nu_i`
retained, D the rescaling exponent (derivative and plain), E the drop lemma
(40 random general instances plus 6 actual configurations x 6 deformations),
F Section 2 bookkeeping, G the 323718-sector exhaustive scan, H the
`theorems.md` 3.1 control. Hashes, ranges and counts in `evidence.json`;
console logs in `logs/`.

## 9. Appendix: concurrent Section 6 of `handle.md` (added mid-run)

While this check was running, `handle.md` acquired a Section 6 ("REFUTED --
this handle is dead", merged at ea23315 / ed457c6). Sections 1-5, against which
every check above was performed, are unchanged; only the appended Section 6 is
new. This lane did not write to `handle.md`.

The two packets were produced independently and agree on both substantive
points:

* the object is `Res` of the **derivatives**, so the weight is `(n-1)(m-1)` and
  not `n*m` (Section 0 and Proposition 1 above);
* the squeeze can never produce a contradiction (Section 3 above).

They differ in strength, in this lane's favour, and the difference is worth
keeping:

* Section 6 states the corrected inequality with the ramification denominators
  left in, `eps*D + h/e_0 <= beta*N - L*D <= delta*D - h/e_inf` with
  `h = n-1`, `D = (n-1)(m-1)`, and then lower-bounds the interval **length** by
  `2(n-1)(m-2)/(beta*n) >= 3`, minimum attained at `(beta,p,q) = (2,2,3)`
  (independently reconfirmed here over `beta<60, p<40, q<60`: minimum exactly
  `3`, zero violations).
* Proposition 5 above eliminates `delta`, `eps`, `e_0` and `e_inf` altogether by
  working in the `x = z^beta` chart, where `0 <= epshat` and `deltahat <= 1`,
  and by splitting on the denominator `Qhat` of `deltahat`: `Qhat = 1` gives the
  bound directly, and `Qhat >= 2` forces `deltahat <= 1 - 1/Qhat`, which is
  worth more than the lost drop. The result is the clean integer statement
  `n-1 <= N <= (n-1)(m-2)`, needing no lower bound on `delta - eps` at all, and
  giving `(n-1)(m-3)+1` admissible values -- `10` rather than `3` at
  `(beta,p,q) = (2,2,3)`, and never fewer than Section 6's bound anywhere in the
  scanned range (checked: 0 sectors where Section 6's length bound exceeds this
  count).

So the refutation is confirmed by two independent routes, and (TE') is the
sharpest correct form of the inequality currently available. That it is the
sharpest makes the refutation stronger, not weaker: even the best version of
the handle leaves `Theta(n m)` admissible values of `N` in every sector.
