# B16 exact source slice: only two fixed invariant fibres are load-bearing

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF, unreviewed.** This note
repairs the dependency target in `r7-b16-minimal-route-b-gpt-5-6-sol-20260915.md`.
The earlier `bc!=0` target is sufficient, but stronger than what an ACTUAL
B=16 chart supplies after the reviewed r-collapse/source normalization.

The load-bearing inputs are already on `main`:

- the audited B16 literal-chart coverage and uniform d=4 r-collapse in `PLAN.md`;
- the reviewed polynomial dictionary `h2ii-family-resj-astra-20260914.md`;
- its line stating that, with `delta=1`, the FULL source equations are

      mu2 = xi^2,
      mu1 = mu3*xi^2,
      mu0 = -xi^4,                                      (1)

  where `xi` is either nonzero leading root of `b_4(nu;xi)=0`;
- the corrected scalar identities

      mu3=m,  mu2=b=A'(0),
      mu1=-m*c/3,  mu0=b*c/3,                           (2)

  with `c=[y^2]A`, NOT the residual-miner variable `q(0)`.

No new chart applicability statement is made here. The theorem below is the
exact algebraic consequence of those reviewed inputs.

```text
TERMINAL PAPER CLAIM: B != 16.
OLD SUFFICIENT TARGET: exclude every corrected normalized solution with
  b*c != 0.
NEW EXACT TARGET: exclude only the two weighted-projective fibres
  psi=psi_(d,+), psi=psi_(d,-) defined below, for every d>=5.
FIRST GAP AFTER THIS NOTE: prove those two fibres empty.  No arbitrary
  source-open exclusion is required for B16.
FALSIFIER: an actual reviewed B16 source point whose invariant psi differs
  from the stated value, or a point on the stated fibre that cannot be
  normalized back to (1).
CHECK: check_r7_b16_exact_source_slice.py.
```

## 1. Source equations fix c=-3b

From (1)-(2), on an actual source point

    b=xi^2 != 0,
    c=-3*xi^2=-3b.                                      (3)

Indeed `bc/3=-xi^4` gives the second equality, and then
`-m c/3=m xi^2` reproduces the `mu1` source equation INCLUDING `m=0`.
Thus the full corrected source is consistent with all five corrected initial
conditions and loses no `m` stratum.

Let

    p=2d-1,
    wt(b)=p,        wt(c)=p-1=2d-2.                     (4)

The natural monic-preserving weighted action sends

    b -> t^p b,        c -> t^(p-1)c.                   (5)

On `D(bc)` its basic source ratio

    psi = c^p / b^(p-1)                                (6)

has weight zero. Equation (3) gives the two explicit values

    psi_(d,xi) = (-3)^p xi^2.                           (7)

Since `p` is odd this is `-3^p xi^2`, but the form (7) is less prone to
sign mistakes.

## 2. The fibre condition is also sufficient for the source normalization

**Theorem 1 (exact weighted-source slice).** Let a corrected normalized
GGV solution of degree `d>=3` satisfy `b*c!=0`, at one fixed leading root
`xi`. Its weighted orbit contains a point satisfying ALL three source
relations (1) if and only if

    psi = (-3)^p xi^2.                                  (8)

When (8) holds, the required scaling is unique:

    t = -c/(3b).                                        (9)

Proof. After (9),

    c_t = t^(p-1)c = -3 t^p b = -3 b_t.                (10)

Because `p` is odd,

    b_t=t^p b = - c^p/(3^p b^(p-1)) = -psi/3^p.        (11)

Hence (8) is equivalent to `b_t=xi^2`; (10) then gives
`c_t=-3xi^2`. The corrected residue identities (2) give

    mu0_t=b_t c_t/3=-xi^4,
    mu1_t=-m_t c_t/3=m_t xi^2,                          (12)

while `mu2_t=b_t=xi^2`. These are exactly (1). Conversely (1) implies
(3), hence (7). No root of `b` or `c` is chosen, and the `m=0` stratum is
retained. QED.

Thus fixing `delta=1` is not imposing an extra mysterious affine condition:
it simply chooses the unique representative of the weighted orbit on the
invariant fibre (8).

## 3. Exact B16 replacement theorem

Let `C_d=(B_d[b^-1])_0` be the finite one-variable quotient constructed in
`r7-b16-scaling-quotient-gpt-5-6-sol-20260915.md`. Recall

    chi=m^p/b^d,
    psi=c^p/b^(p-1),

and `C_d` is finite over `K_d[chi]`.

For each of the two reviewed leading roots `xi_(d,+),xi_(d,-)`, set

    psi_(d,+)=(-3)^p xi_(d,+)^2,
    psi_(d,-)=(-3)^p xi_(d,-)^2.                         (13)

**Corollary 2 (minimal B16 algebra).** Under the reviewed B16 coverage,
r-collapse and source dictionary, B=16 is impossible if, for every `d>=5`
and both leading roots,

    C_d / (psi-psi_(d,xi)) = 0.                          (14)

Equivalently, in the complete residual ring,

    1 in (I_d, c^p-psi_(d,xi)b^(p-1)) : b^infinity.     (15)

This is the exact paper obligation. It is STRICTLY weaker than each of

    b in radical(I_d),
    psi nilpotent in C_d,
    V(I_d) intersect D(bc)=empty.                        (16)

The first is `(C_d)/(Res_j)` rigidity; the second and third exclude every
nonzero source, whereas B16 consumes only the two fixed fibres (13).

Small degrees retain their existing exact/literature treatment. Nothing here
promotes a fixed-degree computation to an all-degree theorem.

## 4. Consequences for the current frontier strategy

This correction changes what should be attacked next.

1. **Do not prove arbitrary `bc!=0` emptiness merely for B16.** That target
   remains valuable for the stronger ODE/JC2 program but is not load-bearing.
2. On the `m=0` fibre (`chi=0`), only the single fixed value (13) is relevant
   for each leading root. The universal quadratic-cover reduction in
   `r7-b16-m0-half-descent-gpt-5-6-sol-20260915.md` may therefore use the
   fixed leading coefficient

       lc(H)^2 = 1/(4 psi_(d,xi)).                       (17)

   rather than an arbitrary nonzero source invariant.
3. In the `m!=0` sector, the previous one-variable quotient remains useful,
   but the task is intersection with the horizontal divisor
   `psi=psi_(d,xi)`, not proving `psi` nilpotent on the whole finite algebra.
4. Existing support-gcd, many-point, field-rigidity and rational-map results
   remain valid exclusions. They are consumers of (14), not replacements for
   its exact source value.

The fixed-source reformulation is also the natural place to combine Route A
and Route B: Route A supplies the nonhomogeneous source orbit, while Route B
supplies the corrected scalar equation. The earlier stronger target had
silently thrown away precisely this extra global information.

## 5. Verification and controls

`check_r7_b16_exact_source_slice.py` verifies, for integer degrees `2..99`,
all parity/weight formulas, (3), (7), the unique scaling (9)-(11), and exact
divisibility of the transformed `mu1,mu0` errors by the source-fibre equation.
The quantified proof above is symbolic; the finite loop is a regression guard.

Controls:

- `m=0` is retained.
- `c` always means `[y^2]A` here; the miner constant is `m=q(0)`.
- no implication `mu0!=0 => mu2=0` is used.
- both roots `xi` are retained separately.
- no arbitrary ODE solution is claimed to arise from B16; Theorem 1 says
  exactly which weighted orbits carry the reviewed nonhomogeneous source.
- the stronger `(Res_j)` theorem remains open and is not smuggled into (14).

## First gap

Prove (14) uniformly. Compared with the prior target, the source invariant is
now frozen to one explicit algebraic value at each leading root. Any next
result that treats `psi` as a free parameter is solving a stronger problem
than the B16 paper requires.
