# Same-prime m=9 contact table: forced entries and adapter gap

25 September 2026. **AUTHOR CONTINUATION; independent review required.** The
reviewed source identities force the complete *form* of each root-fiber
ledger and one actual ramification entry on each marked retained prime. They
do not determine either marked degree modulo three or the other entries.
There is, however, a source-valid restriction: every ramification point of a
retained prime lying over a point centered in the original plane is absent.
All finite ramification of a retained map is centered outside the open source.

## Frozen carrier and complete ledger

Keep the same hypothetical actual m=9 Keller source and unchanged finite
normalizer. For every actual prime (B\mid\Gamma_3), write
\[
 \epsilon_B=\operatorname{ord}_B(\pi^*f_3),\quad
 \delta_B=\deg(q_B),\quad s_B=\operatorname{ord}_B(xy)\in\mathbb Z.
\]
The sign of (s_B) is retained; no value or sign is inferred for an
uncomputed prime. The generic source ledger remains
\[
 \mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B,
 \qquad \epsilon_B=1\text{ for retained }B.
\]
Every missing prime remains a separate summand with its own
\((\epsilon_B,\delta_B,s_B)\). Exceptional divisors are not generic primes
in this sum. They remain in every local contact below.

Let (C_B) be the smooth projective normalization of (B), of genus (g_B),
and extend (q_B:C_B\to\mathbb P^1). For (i=0,1), every
\(\alpha\in Z_i\), and every (b\mapsto\alpha\), the complete-sheet
identity is
\[
 S_{i,B,b}:=\sum_{D\ni b}c_{i,D}I_b(C_B,D)
       =m_i(\alpha)e_b,\qquad
 \sum_{b\mapsto\alpha}e_b=\delta_B.                 \tag{1}
\]
The sum defining (S) includes every retained, missing, and exceptional
component (D) of the resolved zero divisor, with its full coefficient
\(c_{i,D}\). Thus summing (1) over a root gives the exact contact total
\[
 \sum_{b\mapsto\alpha}S_{i,B,b}=m_i(\alpha)\delta_B. \tag{2}
\]
The root multiplicity pattern is
\[
 Z_0:(2,1,1),\qquad Z_1:(1,1,1,1),\qquad
 \sum_{\alpha\in Z_i}m_i(\alpha)=4.
\]
Consequently, for each individual actual prime,
\[
 \sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}=4\delta_B.
                                                               \tag{3}
\]
No term in (1)–(3) is moved between primes or omitted because it is
exceptional.

## Exhaustive symbolic table over every root on a fixed prime

Name the marked simple roots \(\alpha_0\in Z_0\) and \(\alpha_1\in Z_1\).
For a fixed actual (B), each row below lists the entire fiber allocation:
the positive indices in that row sum to \(\delta_B\), and their contacts
are exactly \(m_i(\alpha)e\) by (1).

| Root on \(\Gamma_3\) | \(m_i(\alpha)\) | All indices over the root | Complete contacts over the root |
|---|---:|---|---|
| Double root in \(Z_0\) | 2 | \(e_{0,1},\ldots,e_{0,r_0}\ge1;\ \sum e=\delta_B\) | \(2e_{0,1},\ldots,2e_{0,r_0};\ \sum S=2\delta_B\) |
| Marked \(\alpha_0\in Z_0\) | 1 | If \(B=B_0\): one specified \(e=3\) plus residual indices summing \(\delta_B-3\); otherwise any positive partition of \(\delta_B\) | If \(B=B_0\): specified \(S=3\) plus residual contacts equal to those indices; otherwise contacts equal the full index list. Total \(\delta_B\) |
| Other simple root in \(Z_0\) | 1 | \(e_{0,1},\ldots,e_{0,r_0}\ge1;\ \sum e=\delta_B\) | \(S=e_{0,j};\) total \(\delta_B\) |
| Marked \(\alpha_1\in Z_1\) | 1 | If \(B=B_1\): one specified \(e=3\) plus residual indices summing \(\delta_B-3\); otherwise any positive partition of \(\delta_B\) | If \(B=B_1\): specified \(S=3\) plus residual contacts equal to those indices; otherwise contacts equal the full index list. Total \(\delta_B\) |
| Each of the other three simple roots in \(Z_1\) | 1 | \(e_{1,1},\ldots,e_{1,r_1}\ge1;\ \sum e=\delta_B\) | \(S=e_{1,j};\) total \(\delta_B\) |

The conditional rows are the only forced entries: if (B_0=B_1), the same
map has both specified index-three entries over the two distinct marked
roots; if (B_0\ne B_1), each of those maps has its one specified entry.
The adapter does not assert that (b_i) is the only point of (C_{B_i})
over \(\alpha_i\); any other points belong to the residual list in that row.
In either case \(\delta_{B_i}\ge3\).

At the specified point, the complete decomposition is stronger than just
the total (S=3):
\[
 S_{i,B_i,b_i}=3I_{b_i}(C_{B_i},M_i)+T_{i,B_i,b_i}
       =3\cdot1+0=3,
 \qquad (\epsilon_{B_i},e_{b_i},\rho,\beta,T)=(1,3,2,0,0).
                                                               \tag{4}
\]
Here (T) retains all other local divisor terms, including any exceptional
terms; the reviewed local unit proves their total is zero at this specified
point. Equation (4) is not available at any other entry of the table.

## What follows modulo three

For either marked prime, the index list over its marked root obeys
\[
 \delta_{B_i}=3+\sum_j e'_{i,j},\qquad
 \delta_{B_i}\equiv\sum_j e'_{i,j}\pmod3.             \tag{5}
\]
Thus the known index-three contact contributes zero modulo three and leaves
the degree residue entirely in the unspecified remainder. If
\(\delta_{B_i}\not\equiv0\pmod3\), at least one residual index is
nonzero modulo three; if \(\delta_{B_i}\equiv0\pmod3\), the residual
indices sum to zero modulo three, with no pointwise conclusion. For every
unmarked root, (1) only gives an arbitrary positive partition of
\(\delta_B\); its weighted contact total is (m_i(\alpha)\delta_B\).
These equations give neither a value of \(\delta_{B_i}\bmod3\) nor a
numerical full table.

## Additional actual-source restriction

The reviewed retained-branch support result applies to these actual retained
\(B_i\). At every normalization branch whose center lies in the original
plane (X), the residue map is unramified, so \(e_b=1\) and the complete
contact is \(S_{i,B,b}=m_i(\alpha)\). Therefore every finite-target
ramification point of a retained (q_B), including the forced (e=3) at
(b_i), lies over a branch centered in \(Y\setminus X\). This is a
genuine restriction from the same source.
It does not say which other points of a root fiber have center outside (X),
or what their indices and full retained/missing/exceptional contacts are.

For a missing (B\subset Y\setminus X), the reviewed source-boundary result
also gives its rational completion and
\[
 \sum_{b\in C_B}(e_b-1)=2\delta_B-2,
\]
including the point(s) over target infinity; a selected subset of finite
root points spends at most this amount. That theorem is boundary-scoped. It
cannot be applied to retained (B_i); their valid Riemann–Hurwitz identity
is instead
\[
 \sum_{b\in C_{B_i}}(e_b-1)=2g_{B_i}-2+2\delta_{B_i},
\]
with the genus and the remaining branch divisor unclassified. The two forced
index-three points, when (B_0=B_1), spend four units in this latter sum;
when distinct, each spends two on its own map. No finite-root estimate
determines either degree residue.

## First gap and handoff

**First adapter gap:** the local adapter proves (4) at one specified point
on each marked retained prime. It does not construct or classify the global
maps (q_{B_i}), identify (B_0=B_1), determine the points over any other
root or infinity, or assign the centers and complete divisor contacts at
those points. The branch-support theorem locates possible ramification
outside (X) but does not enumerate it. The source-boundary RH estimate
does not fill this gap because the marked primes are retained.

The required next theorem is source-specific: for each fixed retained
\(B_i\), classify all branches over the seven distinct roots of
\(Z_0\cup Z_1\) and infinity, with their centers in (Y\setminus X),
indices, and complete divisor terms in (1), while retaining each signed
\(s_B\), every \(\epsilon_B\delta_B\) in the generic DVR sum, and all
exceptional local terms. Until that adapter exists, the actual residue
degree modulo three and numerical complete table remain open.

**Non-claims.** No curve control is promoted to a Keller source; no actual
degree residue, global contact table, (m=9) exclusion, or JC2 conclusion
is claimed. The missing-prime marked-crossing no-go and its conditional
\(\mu\)-cost remain confined to their reviewed missing-prime hypotheses.
