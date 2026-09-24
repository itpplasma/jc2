# Signed-ledger continuation of the relative ample test

**Scope:** the unchanged literal (m=9) Keller source and its complete
resolved finite normalizer over the actual Γ₃, with the reviewed
separation theorem for distinct actual missing primes. Consumer:
`NORMALIZER_DIVISOR_BRIDGE`. This continuation is pinned to base
`174a539913dec584bfda74d25249a4ac957855c8`; it supplements the already
committed `result.md` and does not replace it.

## Complete divisor and the ample pairing

Let \(\phi:S\to\mathbb P^2\) be the same resolved projective source map and
\(A=\phi^*[\ell]\), where \(\ell\) is a target line. Then \(A\) is nef
and big, \(A^2=\mu\), and \(\phi^*[\bar\Gamma_3]=3A\). Write the
complete pullback as

\[
 \phi^*\bar\Gamma_3=
 \sum_{B\in\mathcal H_3}\epsilon_B C_B+
 \sum_{V\in\mathcal V_3}m_VV.
\]

Here \(\mathcal H_3\) contains every horizontal actual prime over
\(\Gamma_3\), retained and missing, with its positive generic coefficient
\(\epsilon_B\) and residue degree \(\delta_B\);
\(\mathcal V_3\) contains every component contracted to a point of
\(\bar\Gamma_3\), including exceptional components, with its full
total-transform coefficient \(m_V\). Projection formula gives
\(A\cdot C_B=3\delta_B\) and \(A\cdot V=0\). Pairing the complete
divisor with \(A\) therefore gives

\[
 3\mu=A\cdot\phi^*\bar\Gamma_3
      =3\sum_{B\in\mathcal H_3}\epsilon_B\delta_B,
 \qquad \mu=\sum_{B\in\mathcal H_3}\epsilon_B\delta_B.
\]

This recovers the full DVR sum, with no prime discarded. Pairing instead with
any ample \(H\) gives

\[
 3(A\cdot H)=\sum_{B\in\mathcal H_3}\epsilon_B(H\cdot C_B)
                        +\sum_{V\in\mathcal V_3}m_V(H\cdot V).
\]

All displayed summands are retained and nonnegative. The identity contains
no independent upper bound: the horizontal sum includes retained and missing
primes, and the exceptional correction sum is unspecified. Missing-prime
separation removes only the specified affine crossings of *distinct actual
missing* primes. It gives no estimate for either sum and applies neither to
retained primes nor to exceptional components.

For a fixed ample \(H\), Hodge index yields
\[
 0<\mu=A^2\le (A\cdot H)^2/H^2.
\]
This is an upper estimate only after a source-valid upper bound for
\(A\cdot H\) is supplied. The pinned source equations provide none. Taking
\(H=A\) is unavailable in general because \(A\) can contract curves, and
would otherwise be tautological. Thus the first unsupported implication is
the proposed bound on \(A\cdot H\), not the projection formula or Hodge
index step.

## Root contacts and signed source coefficients

For each \(i\in\{0,1\}\), the complete affine-root divisor has degree four,
including the double root of \(\varphi_0\). For each horizontal \(B\), with
every point \(b\mapsto\alpha\) retained, the reviewed restriction formula is
\[
 \sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}=4\delta_B,
 \quad S_{i,B,b}=e_bm_i(\alpha)
 =\sum_{D\ni b}c_{i,D}I_b(C_B,D).
\]
The final sum keeps retained-source divisors, all missing divisors, and every
exceptional divisor with its actual coefficient and local intersection.
For a missing \(B\), separation makes its finite intersections with distinct
missing primes zero, hence in particular the \(M_i\) term is zero when \(M_i\)
is a distinct missing prime. The exact surviving identity is
\[
 4\delta_B=T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B},
\]
with every retained and exceptional correction present. For retained \(B\),
the \(M_i\) contact and all other missing terms remain in the full sum.
Neither identity bounds \(\delta_B\) or the weighted sum
\(\sum_B\epsilon_B\delta_B\).

Keep the signed source exponent \(s_B=\operatorname{ord}_B(xy)\) (the
source exponent denoted \(a_B\) in the m=7 budget) separate from
\(\epsilon_B\). For each actual \(B\), its sign may be positive, zero, or
negative; the complete signed ledger is not a positive effective divisor
pairing and cannot be inserted as a nonnegative weight in the ample
identities above. The reviewed (m=7) CAP inequality controls only its
positive-\(s_B\) sub-sum and has no upper bound for its capacity or for the
nonpositive terms. No (m=9) identity transfers that inequality to
\(\sum_B\epsilon_B\delta_B\). No signed term is set to zero or canceled
here.

## Result, first gap, and falsifier

**Result:** the complete ample pairing is the existing DVR equality; Hodge
index reduces a ceiling to an unproved bound for \(A\cdot H\). This is a
precise no-go for this ample-intersection route from the pinned data,
including no-crossing profiles. It is not an actual-source unbounded
family, does not infer existence from abstract profiles, and does not use
the conditional two-missing-prime cost μ≥24.

**First gap:** derive from the same polynomial source a uniform bound on
\(A\cdot H\) for a specified ample class, or a different inequality bounding
the complete weighted horizontal-plus-exceptional divisor while retaining
all \(\epsilon_B,\delta_B\), root multiplicities, and signed \(s_B\).

**Decisive falsifier:** a source-verified numerical inequality for the same
completion that bounds the complete \(A\cdot H\) or the displayed
horizontal-plus-exceptional sum strictly enough to imply \(\mu<24\) after the
missing-prime separation hypotheses are imposed. A curve-level profile or
an inequality that omits retained, exceptional, or nonpositive signed terms
does not falsify this no-go.

**Non-claims:** no μ ceiling, actual-source unbounded family, m=9
exclusion, or unrestricted JC2 conclusion. Parent graph, queue, and PLAN
remain untouched.
