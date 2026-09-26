# N=11 obstruction for the marked multiplicity-four germ

24 September 2026. **AUTHOR-PROOF; NARROWED; fresh independent review
pending.** Under the exact conditional complete-diagram entrance and local
data below, the marked finite germ with `N=11` is impossible for every one of
the seven permitted branch types. This closes the last local value left by the
reviewed `N=7` and `N=8,9,10` packets. It does not prove that the upstream
complete Borisov diagram is realized by a Keller map, nor does it prove JC2.

## Frozen hypotheses and scope

The source entrance is the screened complete Figure 30 `k=3` diagram with the
reviewed adjunction correction. Its result is
`../borisov-k3/result.md`, SHA-256
`11dcacabf50a6da372fb5afb4e272af30a3ad2a7deb24032579d4ec719f9ba81`; its
review is `../borisov-k3/review-luna-max/review.md`, SHA-256
`864a7172a0d2650107511b9dddc918607f1ad744b80d14cce8b80c8fd02dc3b5`, with
verdict INDEPENDENT-PASS-WITH-SCOPE. That entrance is conditional: Borisov
leaves actual framework/tubular-neighborhood realization open.

The exact local hypotheses are those pinned in the reviewed
`../n8-n10-supplement.md` (SHA-256
`a19b5ff33d87cc252eada9bd2a5a880a55fe167199b9ad5e78b2f1017cc4adb1`):

- scalar quotient `1/4(1,1)`, smooth cover action `(u,c) -> (epsilon*u,epsilon*c)`,
  and invariant finite germ `F=pi o rho`;
- Jacobian divisor `6D`, `D={u=0}`, and `F^*(beta)=7D+E`, with `E` reduced
  and unramified over the reduced branch `beta`;
- `D -> beta` has degree four, marked residue degree one, and `deg(F)=4N=44`;
- `beta` has multiplicity four and
  `mu_beta in {16,18,20,22,24,28,30}`, corresponding respectively to
  `(4,6,7),(4,6,9),(4,6,11),(4,6,13),(4,6,15),(4,10,11),(4,10,13)`;
- the cyclic-chart value is `mu(H)=53` at `N=11`.

Here `K_E=sum_j k_j` is the sum of normalization degrees of residual
components over `beta`. The divisor degree gives
`K_E=deg(F)-7*deg(D->beta)=44-28=16`. The local excess is
`Delta_loc=N-7=4`; it is one marked local summand, not the total global
Euler-defect budget `<=4`. The branch invariant `mu_beta` is not `mu(H)`.

## Exact order-divisibility lemma

Let `C` be an irreducible component of `E` tangent to `D`. On its
normalization choose a parameter `t` with

```text
ord_t(c)=m,   ord_t(u)=q>m.
```

The reviewed quartic-jet calculation gives, for a generic target linear form
`X`,

```text
X o F = u^3*(a*u+b*c) + terms of total degree at least 8,
```
with `b != 0`. Also `(X o F)|D` has order 16: the normalization parameter of
`beta` has order four on `D`, and a generic line has order four on `beta`.

If `q<3m`, the term `b*u^3*c` has order `3q+m`. This is strictly less than
all competing terms:

```text
4q > 3q+m,                 q+7m > 3q+m,                 16m > 3q+m.
```
The first inequality uses `q>m`; the second uses `q<3m`; and the third
follows already from `q<3m`. Every higher term involving `u` has order at
least `q+7m`, while the pure-`c` terms have order at least `16m`. Since the
leading coefficient of `u^3*c` is nonzero, no cancellation is possible.
Thus

```text
ord_t(X o F)=3q+m    whenever q<3m.
```
On the other hand, `C -> beta` induces a degree-`k_C` map of normalization
discs. A generic line has order `mult(beta)=4` on the target normalization,
so `ord_t(X o F)=4*k_C`. Therefore the following necessary condition is
exact:

```text
q<3m  =>  4 divides (3q+m).                         (1)
```
This condition is not a rounding convention: in the indicated range the
quartic term is the unique initial term, so an order not divisible by four
cannot be raised by later terms.

## Scalar-orbit restrictions and finite certificate

Because `E` is invariant under the scalar order-four action, its branches split
into orbits of size `s=1,2,4`. If one orbit has branch multiplicity `m` and
`D`-contact `q`, lifting the stabilizer to the normalization parameter gives

```text
s=1: m odd and q == m (mod 4);   s=2: m,q odd;   s=4: no extra congruence.
```
These same restrictions apply in the aligned case: they use only the scalar
action and the orders of `c,u`, not the presence of a second tangent direction.
For each orbit atom `(s,m,q)`, its total multiplicity and contact are `s*m`
and `s*q`. The reviewed quartic-jet bound gives its residual-degree cost at
least `s*c(m,q)`, where

```text
c(m,q)=ceil(min(3q+m, q+7m, 16m)/4).
```
For every atom with `q<3m`, additionally require (1).

The exact recurrence below enumerates every orbit pattern and every contact
allocation. For a fixed pattern `((s_i,m_i))`, start with `A_0(0)=0` and
`A_0(r)=infinity` for `r>0`, and update

```text
A_i(r) = min over q>m_i of
         { A_(i-1)(r-s_i*q) + s_i*c(m_i,q) },
```
retaining only `q` satisfying its scalar-orbit congruence and (1) when
`q<3m_i`. The queried contact totals are finite (`r<=117`), so this is an
exhaustive integer certificate. `contact-certificate.py` writes the full
pattern-by-pattern minima in `contact-table.txt`; the table lists all seven
allowed branch numbers and all orbit patterns in both tangent cases.

### Nonaligned tangent cone

When the quartic tangent direction is not `D`, the cone of `E` has a
`D`-tangent group of total multiplicity five and a distinct-direction group
of total multiplicity four. The seven complete `D`-tangent orbit patterns
have minimum costs, in the order listed in `contact-table.txt`,

```text
16, 16, 13, 16, 16, 14, 20
```
for each of the seven `mu_beta` values. Thus the `D`-tangent group costs at
least 13. The other group costs at least its multiplicity, four, by
`k_j>=m_j`. Hence `K_E>=17`, contradicting `K_E=16`.

The minimum 13 is attained in the finite allocation by pattern
`(1,1),(1,1),(1,3)` with contacts `(5, 4*mu_beta-19, 7)`. The three costs
are `3,4,6`; the congruences hold for every listed `mu_beta`, and the last
atom has `3*7+3=24` divisible by four. This witness verifies the table's
sharp minimum for the relaxed branch-cost problem; it is not a finite-germ
construction.

### Aligned tangent cone

When the quartic tangent direction is `D`, all of `E` is `D`-tangent, with
total multiplicity nine and contact `4*mu_beta-3`. Enumerating all 30 scalar
orbit patterns gives a minimum residual-degree cost of 17 for every one of
the seven branch numbers. Thus `K_E>=17`, again contradicting `K_E=16`.

The minimum 17 is attained in the finite allocation by pattern
`(1,1),(1,1),(1,7)` with contacts `(5, 4*mu_beta-19, 11)`. The costs are
`3,4,10`; the orbit congruences hold, and for the last atom
`q=11<21=3m` with `3q+m=40` divisible by four. As above, this is only a
witness for the exact lower-bound recurrence, not a map germ.

The two cases exhaust the quartic tangent-cone alternatives. Both contradict
the divisor-forced degree `K_E=16`. Therefore no N=11 local finite germ
satisfies the frozen hypotheses, for any of the seven permitted values of
`mu_beta`.

## Narrowing and nonclaims

Together with the separately reviewed N=7 cover-complement exclusion and the
reviewed N=8,9,10 residual-degree supplement, the conditional marked
multiplicity-four carrier has no possible `N` in `7,...,11`. Under the exact
complete-diagram entrance, that Figure 30 `k=3` carrier is therefore
impossible. This remains a local contradiction conditional on the screened
entrance. The paper's complete framework realization is still open; the
argument constructs no Keller map, excludes no other source class, and gives
no JC2 conclusion.

* `sharpness_before`: after the reviewed N=7 and N=8,9,10 results, only the
  seven N=11 `(branch type,N)` rows remained.
* `sharpness_after`: all seven N=11 marked local rows are excluded by the
  exact order-divisibility refinement and the orbit/contact certificate.
* `information_removed`: only this marked local N=11 row for each of the
  seven branch types; no other sheet, prime, or Euler summand is removed.
* `equivalence_wall`: no. Local exhaustion does not construct or exclude
  arbitrary Keller maps and does not establish the conditional source
  entrance independently of its complete-diagram premise.
* `first_gap`: none inside the stated conditional local sector; actual
  complete-diagram realization remains an upstream, separate question.
