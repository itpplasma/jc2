# Sign control does not yet consume the terminal degree

**Disposition: scoped formal counterprofile; source-level consumer remains open.**

## Smallest sign-compatible ledger

At the level of the reviewed G08 polar and source-degree identities, take
\(\mu=2\), one divisor \(E\in H_P\) with
\((q_E,d_P(E),m_E)=(2,1,2)\), and one divisor \(E'\in H_Q\) with
\((p_{E'},d_Q(E'),m_{E'})=(2,1,2)\). Then
\[
 u_E=m_E-q_E=0,\qquad u_{E'}=m_{E'}-p_{E'}=0,
\]
so both desired nonpositive gradient orders hold, while
\[
 \sum_{H_P}q_Cd_P(C)=\sum_{H_Q}p_Cd_Q(C)=2=\mu,
 \quad R_P^{\rm sgn}=R_Q^{\rm sgn}=2
 =\mu+\sum u_Cd(C).
\]
The sign inequalities therefore coexist algebraically with \(\mu>1\); they
do not themselves deliver the terminal lemma's hypothesis \(\mu=1\).

To include the displayed actual-prime Euler and source-coordinate degree
identities as formal data, add one missing prime with \(e_1=m_1=f_1=1\) and
\(n_P(D_1)=n_Q(D_1)=1\). Then (8) is sharp,
\(\mu=1+e_1=2\), and (7) is satisfied by
\(\deg_zP=\deg_zQ=3\). For a non-automorphism source, the Le–Weber
necessary profile can also be appended as a separate common strong divisor
\(D\) with \((d_P(D),d_Q(D))=(2,2)\); it does not enter either polar-degree
sum. This is the minimal sign/polar/Euler ledger, with the strong divisor
added only when testing that further necessary condition.

## What is formal and what is source-realizable

- **Actual-source theorems used as constraints:** on a polynomial Keller
  source, (4P)/(4Q), the complete polar-degree equations (5), the signed
  coordinate-degree equations (7), and the missing-prime Euler equation (8)
  hold with all their stated divisor meanings. A non-automorphism also has
  the separate Le–Weber strong common-dicritical necessary condition.
- **Formal assignments above:** the numbers satisfy those listed scalar
  equations and sign inequalities. The divisors, restrictions, and numbers
  have not been glued to one surface or one finite normalizer. The assignment
  is **not** an actual Keller source, and is not a counterexample to JC2.
- **Not supplied by this ledger:** relative-canonical/Picard identities for
  every generic-fibre component, all special-fibre incidences and vertical
  coefficients, or polynomial extension across the whole affine source.
  Those may impose further constraints; no contradiction from them is
  established here.

The inspected source-global controls do not supply the missing consumer.
G10b/G10d leave a necessary survivor profile rather than exclude it;
G10c's scalar tuple and the cross-component norm tuple are explicitly formal;
the reviewed finite-ramification and vertical-accounting identities retain
all terms but yield no source-uniform residual bound. The rational full-J
examples are not polynomial Keller sources. Thus these are evidence that the
currently displayed sign and scalar equations do not close the terminal step,
not evidence that an actual non-automorphism satisfies the sign condition.

## Exact missing theorem

For every actual polynomial Keller pair satisfying
\(v_E((P_x,P_y))\le0\) on all \(H_P\) and
\(v_E((Q_x,Q_y))\le0\) on all \(H_Q\), prove that \(\mu=1\) (hence
automorphy by the reviewed terminal lemma), or derive a contradiction for
\(\mu>1\). Such a theorem must use actual-source polynomial extension and
the complete same-source boundary, including actual missing primes, every
target-polar and finite-valued horizontal divisor, and every vertical
coefficient/fibre incidence. The present ledger does not prove that theorem
or provide a source-level consumer for the sign.

## Evidence and scope

Inspected G08's reviewed dictionary; G10b and its review; G10c-v3 and its
review; G10d and its review; the reviewed finite-ramification and vertical
specialization packets; and the reviewed cross-component gluing no-go. Their
scope limits above are preserved. `docs/repo-atlas.md` is absent in this
checkout. No shared state or proof status was changed.
