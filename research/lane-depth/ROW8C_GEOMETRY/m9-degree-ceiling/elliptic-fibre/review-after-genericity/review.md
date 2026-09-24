# Independent review: elliptic-fibre ledger after genericity refinement

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** Equations (4)–(6), including the new generic-value exclusion of the finite codimension-two bad locus, give a correct complete ledger under the stated actual-source finite-normalizer and pencil hypotheses. The formulas count retained and missing horizontal primes and target infinity once. They do not produce a source-wide ceiling from the pinned data. No source-valid bound is ruled out in general.

## Generic slice and local counts

For each horizontal irreducible component (D_a), the nonconstant restriction of (H) to its normalization has finite generic fibers of cardinality (d_a). Excluding its critical values gives (d_a) distinct smooth transverse intersections with (E_c). Components on which (H) is constant are avoided by excluding their finitely many values. The finitely many branch values of the residue maps can also be excluded.

The additional exclusion of the (H)-images of the finite codimension-two bad locus is the needed safeguard at slice points: it avoids singular points of the normalizer and intersections of distinct primes over a (D_a). Thus at each of the (d_a) slice points, the primes over (D_a) contribute disjoint sets of (delta_w) points, with local transverse indices (epsilon_w). The degree formula gives
\[
\sum_w\epsilon_w\delta_w=\mu,
\]
so the slice has (n_p=\sum_w\delta_w) distinct source points and ramification
\[
R_p=\sum_w(\epsilon_w-1)\delta_w=\mu-n_p.
\]
This verifies (4), including unmarked, retained, and missing primes. A generic slice meets the degree-four Γ₃ restriction in four such points, giving exactly its stated (4\sum_w(\epsilon_w-1)\delta_w) contribution; no marked realization is inferred.

Summing these counts over the distinct slice points gives (5). The target has one point at infinity. Its full fiber has (n_\infty) distinct points and local-degree sum μ, so its ramification is μ-⁠n_\infty. The definition of (n_\infty) includes every branch of the projective source completion over target infinity, including exceptional branches. Fixed affine images of components contracted to points are avoided by generic (c). Hence (6) adds the infinity fiber once and only once.

## Riemann–Hurwitz and scope

The compactified connected components of the finite étale cover are finite covers of the smooth genus-one target. Their componentwise Riemann–Hurwitz equations have no interior ramification. Summing them over the punctures gives
\[
2G_c-2n_c=R_{\rm finite}+R_\infty
=\mu(1+s_c)-r_c,
\]
while (r_c=r_{\rm finite}+n_\infty). These are precisely the identities in (2) and (6); no component or puncture is omitted. All displayed lower bounds follow from nonnegative ramification summands.

The no-ceiling conclusion is correctly limited to these formulas and the pinned inputs. They specify no upper bound on the genus/end expression, the other (d_a), the complete weighted prime sums, or (n_\infty). The missing source-wide bound is therefore the first gap for obtaining a ceiling by this route. It is not a proof that a source-valid bound cannot exist by other means. The candidate likewise makes no source-realization, counterexample, or JC2 claim.

**First gap:** none in equations (4)–(6) under their stated hypotheses. For a ceiling, the stated first gap remains a source-wide upper bound on the complete genus/end expression (or an equivalent bound covering all horizontal components and target infinity).

**Scope:** generic smooth elliptic pencil fibers of the unchanged source; exact componentwise RH and complete horizontal/infinity accounting. No bound on μ, no prime realization, and no general impossibility of a source-valid bound are established.

## Frozen evidence

- Assigned base commit: `174a539913dec584bfda74d25249a4ac957855c8` (present in repository).
- Candidate SHA-256: `1bf50601927222ea5ce4e364bd52955243d9cab19be6ae39bd241f0a465fd358`.
- Candidate patch SHA-256 against the assigned base: `62f5e0d3a0d72aa2e77a779ee81d52eb9664f1230b38b00223207eb3f9d64d57` (matches freeze).
- Freeze manifest SHA-256: `805cd9ba9dd2819e0ce55f5ad9a8841ce8ce573935a43dfab977835ba0c0ebca`.
- All ten pinned input files match their recorded SHA-256 values.
