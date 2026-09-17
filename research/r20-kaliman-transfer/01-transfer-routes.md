# The P-to-D transfer: a hostile control, then routes (a)/(b)/(c)

17 September 2026. Status: **REFUTED** for the unrestricted claim ("`P`
fibres irreducible" implies "`D=delta_r(P)` not composite" with no further
hypothesis) - an explicit Keller-pair counterexample is exhibited and
verified. **OPEN** for the RNS-restricted claim (`gcd(r,s)=1`, `r,s>1`,
ordinary mixed leading form `H=x^u y^v`, `u,v>0`, `u+v=g>=16`). First
unsupported step for the restricted claim: see section 4.

## 0. The hostile control (mid-task correction, now load-bearing)

    P = x + (y^2+y)^2,   Q = y.

`J(P,Q) = P_x Q_y - P_y Q_x = 1*1 - [2(y^2+y)(2y+1)]*0 = 1`: a genuine Keller
pair, and in fact an **actual polynomial automorphism** (inverse
`(X,Y) -> (X-(Y^2+Y)^2, Y)`), so nothing about it is pathological or
excluded by the Jacobian hypothesis.

- Every fibre `P-c = x + [(y^2+y)^2-c]` is **linear in `x` with unit
  coefficient**, hence irreducible in `C[x,y]` for every `c` - a structural
  fact (degree-1-in-one-variable-with-unit-leading-coefficient polynomials
  over a UFD are always irreducible), not a per-`c` computation, though
  `check_transfer.py` also spot-checks it over several sampled `c`.
- `delta_2(P) = y^2+y`: `P - (y^2+y)^2 = x`, of `y`-degree `0 < n - n/r = 2`,
  satisfying `AM73-APPROXROOT-DEF`'s defining inequality exactly (`n=4,
  r=2, v=2`).
- `y^2+y = (y+1/2)^2 - 1/4`, i.e. `D = phi(h)` with `phi(T)=T^2-1/4`
  (degree 2), `h = y+1/2` (degree `1 < 2 = deg D`). **`D` is composite.**

So the naive transfer, stated without any degree/leading-form hypothesis, is
**false**: irreducibility of every fibre of `P` does not constrain
compositeness of `delta_r(P)` at all, in general.

**Diagnosis.** `deg P = 4`, `deg Q = 1`, so `g := gcd(4,1) = 1` and
`s := deg Q / g = 1` - exactly the classically-degenerate, forbidden analogue
of `r=1` the mandatory control excludes. Equivalently: `P`'s total-degree
leading form is the pure monomial `y^4` (`u=0`), not a mixed corner
`x^u y^v` with `u,v>0`. The mechanism (make `P` linear in one variable to buy
irreducibility "for free", independent of whatever is hidden in the other
variable) **requires exactly this degeneracy** - a pure-power leading form,
`u=0` or `v=0`. Genuine RNS forbids it (`u,v>0`, ordinary corner). This does
**not** prove no coprime-`(r,s)`, `r,s>1` counterexample exists; it shows
this specific, simplest mechanism cannot be replayed unmodified. Left open in
section 4.

## 1. Route (a): Abhyankar-Moh Theorem 7.1 (`AM73-CHARPAIRS`)

**Claim tested:** does `K((x))`-irreducibility (AM's hypothesis) transfer to
affine `C[x,y]`-irreducibility, and does Kaliman's hypothesis supply AM's
hypothesis?

**Lemma (proved here, general commutative algebra, not a finite check).**
Let `R=C[x]` (a PID, hence integrally closed), `K=Frac(R)=C(x)`, `L supseteq
K` *any* field extension (`K((x))` in particular). If `f in R[y]` is monic in
`y` and irreducible in `L[y]`, then `f` is irreducible in `R[y] = C[x,y]`.
*Proof.* If `f=gh` in `K[y]` nontrivially, rescale `g,h` monic (possible
since `f` monic); each root of `g` is a root of the monic `f`, hence integral
over `R`, so `g,h`'s coefficients (symmetric functions of roots), already in
`K`, lie in `R` since `R` is integrally closed in `K`. The same factorization
`f=gh` then holds in `L[y] supseteq R[y]`, contradicting `L[y]`-irreducibility.
QED. **The monic hypothesis is essential**, not decorative: `x(xy+1) =
x^2y+x` is degree-1 (hence trivially irreducible) in `C(x)[y]`, but reducible
in `C[x,y]` - exactly Kaliman's own control, verified in the checker,
demonstrating what breaks without monic/primitivity.

Since `D-c` is monic in `y` (same leading coefficient as `D`, for every `c`),
the lemma gives: `D-c` irreducible over `K((x))` implies `D-c` irreducible
over `C[x,y]`. **So the implication direction route (a) needs is correct**
- the obstruction is elsewhere:

**Gap 1 (the hypothesis, not the conclusion).** AM73-CHARPAIRS requires `f`
(here, the polynomial whose approximate root is taken) to be **irreducible
over `K((x))`**, i.e. to have **one place at infinity**. This is *strictly
stronger* than "every affine fibre is irreducible" (Kaliman's WJC hypothesis):
extending scalars from `C(x)` to `K((x))` can only ever preserve or create
reducibility, never remove it, so global affine irreducibility for every `c`
does not imply `K((x))`-irreducibility for any particular `c`. Kaliman's
theorem supplies the weaker fact only. No statement in
`docs/literature-statements.yaml` bridges this.

**Gap 2 (even granting Gap 1).** AM73-CHARPAIRS's `d_r` are not an
arbitrary divisor of `deg f`: they are the **canonical GCD ladder**
`d_1=n > d_2=gcd(n,m_1) > ... > d_{h+1}=1` built from `f`'s *own*
characteristic exponents `m_1<...<m_h` at infinity. The theorem promises
irreducibility of `delta_{d_j}(f)` only for `r` **on this ladder**, not for
an arbitrary chosen `r` (such as the RNS ratio `deg P / gcd(deg P,deg Q)`).
The hostile control confirms Gap 2 is real, not a technicality: `P` there
literally is a coordinate (has one place at infinity trivially, `h=0`
characteristic pairs, ladder `{4,1}` only), and `r=2` is simply not a ladder
term - so `delta_2(P)` being reducible is *consistent* with, not a violation
of, AM73-CHARPAIRS.

**Route (a) verdict: blocked at two independent points** - WJC does not
supply one-place-at-infinity (Gap 1), and even one-place-at-infinity does not
make an arbitrary RNS `r` a ladder term (Gap 2).

## 2. Route (b): Moh 1975, the Power Condition (`MOH75-POWER`)

`docs/literature-statements.yaml` flags that Theorems I/II were not
transcribed. Read directly here, `literature/moh-1975-approximate-roots.pdf`
pp. 304-305:

> **Theorem 1.** *Let `f(x,y)` be a polynomial of degree `n` defining a curve
> passing through the infinite point on the `x`-axis. Then `f(x,y)` has only
> one place at infinity iff there is an ordered factorization `n =
> n_1...n_h` which satisfies the `h`-th power condition.*

The proof's "necessary" direction reconstructs the factorization from `f`'s
*actual* characteristic numbers `(-n,-m,m_2,...,m_h)` at infinity and shows
`d_{h+1} = gcd(n,m,m_2,...,m_h)`. **The admissible factorization is the
canonical ladder itself, up to relabeling - it is not free.** This transcribes
and confirms Gap 2 above from an independent source: Moh's own theorem is
exactly the fact that no factorization *other than* the intrinsic
characteristic ladder can certify one-place-at-infinity via the Power
Condition. It gives no new route around Gap 1 (WJC does not supply "one place
at infinity" to begin with) and confirms Gap 2 (the ladder is intrinsic, an
arbitrary `r` is not automatically on it).

**Route (b) verdict: confirms route (a)'s Gap 2; does not touch Gap 1.**
Nothing here needed Theorems I/II beyond Theorem 1; Theorem II is Moh's
sufficiency-side refinement and was not needed once Theorem 1 settled the
question asked.

## 3. Route (c): direct, `P = D^r + R`

If `D = phi(h)`, then for every `c`, `D-c = prod_i (h-a_i)` over the roots
`a_i` of `phi(T)-c`, and `P-c = D^r - c... ` no: `P - c = (D^r+R) - c`, which
is **not** generally expressible via `h` alone unless `R` cooperates. The
hostile control is exactly this route's direct refutation: `R = x` (deg_y 0,
well inside the `AM73-APPROXROOT-DEF` bound `v(r-1)=1`) makes `P` linear in
`x`, hence irreducible for *every* `c`, **regardless of `D`'s compositeness**.
Neither `KAL93-NOMULT` (P has no multiple fibre - not violated: `P`'s fibres
here are irreducible, hence certainly not multiple) nor the leading-form
structure `H^r` (also not violated: the control's degenerate `H=y`, `r=2`,
is a valid pure-power leading form) obstructs this escape in the
unconstrained setting.

**Route (c) verdict: REFUTED for the general/unconstrained claim** - the
hostile control is the counterexample. Whether an `R` compatible with
`u,v>0` can still manufacture the same escape is exactly section 4's open
question.

## 4. The open, RNS-restricted question

Under genuine RNS (`gcd(r,s)=1`, `r,s>1`, `H=x^u y^v` with `u,v>0`,
`u+v=g>=16`), `D`'s own leading form must itself be a monomial `x^{u'}y^{v'}`
with `(u',v')` proportional to `(u,v)` (since `D^r`'s leading form is `H^r`).
A composite `D=phi(h)` with this shape would need `h`'s leading behaviour
compatible with taking a `deg(phi)`-th power to land back on a pure monomial
- a real constraint the hostile control's `h=y+1/2` (rank-1, no `x`) evades
trivially only because `u=0` there. Whether this constraint can still be met
for some coprime `r,s>1` (producing a genuine RNS-shaped counterexample) or
provably cannot (closing the transfer) was **not resolved within this
packet's budget** and is recorded OPEN, not attempted further than the
diagnosis above.
