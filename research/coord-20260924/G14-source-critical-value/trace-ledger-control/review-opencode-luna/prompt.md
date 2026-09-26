Independent mathematical proof audit. You receive no repository tools; the full candidate is below. Do not infer any preferred verdict. Audit only the exact finite identity-system claim in this candidate, not JC2 or existence of a Keller source.

Frozen metadata:
- base commit: 89ff1de7aa86db6d54fa4953728f41499f7f41cd
- candidate SHA256: 9fc29ae87d74647598997b2d2bb244fbe7409ee0e3f1cf8b3ca1883d06626649
- candidate patch SHA256: 5a55cae78e65741b84fb6bb7e1b545e8f3a1270e40338a2fda5b827791fddc84

Check in dependency order: quartic derivatives, critical values, and discriminant coefficients; freeness/rank of C[t] over C[P]; the distinction between trace rank 4 and mu=2; the weighted full-normalizer divisor identity; the formal missing-prime Euler row; every signed G08 polar term, including m=0; and whether the two controls really keep those displayed ledgers fixed while changing marked fold support. The core claim is deliberately only that the displayed finite identities do not force fold values to coincide. Do not silently strengthen it into a claim that either control is an actual plane component, common resolved model, polynomial mate, Keller source, or based action. Conversely, if some displayed scalar equation or stated conditional profile constraint is violated, identify the exact first failure.

Return a concise audit using:
VERDICT: PASS | REPAIR | FAIL WITH SCOPE | INVALID
REVIEWED SCOPE:
FIRST BAD BRIDGE: none | exact implication
EVIDENCE:
REPLACEMENT ARGUMENT:
CONDITIONAL SUFFIX THAT SURVIVES:
UNNECESSARY DEPENDENCIES:
NON-CLAIMS:
REOPENING CONDITION:

Be especially alert to whether the advertised identity-only non-entailment is logically established by two exact assignments, even though they are not realizations of one geometric source. Output no more than 200 lines.

FULL FROZEN CANDIDATE FOLLOWS.

# G14 trace/Jacobian bridge: finite ledger no-go

24 September 2026. **AUTHOR-PROOF / NARROWED.** The displayed slice,
full-normalizer trace-discriminant, and G08 signed-Jacobian identities do not
by themselves force the two marked smooth-fold values to coincide. The
remaining source claim is open.

## Exact claim and scope

Condition on the reviewed singleton carrier with normalization degree pair
`(4,5)` and, separately, on a profile with three simple roots of `p'`, one
marked `A4` point, and two marked smooth folds. This packet asks only whether
the frozen identities (whole-carrier slice length, full-normalizer identity
(3), and the complete G08 signed ledger) force the two fold units of `B_p` to
have common support.

They do not as a finite algebraic/valuation system. I give two exact trace
algebra controls with the same carrier rank, normalizer multiplicity data,
actual-prime Euler data, and signed target-polar ledger. One has equal marked
fold values and one has distinct marked fold values. The control does not
realize a plane curve in `(P,Q)`, a Keller source, or a based action. It
therefore retires only the proposed inference from those identities alone;
it is not a counterexample to a source-specific theorem.

## Two rank-four trace algebras

For a quartic polynomial `p(t)`, let `P` act on `C[t]` by multiplication by
`p(t)`. This is a free `C[P]`-module of rank four. Its trace discriminant is
the polynomial discriminant of `p(t)-P`, up to a nonzero scalar, and its
divisor is the finite branch divisor `B_p`.

The following two explicit quartics have three simple critical points. Their
fold marks are fixed by the displayed critical parameters, not inferred from
the degree:

| control | `p(t)` | marked critical parameters | `B_p` |
|---|---|---|---|
| equal-fold | `t^4 - 2t^2` | `c_A=0`, `c_F1=1`, `c_F2=-1` | `[0] + 2[-1]` |
| distinct-fold | `t^4 -(16/3)t^3 + 6t^2` | `c_A=0`, `c_F1=1`, `c_F2=3` | `[0] + [5/3] + [-9]` |

The `c_A,c_F1,c_F2` labels here tag ramification points only. This
one-variable control verifies branch support; it does not realize or certify
an `A4` point or smooth folds on a plane curve.

Indeed, the derivatives are respectively `4t(t-1)(t+1)` and
`4t(t-1)(t-3)`. The values at the marked parameters give the stated divisors,
so

```text
Disc_t(t^4 - 2t^2 - P)                  = c P(P+1)^2,
Disc_t(t^4 -(16/3)t^3 + 6t^2 - P)       = c' P(P-5/3)(P+9),
```

for nonzero constants `c,c'`. These are one-variable finite trace algebras;
no second coordinate or plane component is chosen.

In each control take two normalizer valuation rows `E_miss,E_ret` with
`(epsilon_E,f_E)=(1,1)`, `rho_E` of degree one, and `I_E=0`. Give each row
the same rank-four trace algebra above. Then `sum epsilon_E f_E=2=mu`,
`B_rho_E=0`, and the exact full-normalizer divisor identity reads

```text
sum_E epsilon_E div(Delta_E) = 2 B_p = mu B_p.
```

It holds in both controls. In particular, the identity admits both a
coefficient two at the common fold value and two separate fold support
points. No residue branch or order-index term was suppressed: both are
explicitly zero in these valuation rows.

## Fixed whole-carrier and G08 ledger

Use one actual missing-prime label `Z_1=E_miss`, with `e_1=f_1=m_1=1`,
normalization multiplier `n_1=1`, and one closed-point label of multiplicity
`d_r=1`. Thus every actual-prime term is retained and

```text
mu = 1 + e_1 + (d_r-e_1) = 2,
r = e_1 f_1 = 1,
A_src = m_1 f_1 n_1 = 1.
```

The carrier is `M=C[t]` over `C[P]`, of rank `4r=4`. For every `a`, including
each marked critical value,

```text
dim_C M/(P-a)M = length_C C[t]/(p(t)-a) = 4.
```

The two marked branch patterns differ only in how that length four is split
among points of the fiber. The formula records no point labels or value
incidence.

Here is a finite signed target-polar ledger, identical in both controls. On
`H_P` the two entries have `q_C=d_P(C)=1`; on `H_Q` they have
`p_C=d_Q(C)=1`. In all four rows `k_C=-2` and `u_C=k_C+m_C+1`:

| set | component | `m_C` | `k_C` | `u_C` | polar order | degree |
|---|---|---:|---:|---:|---:|---:|
| `H_P` | `C_P^+` | 2 | -2 | 1 | `q=1` | `d_P=1` |
| `H_P` | `C_P^0` | 0 | -2 | -1 | `q=1` | `d_P=1` |
| `H_Q` | `C_Q^+` | 2 | -2 | 1 | `p=1` | `d_Q=1` |
| `H_Q` | `C_Q^0` | 0 | -2 | -1 | `p=1` | `d_Q=1` |

Thus both complete target-fiber polar sums equal `mu=2`. The nonpositive-`m`
terms remain in the signed equations:

```text
mu + sum_(H_P,m>0) u_C d_P(C) - sum_(H_P,m<=0) q_C d_P(C) = 2+1-1 = 2,
mu + sum_(H_Q,m>0) u_C d_Q(C) - sum_(H_Q,m<=0) p_C d_Q(C) = 2+1-1 = 2.
```

Consequently the source-coordinate pole-degree entries are `a=4+2=6` and
`b=5+2=7` in both ledgers. The complete resolved-completion vector outside
these displayed polar rows, if present, is held fixed component by component
with its signed orders and blowup adjacency; no term is moved into an actual
prime or discarded. The formal control needs only the displayed G08 sums.
The `Q`-side entries are formal ledger values, not data from a newly chosen
polynomial mate.
The labels `Z_1`, `E_miss`, `E_ret`, `c_A`, `c_F1`, and `c_F2` are retained
between rows. No based meridians are identified or transported by this
calculation.

## Non-entailment and its boundary

The whole-carrier equation sees only `4r`. The G08 entries see the fixed
actual-prime, polar, and completion valuation ledger. In the normalizer
equation, the marked support enters through `B_p`, while the trace
discriminants change with it and satisfy the identity in either case. Hence
these equations have solutions with both incidence patterns, even while the
actual-prime labels, signed polar terms, and completion-order vector are held
fixed. This is the exact no-go for the proposed identity-only fold-value
consumer.

The frozen divided-difference factorization for `Disc_Y G` adds a contact
divisor from equal-`Q` values of distinct normalization points. None of the
slice, G08, or weighted normalizer equations fixes that contact divisor or
relates it to the marked fold labels. Treating it as an additional free
divisor variable does not add an equation on the fold support. This packet
does not choose a `Q` element to realize that variable; a source theorem
coupling it to the full Jacobian would be additional source data.

The missing source datum is a coefficientwise, mark-preserving comparison
from the original-plane full-Jacobian divisor on the complete common model
to the relative different of every `C[P]`-order `O_E` (equivalently, its
trace-discriminant divisor), with the source-certified residue-different and
order-index corrections `B_rho_E` and `I_E`. It must retain every actual
prime and closed-point excess, every signed `H_P,H_Q` contribution, every
completion order, and the same based labels. At minimum its pushforward to
the `P`-line must constrain the coefficients at `p(c_F1)` and `p(c_F2)` in a
way that rules out the distinct-support row. A degree, total-order, or
branch-blind fiber-length identity cannot supply that coefficientwise
constraint.

This is not an argument that the actual source admits either control. The
reviewed source-admission results still do not infer three simple critical
roots or an `A4`/fold profile from degree `(4,5)`. Nor does this packet use a
separately chosen mate, a plane component control, local finite jets, or a
based-meridian inference.

## Frontier record

```text
MODE / RESULT: FALSIFY / NARROWED
TERMINAL CLAIM: under the actual singleton Keller source, a source/Jacobian
  adapter forces the two marked smooth-fold units of B_p to share support.
ESTABLISHED: the slice and full-normalizer/G08 identities are valid at their
  reviewed scope; the equations admit both support patterns as finite
  trace/valuation data.
FIRST GAP: the actual source's coefficientwise comparison with the relative
  differents of all O_E, including residue branching and conductor indices.
FALSIFIER: a source-certified comparison that excludes the distinct-support
  assignment, or an actual source satisfying all hypotheses with distinct
  folds.
FORBIDDEN INFERENCES: degree (4,5) implies the profile; a divisor control is
  an actual Keller source; a permutation tree supplies based meridian
  relations.
CHECK: direct derivatives, critical values, trace discriminants, and the
  signed equations displayed above.
sharpness_before: L2; sharpness_after: L3.
information_removed: the existing slice/G08/full-normalizer identities alone
  cannot force equal fold values.
wall: proved for this identity-only route; unknown for the actual-source
  theorem.
next_test: derive the source-certified relative-different comparison with
  all marked values and boundary terms retained.
```

No authority file, queue, frozen candidate, source proof, or review was edited.
No external literature lookup was needed; the packet-local G14 directory has
no PDF dependency.
