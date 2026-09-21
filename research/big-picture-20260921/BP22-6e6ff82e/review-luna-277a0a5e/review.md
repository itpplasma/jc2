# Independent proof audit: BP22 exact branch-budget slack

Date: 21 September 2026. Reviewer: independent Luna proof audit.

## Frozen input and dependency scope

The audit is against `main@277a0a5e499a522afeb804b17b48ea17082a3ff9`.
The candidate and relevant frozen blobs have these SHA-256 digests:

| artifact | SHA-256 |
|---|---|
| `BP22-6e6ff82e/source-budget-slack.md` | `eb13f8775818b9f2963fb8220157b59d286bd4874ff393c0b01d73d0901fd3ba` |
| `BP22-6e6ff82e/check_slack.py` | `b3ab3f3fab6c65940989b44946f453ecb16088713aa5cbabdf603ada4000d34e` |
| `BP22-6e6ff82e/execution.json` | `3c9ab74710307ebf61e43f2fd08ce8edd8c86bceeb4e5fa3e4da94916dfc799b` |
| `C/31-local-retention-and-source-euler.md` | `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0` |
| `C/126-luna-review-t123-branch-separation.md` | `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065` |
| `C/287-intersecting-union-source-core-budget.md` | `ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f` |
| `C/288-luna-review-intersecting-union-source-core-budget.md` | `f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7` |
| `CA-663c97d4-astra/02-two-traces-and-pole-order.md` | `63f1ce95ac5dd8d88628f379b50a23cc56ad0efdbac5f68eb70222d5cbbb7629` |
| `review-CA-c4eafdcd/review.md` | `6eead85db6b3f10524712aebc6bf0cc804e4a43290d56459b506dc0a10da6c00` |
| `R1-TUBE/source-equality-04b870fa-astra/proof.md` | `14e7c4bd0d3a7f244e71eb03786586ff81fe31119c5c58e9ad540e8ca67eaa52` |
| `R1-TUBE/review-source-index-663c97d4/review.md` | `0418272bd6c603598b177519b265059812ad60e49dba023f7a03cd5d669216a1` |

I used the reviewed meanings from the dependencies: `I_i` is the sum of
`m_beta - 1` over finite analytic branches of `C_i`, `I = sum_i I_i`,
`e_i > 0` is the total missing sheet degree over `C_i`, and `J_i` is the
generic positive-meridian index. The finite sum over `y` is understood to
range over a finite set of actual finite points for which the C31/C287 local
identity is available (in particular, a finite singular set, with selected
smooth points allowed as in C287).

## VERDICT

**PASS-WITH-SCOPE.** The displayed slack identity and its equality deductions
are correct under the actual-source hypotheses inherited from C31, C126,
C201--202 and C287--288, with the finite-point/weight convention stated
above. The equality handoff to Route A is correct only in the irreducible
case and remains conditional on the two trace regularity statements.

No independent review of the actual-source interfaces is claimed here; their
reviewed scopes are used exactly as recorded. The result is not a universal
capacity certificate, a source-realization theorem, a trace-regularity proof,
or a JC2 conclusion.

## 1. Reconstruction of the identity

Write the reviewed full-germ source identity as

    mu - 1 = sum_i (e_i + I_i J_i) - L_tot,    L_tot >= 0.       (A)

For each weighted finite point y, C287's definition gives

    mu = sum_i b_(y,i) e_i + n_y + Delta_y,
    n_y >= 0,    Delta_y >= 0.                                  (B)

Let

    Lambda = sum_y lambda_y,
    s_i = sum_y lambda_y b_(y,i) - (1 + I_i),
    Q = sum_i I_i (e_i - 1 - J_i),
    I = sum_i I_i.

Multiplying (B) by lambda_y and summing gives

    Lambda mu = sum_i (1 + I_i + s_i) e_i
                + sum_y lambda_y (n_y + Delta_y).                (C)

On the other hand, (A) gives

    mu = 1 + sum_i e_i + sum_i I_i J_i - L_tot.

Subtracting (C) from this equation and adding
`I + Q + L_tot + sum_i s_i e_i + sum_y lambda_y(n_y + Delta_y)`
leaves

    (1 - Lambda) mu + I + Q + L_tot
      + sum_i s_i e_i + sum_y lambda_y(n_y + Delta_y) = 1.       (S)

The signs used here are all available at the stated source scope:

- `lambda_y >= 0`, `Lambda <= 1`, and `s_i >= 0` are certificate hypotheses;
- `e_i > 0` follows from completeness of the nonproper divisor;
- `I_i >= 0`, `0 <= J_i <= e_i - 1`, so `Q >= 0`;
- `L_tot`, `n_y`, and `Delta_y` are supplied by the reviewed source-index
  and C31/C287 interfaces.

Thus every term in (S) is nonnegative under the certificate hypotheses. The
sign of Q, the `+I` term, and the `-(1 + I_i)` in `s_i` are all necessary;
changing any of these signs breaks the identity.

## 2. Equality sector

Assume `I = 1` and `Lambda = 1`. The I-term in (S) already equals the
right-hand side 1, so every other nonnegative term vanishes:

    Q = L_tot = 0,
    s_i e_i = 0,
    lambda_y (n_y + Delta_y) = 0.                              (E)

Since every `e_i > 0`, `s_i = 0` for every component. Since the `I_i` are
nonnegative integers with sum 1, exactly one component `i0` has `I_i0 = 1`;
all other `I_i` vanish. Each summand of Q is nonnegative, so the `i0`
summand gives

    J_i0 = e_i0 - 1.                                            (F)

The reviewed source-index packet proves at generic points of every component

    e_i = sum_(j over C_i) a_j f_j,
    J_i = sum_(j over C_i) (a_j - 1) f_j,
    e_i - J_i = sum_(j over C_i) f_j.                           (G)

The sum includes every missing prime, including residue-degree `f_j > 1`
primes and missing unramified cycles (`a_j = 1`). Applying (G) to (F) gives

    sum_(j over C_i0) f_j = e_i0 - J_i0 = 1.

Completeness supplies at least one missing prime over `C_i0`, and every
`f_j >= 1`. Therefore there is exactly one missing prime over that component
and its residue degree is one. This is a componentwise conclusion. For
reducible support, other components can carry additional missing primes; the
equality `I = 1` does not remove them. If the complete divisor is irreducible,
`i0` is the only component, so the conclusion is globally one missing
residue-one prime.

For any y with `lambda_y > 0`, (E) and nonnegativity separately give

    n_y = 0,    Delta_y = 0.

No such conclusion is available at a zero-weight point. This is the only
valid equality inference from the weighted local terms; in particular, it
does not say that all finite source fibres vanish.

## 3. Route-A handoff

In the irreducible equality sector, write `a = e_i0`. The preceding argument
gives one missing prime, residue degree one, and normal index `a`, exactly the
input of the reviewed `CA_TWO_TRACE_ENDPOINT`. That endpoint says,
conditionally, that regularity at the generic nonproper curve of

    Tr(x^a),    Tr(y^a)

forces `S = C[x,y]`, degree one, and all four inverse identities. The BP22
note therefore supplies a correct equality-sector adapter to Route A. It does
not supply the missing regularity. The reviewed separated all-k saturation
result explicitly does not imply that regularity, and it does not cover
reducible or multiple-missing-prime sectors.

## 4. Checker and independent oracle

The supplied replay was run as:

    python3 research/big-picture-20260921/BP22-6e6ff82e/check_slack.py

and returned:

    PASS_EXACT_SCALAR_REGRESSION total=10106 scope=algebra_only

I also wrote and ran the independent finite oracle
`review-luna-277a0a5e/independent_oracle.py`, which reconstructs `n_y` from
the pointwise identity rather than copying the candidate's implementation.
It returned:

    PASS_INDEPENDENT_BP22_ORACLE cases=12312 mutation=detected

The oracle also detects a deliberate sign mutation in Q. Both executions are
algebraic regressions only: they do not verify C31/C126 applicability, source
geometry, universal existence of weights, or trace regularity.

## FIRST BAD BRIDGE

None in the displayed scalar derivation or equality classifier, under the
reviewed actual-source hypotheses and the finite-point convention above.

The candidate should define `I_i` and the finite index set for y in the main
note before promotion; this is an exposition/scope requirement, not a
mathematical repair. In particular, an unrestricted sum over all target
points would be meaningless and is not reviewed.

## CONDITIONAL SUFFIX THAT SURVIVES

The exact identity (S), its nonnegative-slack interpretation, and the
componentwise residue-one conclusion survive. The irreducible equality sector
feeds the reviewed two-trace endpoint with `a = e`, conditional on generic
regularity of both coordinate-power traces.

## NON-CLAIMS

This review does not promote a universal weight/capacity certificate or prove
that any weights exist for an arbitrary divisor. It does not turn equality
into a contradiction, prove trace regularity, eliminate reducible support,
construct a based local core, or prove unrestricted JC2. A zero-weight point
is unconstrained, and componentwise one-prime does not become global
one-prime on reducible support.

## REOPENING CONDITION

Reopen if a consumer omits completeness/e_i > 0, uses a source index without
the reviewed full-germ and missing-unramified-cycle hypotheses, treats `I_i`
as a branch count rather than the multiplicity-defect sum, assigns
`n_y = Delta_y = 0` at zero-weight points, or applies the Route-A endpoint to
reducible/multiple-missing-prime support or without the two trace-regularity
hypotheses.
