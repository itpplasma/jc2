# Independent review: multiple vertical fibres

**Disposition: PASS WITH SCOPE.** I found no invalid bridge in the stated
simultaneous divisibility, constant-row, Xi jet-congruence, or finite CRT
claims, under the frozen hypotheses and the cited vertical-content and
vertical Taylor results. The conclusion remains a precise block, not an
inconsistency theorem or a same-pair existence result.

## Independent reconstruction

At a root (u) of (F), the cited specialization gives (P(u,t)=0) and
(Q(u,t)=c_u t+e_u), with (c_u=Q_t(u,t)\ne0) and
(P_s(u,t)=\kappa/c_u). Consequently (P_j(u)=0) for every (j\ge0),
and (P_j'(u)=0) for (j\ge1): the latter follows by taking positive
(t)-coefficients in (P_s(u,t)), which is constant in (t). Thus
((s-u)^2\mid P_j) for (j\ge1). The symmetric specialization at a root
of (H) gives (Q_j(u)=Q_j'(u)=0) for (j\ge1), and (Q(u,t)=0).
Squarefreeness and coprimality of (F,H) then yield all four divisibilities
in (1). This treats the two output orientations with the correct Jacobian
sign.

For (J=P_sQ_t-P_tQ_s), its coefficient of (t^0) is
\(a'e-cb'\), so it equals \(\kappa\) as a polynomial identity in (s\).
Substituting (a=FA,b=HB,c=F^2C,e=H^2E) gives (3). In particular
\(H^2a' E-F^2b'C=\kappa\), hence
\(\gcd(H^2a',F^2b')=1\). Conversely, that gcd condition gives a Bezout
representation for the constant row with polynomial (C,E); it makes no
claim about the other (t)-rows or about a pair in the carrier.

For (j\ge2), the affine specialization at an (F)-root also gives
(F\mid Q_j), and the (H)-root specialization gives (H\mid P_j).
Together with the square divisibilities this gives exactly
\(F^2H\mid P_j\) and \(FH^2\mid Q_j\). Applying it to the leading rows
is compatible with \(\alpha\rho^h,\beta\rho^k\): every such root is a
root of \(\rho\), and the leading multiplicities are at least two because
\(h,k\ge2\). The factors in (F,H) remain simple as factors of their
squarefree products; this does not discard the root's multiplicity in
\(\rho\). The stated degree budgets use nonzero first rows at roots of the
opposite orientation, and the membership coefficient bounds at (j=1\).

For the Xi statement, each content root is simple in \(\chi\). The
specialized derivative law says \(\Xi_s(u,z)=h\kappa z^\epsilon\) at an
F-root and \(k\kappa z^\epsilon\) at an H-root, while every Xi coefficient
vanishes at (u). Hence for (j<\epsilon\), both value and derivative of
\(\xi_j\) vanish at every such root, giving \(\chi^2\mid\xi_j\). For
the top coefficient, writing \(\xi_\epsilon=\chi L+\chi^2T\) gives
\(\xi_\epsilon'(u)=\chi'(u)L(u)\). Interpolation therefore asks for
\(\chi'L\equiv R\pmod\chi\). Since \(\chi\) is squarefree,
\(\gcd(\chi,\chi')=1\), so multiplication by \(\chi'\) is invertible
in \(\mathbb C[s]/(\chi)\); the representative of degree less than
\(\deg\chi\) exists uniquely. This establishes only finite local jet
compatibility, with the separate \(\xi_0\) leading identity still imposed.
For \(\chi=1\), divisibility and congruence conditions are vacuous; the
degree-less-than-zero representative is the zero polynomial and no fibre
condition is inferred.

Finally, at finitely many distinct roots, formal solutions from the cited
recurrence can be truncated at order (M) and glued coefficientwise in
\(\mathbb C[t][s]\) by CRT modulo the pairwise coprime ideals
\((s-u)^{M+1}\). The glued outputs agree with the local solutions to that
order. An (s)-derivative loses at most one order while a (t)-derivative
does not, so the Jacobian discrepancy is divisible by
\(\prod_u(s-u)^M=\chi^M\). This does not force the discrepancy to vanish:
it gives no uniform degree control, leading profile, literal membership,
termination, or full set of source equations. The claimed no-go is therefore
limited to deductions from those finite local conditions alone.

## Scope retained

The input correctly leaves unresolved whether one bounded-degree pair can
satisfy the exact Jacobian, both output orientations, leading forms, strict
power cancellation, and every membership row simultaneously. It neither
excludes the \(\chi=1\) case nor identifies these roots with actual missing
primes. No chart admission, prime count, transfer, W16 exclusion, or JC2
consequence follows from this packet.
