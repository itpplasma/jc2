Read base revision: 45f449f9d8132cbdf5debaeb76c99956172a2455.

VERIFIED verdict: NOT REPAIRABLE BY THESE TOOLS (first gap); author analysis, review needed.

VERIFIED: Heitmann Proposition 1.10 is quoted completely in result.md from
journal pp.42–43, including its |v(w)|=1 exceptional clause. That clause
retains the one-factor form; it does not repair Żołądek 5.5/5.11.
A rational exact-J=1 host realizes failure of the proposed strict power loss.
It has forbidden denominators and is not a polynomial Keller source.

VERIFIED: At the printed predecessor budgets, nonzero-limit one-pole rows
(h,s,kappa,mu_D,degree(c)) are (2,1,3,1,2), (2,2,2,2,1),
(3,1,4,1,3), (3,3,2,3,1). Added target denominator = 1 in each.
The zero-limit family has s>=1, g=gcd(s,h), added denominator s/g,
mu_D=g and degree(c-tilde)=h/g. These are local coefficient possibilities,
not admitted actual sources or an exhaustive global mu=5 classification.
The reviewed missing-prime/dicritical/fibre rows lack the required adapter.

VERIFIED BEFORE/AFTER: unchanged; the admitted bound remains mu>=5.
No mu>=6 literature exclusion entry is justified.

Files in research/experiments/source-first/zoladek-one-pole-repair-20261022/:

- result.md: mathematics, source quotation, restriction matrix and limits.
  SHA256 cdf7c5bcec80515b152e6eb844f2ec359f48b33f7f06b7a6480a5d8cb544154c
- check.py: exact controls and live/archive graph search receipt.
  SHA256 44009b7e5bf9c253bd37edde15efafe53608bd37d8a8e84eb986dfe4f6953473
- checks.json: 69 passing checks and graph hashes/matching node IDs.
  SHA256 7ac3df8efeff1b6ec872a97dbf9ba0269970257a7fa49e3640fe60befa8b1e7c
- freeze.py: reproducible manifest generator.
  SHA256 bb3059725f723396813996cf997840ef414f68689f089e3851ae341ba6ddf181
- freeze.json: full artifact/input hashes, including this handoff; no self-hash.

Re-run from /Users/ert/proj/jc2:

```sh
/Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/zoladek-one-pole-repair-20261022/check.py
/Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/zoladek-one-pole-repair-20261022/freeze.py
```

VERIFIED: Controls preserve u(u-2)/(u-1)^2 with kappa=3, reject a whole
polynomial degree-five non-Keller host and deliberate mutations, and treat
genuine arbitrary-degree shear automorphisms as vacuous (A=S, no missing E).

HYPOTHESIS first implication left: the SAME actual polynomial Keller source
must exclude one-pole charts or supply a comparison handling their zero limit
and integer kappa. The first unsupported step is 5.5, p.451, text 1919–1926;
even assuming its nonzero limit leaves the p.465 integer-kappa gap.

HYPOTHESIS next step: derive the polynomiality obstruction at the first
unremovable one-pole chart after a ramified prefix, with birational generators
and the actual fixed approximation constant. Do not extend the old recurrence
before supplying that producer. No shared files changed; no commits or delegation.
