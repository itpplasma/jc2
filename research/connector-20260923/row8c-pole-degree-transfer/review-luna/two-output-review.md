# Independent Luna review: two-output row-8c degree box

23 September 2026. **PASS WITH SCOPE** for the two-output exclusion and the
stated proportional subfamilies, conditional on the exact normalized
original-plane chart and twig identities stated in the extension and its
parent proof. First bad bridge: none within that contract.

## Frozen input

- Base commit: `84550a44c4b7052c750156719160d9b5553439f2`.
- Extension is uncommitted at this base. Git blob SHA-1:
  `a382775ed4df0c1e86c17098f8c14851c2ba2e05`.
- Extension SHA-256:
  `29b6fd356228e7d9494da600d41b46e8852556099f4866b8973d094ae5fbe0c7`.
- The review treats `proof.md` and the cited reviewed twig identities as
  explicit conditional inputs; it does not promote their applicability to
  every abstract row-8c source.

## H108 source check

I opened the primary arXiv PDF, version 1 of Guccione, Guccione, Horruitiner,
and Valqui, *Increasing the degree of a possible counterexample to the
Jacobian Conjecture from 100 to 108*:
[arXiv:2204.14178v1](https://arxiv.org/pdf/2204.14178v1). Theorem 2.1 on
printed page 2 says a counterexample has either maximum degree at least 125,
or degree pair `(72,108)` or `(108,72)`. Each alternative implies maximum
degree at least 108. Thus the extension imports a valid consequence for any
noninvertible complex plane Keller pair. The citation is correctly limited
to that lower bound; it does not rely on the finer exceptional-pair list.
This review checks the cited statement, not the entire proof or ancestry of
Theorem 2.1.

## Transfer, carrier, and arithmetic

For each output `S`, set `a` to its E1 pole and use the stated actual-source
identities

```text
deg_u S = a + m + z1,
pN      = 3a + 7m + 7z1 + 4z2 + z3.
```

Since the complete intersection counts `m,z1,z2,z3` are nonnegative,
`pN = 7 deg_u S - 4a + 4z2 + z3`, so
`deg_u S <= floor((pN+4a)/7)`. Combining with the parent transfer
`deg S <= a + 4 deg_u S` gives exactly
`D_a(pN) = a + 4 floor((pN+4a)/7)`.

The carrier is the same whole polynomial plane `C[f,u]` in the normalized
marked chart. The beta-dependent coordinate substitution is used to estimate
ordinary degree in those global polynomial coordinates; it is not treated as
a Laurent-chart automorphism or as a new Keller pair. The extension keeps
this source contract explicit and does not assert universal chart production.

The threshold arithmetic is correct:

- `D_2(180) = 2 + 4 floor(188/7) = 106`;
- `D_3(176) = 3 + 4 floor(188/7) = 107`.

Thus `pN<=180` and `qN<=176` force both ordinary output degrees to be at
most 107, contradicting H108 for a noninvertible pair. The equivalent
necessary condition `pN>=181 OR qN>=177` follows by integer negation and
monotonicity. These are simultaneous bounds, as stated.

For `(pN,qN)=(2h,3h)`, `h<=58` implies `pN<=116<=180` and
`qN<=174<=176`; hence the pair lies in the excluded box. At `h=58`, direct
values are `D_2(116)=70` and `D_3(174)=107`. At `h=59`, the values are
`D_2(118)=74` and `D_3(177)=111`, so H108 alone gives no exclusion there.
No claim for larger `h` follows. The h=19 instance has `(pN,qN)=(38,57)`;
its `(26,39)` estimates agree with the parent one-output result.

## Checker role and limits

`check_degree_transfer.py` directly expands source monomials under the
beta-dependent E1 substitution, constructs the linear constraints that
remove forbidden Laurent powers, and uses exact rational row reduction to
check whether forbidden total-degree coefficients vanish on the resulting
kernel for 40 selected parameter cases. This is a useful behavioral oracle
for those finite transfer instances because its input constraints come from
the substitution, rather than asserting the theorem's degree bound as the
oracle. It cannot prove the universal transfer lemma. Its threshold and
proportional-family assertions evaluate the same closed-form floor formula;
they are arithmetic sanity checks, not an independent proof of those
formulas. None is load-bearing in the extension, whose transfer, floors,
and H108 contradiction are algebraic. I do not claim a checker run as
independent evidence for the universal result.

The review supports only the displayed degree box and its stated
proportional subfamily under the exact original-plane chart/twig contract.
It does not close arbitrary row 8c, produce the chart universally, or prove
the unrestricted Jacobian Conjecture.
