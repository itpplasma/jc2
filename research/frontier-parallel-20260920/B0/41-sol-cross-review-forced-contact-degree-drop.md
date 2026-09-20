# Sol cross-model review: forced B0 contact degree drop

20 September 2026. **REPAIR.**

Sol checked B0/38 against the reviewed B0 contact packets.  The algebra after
the leading-coefficient relation is correct: normalization factorization
cancels the powers of the parameter leading coefficient, so a source-pinned
ratio

\[
\frac{B_\alpha^r}{A_\alpha^s}=\beta^r
\]

would force
\(\deg(q_\alpha^r-\beta^r p_\alpha^s)\le m'_\alpha rs-1\) on every
component.  The nonzero contact polynomial and recentering statements are
valid in the stated generic-centred frame.

## Load-bearing repair

The first unsupported step in B0/38 is the assertion that Chau's theorem
supplies the **same source-pinned leading coefficient ratio** for every
nonproper component.  The reviewed B0/33--36 packets record the degree pair
\((m'_\alpha r,m'_\alpha s)\), but degree data alone permit arbitrary
nonzero leading coefficients.  A generic source-coordinate change gives top
coefficients \(A=h^r\), \(B=\beta h^s\) for the transformed source forms,
but does not by itself transfer those coefficients to every component
parametrization.

To promote the componentwise drop, quote and verify the exact Chau clause
that each component has a parametrization with coefficients
\(A_\alpha,B_\alpha\) satisfying
\(B_\alpha^r/A_\alpha^s=B^r/A^s\), or the stronger common-\(A,B\) form, with
its parameter normalization and hypotheses.  Once supplied, the rest of
B0/38 passes as reviewed.

## Consequences and nonclaims

Conditionally, the weighted bound improves to
\[
D\le rs\sum_\alpha m_\alpha m'_\alpha-\sum_\alpha m_\alpha,
\]
but it remains compatible with \(D\ge\mu-1\).  The exact polynomial control
in B0/39 shows that target-side degree data and one-place geometry alone do
not force a larger deficit.  No B0 or JC2 closure follows.

Finite replay: extract the exact Chau coefficient-ratio statement; normalize
target coefficients and undo the scaling; test generic \(GL_2\) source changes;
and mutate leading coefficients to verify that degrees alone do not imply
the drop.
