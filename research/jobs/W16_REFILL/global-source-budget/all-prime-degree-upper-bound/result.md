# All-prime degree upper bound: equivalence no-go, identity check, one r>0 inequality

26 September 2026. **AUTHOR-LEVEL; independent review required.**
Consumer: `W16_SCOPE_ASSEMBLY`. Mode: producer. Outcome: **precise no-go for the
candidate as a producer** (it is logically equivalent to the conclusion it is
meant to produce), an independent confirmation of the infinity identity, and
one new exact r>0-sensitive inequality. No proof of W16.

Notation as in `docs/agent/mathematical-contract.md`; affine missing primes
`M_i` over `Gamma_i` with normal ramification `a_i`, residue degree `f_i`,
`q_i=-v_(M_i)(x)`; target-infinity primes `W_j` with `E_j,F_j,m_j` as in
`../../boundary-prime-count/single-prime-norm-divisor/astra-xhigh-20260926T013522Z/result.md`.

## 1. The target bound is false for every Keller map of degree d>1

The identity (1) and `m_j>=E_j+1`, `sum_j E_jF_j=mu` never use `r>0`. They give,
for every Keller pair with `d>1` in the generic frame,

    d - sum_i q_i f_i deg(Gamma_i) = sum_j F_j m_j >= mu + sum_j F_j >= mu+1,

because the set of `W_j` is never empty (`sum E_jF_j=mu>=1`). So the target
`d <= mu + sum_i q_i f_i deg(Gamma_i)` fails for **every** Keller map with
`d>1`, whether `r=0` or `r>0`. It is not an "upper bound that automorphisms
happen to violate"; it is `sum_j F_j(m_j-E_j) <= 0` against termwise `>=1`.

Consequence (exact): given the reviewed step 2 (`r=0` => automorphism) and
the identity, the statement "for every Keller pair with r>0,
d <= mu + sum q_i f_i deg(Gamma_i)" is **equivalent** to "no Keller pair with
r>0 exists", i.e. to W16 itself. The candidate therefore adds no intermediate
content. Any derivation of it must derive a contradiction from `r>0`; every
estimate that is also valid on automorphisms (Bezout on fibres, generic-fibre
counts, Riemann-Hurwitz of the curve over a line, Newton polygon/Abhyankar pencil
estimates, Keller local order bounds) cannot yield it unless it consumes `r>0`
in a way that is already contradictory. Controls `(X,Y+X^n)` (d=n, mu=1, r=0,
sum F m = n) fail the bound for every `n>=2` (`control-output.txt`); they do
not test the r>0 hypothesis, they test nothing else.

A weakened shape `d <= C*mu + sum q f deg Gamma` is useless in both
directions. On automorphisms it needs `n<=C`, so it must again be an r>0-only
statement. And for `C>=2` it no longer contradicts the identity: it says
`sum F_j m_j <= C mu`, which is compatible with `m_j=E_j+1<=2E_j`. Only
`C=1` (up to `sum F_j - 1` slack) closes, and that is the equivalence above.

## 2. Independent check of the infinity identity

Geometric re-derivation (no norms). Take a generic target line `l`, its
source preimage `C_l={aP+bQ=c}` (smooth, and irreducible by Bertini for the
dominant map to P2), a degree-d plane curve. A generic linear `x` has total
pole order `d` over the places of `C_l` at source infinity (Bezout with the
line at infinity). These places map either to finite target points, which
are exactly the points over `l cap Gamma_i` on `M_i` (`f_i deg(Gamma_i)` places,
pole `q_i` each), or to `l cap Linf` (`F_j` places on `W_j`, pole `m_j`).
Hence `d = sum q_i f_i deg Gamma_i + sum F_j m_j`, the same identity. The
zero count `deg(Gamma_0)=d` uses `f_0=1`: `x=0` restricts to an immersion
`A1 -> Gamma_0` (Keller), and RH for `P1 -> P1` of degree k with ramification
only over one point gives `2k-2 <= k-1`, so k=1. The Keller-only part
`m_j>=E_j+1` was re-checked line by line (volume order `-2E_j-1`; center is a
closed point at source infinity since `d>1`; `v(dx^d(y-lambda x))>=-2m_j`).
I found no gap.

Exact controls (`controls.py`, lex Groebner over QQ, output in
`control-output.txt`): identity holds for `(X,Y+X^2)`, `(X,Y+X^3)`; for
`(X^2,Y^2)` the zero divisor is `2*[line]`, i.e. `f_0=2`, showing the
retained-line step is where J enters the zero count; the non-Keller
quasi-finite map `(X,XY^2+Y)` (`J=1+2XY`, missing prime over `p=0`) has
`d=3=1+2`, `mu=2`, `sum F m=2=mu`, so the target bound holds there: only the
Keller inequality `m_j>=E_j+1` separates it from a contradiction. This is
consistent with section 1 and shows the identity is not the weak link.

## 3. New exact r>0 inequality (author-level): Euler characteristic of C_l

With `l` generic, `D_l=pi^(-1)(l)` in the normal `Ybar` is a smooth projective
curve, finite of degree `mu` over `lbar=P1`. `C_l=D_l cap X` and `C_l -> l`
is etale (Keller). `D_l \ C_l` consists of `f_i deg(Gamma_i)` points on each
`M_i` (ramification `a_i`) and `F_j` points on each `W_j` (ramification
`E_j`); `l` avoids the finite set `Y\(X cup U M_i)` and the singular points.
Riemann-Hurwitz plus the puncture count gives the exact identity

    chi(C_l) = mu - sum_i a_i f_i deg(Gamma_i).                    (E)

`C_l` is connected and noncompact, so `chi<=1`, with equality iff
`C_l = A1`. If `C_l=A1` then by Abhyankar-Moh-Suzuki the generic fibre
`aP+bQ=c` is a coordinate line, so `g=aP+bQ` is a variable; composing with
an automorphism taking g to X gives a Keller pair `(X,Q')`, so
`Q'_Y=const` and the map is an automorphism, `r=0`. Hence

    r>0  =>  mu <= sum_i a_i f_i deg(Gamma_i).                        (U)

(U) is an upper bound on `mu` that genuinely consumes `r>0`: it is vacuous
at r=0 and fails there (mu=1 > 0 = empty sum). Controls: triangular maps give
`chi=1=mu`; the finite singleton normalization `pi_d(a,t)=(a,t^d+at)` has
branch curve `s^(d-1) ~ a^d`, `deg Gamma=d`, `a=2`, `f=1`, and directly
`C_l = (A1 minus a point) minus d points`, `chi=-d = d-2d`, matching (E).
That control is not a polynomial plane source, so it only checks (E), not
the AMS step. `(X^2,Y^2)` is not etale, so (E) is not claimed for it.

## 4. Sharpest combined statement and first precise obstruction

For a hypothetical Keller pair with `r>0`, in the generic frame:

    d = sum q_i f_i deg Gamma_i + sum F_j m_j,   m_j >= E_j+1,
    sum E_j F_j = mu <= sum a_i f_i deg Gamma_i.

The contradiction needs an inequality in the opposite direction linking
the source pole data `q_i, m_j` to the cover data `a_i, E_j`, e.g.
`sum_j F_j(m_j-E_j) <= 0` (impossible by design) or, more usefully, a
comparison `sum a_i f_i deg Gamma_i < mu` forced by some source-degree
argument, which would contradict (U) instead of the identity. **First
precise obstruction:** no known estimate bounds `a_i` (normal ramification
along a missing prime) above by source degree data in a way that is sharp
on the pi_d control (there `a=2` while `mu=d`, `deg Gamma=d`). The honest
reformulation of the producer is therefore not the degree upper bound but:
prove `sum_i a_i f_i deg(Gamma_i) < mu` or find the `q_i`/`a_i` relation
at a missing place of `C_l` (pole order `q_i` of x vs ramification `a_i`)
that, summed with the conductor/adjunction count
`ord_p(dx/g_y) = (d-3) m_p - c_p` over all places at source infinity, is
incompatible with `m_j>=E_j+1`. I did not obtain such a relation.

## Status

- Target theorem: **not proved; shown equivalent to W16** (no narrowing).
- Identity (1) and `m_j>=E_j+1`: independently re-derived, no gap found.
- New: (E) and (U), author-level, need fresh review (AMS step and the
  genericity of `l` relative to the finitely many bad points).
- Files: `controls.py`, `control-output.txt` (exact, sympy, QQ).
