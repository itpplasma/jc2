# Luna Max review 174 — SC-3 omitted second-chart adapter

**Verdict: PASS WITH SCOPE.**

The replay returns `PASS_EXACT_SC3_SECOND_CHART_ADAPTER_WITH_SCOPE`. The
independent review verifies

- the homogenized slope equation
  \[
  \widehat C(z)=-Uz^3+3Uz^2-3Uz+4U-5Vz^3+6Vz^2-6Vz+2V+z^3-3z^2+3z-1,
  \]
  with \(\widehat C(0)=4U+2V-1\);
- on \(V=(1-4U)/2\), the factorization
  \[
  \widehat C(z)=\frac32z((6U-1)z^2-6Uz+6U);
  \]
- on \(a=0\), \(B=y-1\ne0\), the exact target parametrization
  \[
  U=-\frac1{3B},\qquad V=\frac{3B+4}{6B}=\frac12-2U;
  \]
- the section limits \(b_1\to0\), \(b_2\to0\),
  \(b_3\to9B^2=U^{-2}\);
- rejection of boundary-line and section-limit mutations; and
- the frozen field-trace packet-hash linkage.

The residual quadratic has special degree/collision strata (for example
\(U=1/6\) and \(U=0\)); no uniform classification of those strata is claimed.

Hashes:

```text
note:    d977f2bf1450b31126a956f67ff6a7aa23b177bf5f85051c603c4917cd182e35
checker: fd4a9b41907c9313ed3ceec1b69d19b603c2aa86abd7b3abc36c82a7e62e93a4
record:  fe6586b750322695a73c28453a7c3f86399cd3d9489506dcb7bac897a4e33378
receipt: e6cd97f7a077ba184a813b14fd7f5411ddde138f1a8164e1daa6a799931e9817
```

## First unsupported bridge

The instance second-chart adapter does not yield source-uniform
trace/cohomology transfer for an actual polynomial \(\mathbb A^2\) Keller
source. No source-\(\mathbb A^2\) realization, universal transfer theorem, or
JC2 conclusion follows.
