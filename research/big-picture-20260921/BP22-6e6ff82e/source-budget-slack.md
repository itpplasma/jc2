# BP22: exact branch-budget slack and equality sector

21 September 2026. AUTHOR-PROOF; independent review pending. Unrestricted JC2 remains OPEN.

Use the original polynomial Keller map and the reviewed full-germ source identities

    mu-1 = sum_i(e_i+I_i J_i) - L_tot,
    mu = sum_i b_(y,i)e_i + n_y + Delta_y,

with L_tot>=0, e_i>0, 0<=J_i<=e_i-1, n_y>=0 and Delta_y>=0. Here b_(y,i) counts analytic branches and missing unramified cycles remain missing.

Choose nonnegative rational weights lambda_y and define

    Lambda = sum_y lambda_y,
    I = sum_i I_i,
    s_i = sum_y lambda_y b_(y,i) - (1+I_i),
    Q = sum_i I_i(e_i-1-J_i).

## Exact identity

Direct substitution gives

    (1-Lambda)mu + I + Q + L_tot + sum_i s_i e_i
      + sum_y lambda_y(n_y+Delta_y) = 1.             (S)

For the exclusion/equality interpretation assume Lambda<=1 and every s_i>=0. Then every summand in (S) is nonnegative.

## Equality sector

If I=1 and Lambda=1, all other nonnegative slacks vanish:

    Q=L_tot=0,
    s_i=0,
    n_y=Delta_y=0 for every positively weighted y,
    J_i=e_i-1 whenever I_i>0.

Exactly one component has I_i=1. For it,

    e_i-J_i = sum_(missing primes over C_i) f_j = 1.

Hence exactly one missing prime lies over that component and its residue degree is one. If the complete divisor is irreducible this is globally the unique missing prime. For reducible support it is only a componentwise conclusion.

## Conditional Route-A handoff

Reviewed C_20260921_CA_TWO_TRACE_ENDPOINT says that with globally one missing residue-one prime of normal index a, regularity of Tr(x^a) and Tr(y^a) forces finiteness, degree one and all four inverse identities. Thus the irreducible equality sector gives a conditional handoff with a=e.

The missing implication is A_20260921_SINGLE_MISSING_TRACE_REGULARITY: prove those traces regular from whole-plane polynomial Keller data. Reviewed separated trace saturation shows that the old finite multibranch all-k containments do not provide this implication.

## Boundary

This note is an exact equality classifier, not a source-realization theorem, trace-regularity proof, universal capacity certificate or JC2 exclusion. Fresh review must reconstruct the input identities, sign conventions, equality implications and the global-versus-componentwise one-prime distinction.
