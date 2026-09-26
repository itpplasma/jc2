# m=9 branchwise Jacobian–RH coupling: a surviving degree-two profile

24 September 2026. **NARROWED; curve-level falsifier only.** I coupled the
reviewed pointwise full-J identity and complete divisor contacts to
Riemann–Hurwitz on one rational boundary-prime normalization. The equations
give genuine rootwise restrictions, but this different profile satisfies
them while avoiding the marked (M_0,M_1) incidences excluded by the newer
local-rings result. It is not an actual-source realization.

## Frozen scope and identities

Inputs and SHA-256 digests are recorded in `freeze.json`. The local-rings
result/review are treated as a completed, scope-limited exclusion: a simple
root with an actual (M_i)-crossing on (B) and (e_b=3) is impossible.
That result does not exclude (m=9) profiles with no such marked crossing.

For an actual prime (B\to\Gamma_3), write
\(\delta_B=\deg\bar q_B\), \(e_b=e_b(\bar q_B)\), and retain
\(Z_i=\{\alpha:\varphi_i(\alpha)=0\}\),
\(m_i(\alpha)=\operatorname{ord}_\alpha\varphi_i\), and the full local
terms \(\rho_b,\beta_b,k_i(\alpha)\) from the reviewed all-root ledger.
At every selected branch the full-J identity and divisor restriction are
\[
 e_b(m_i(\alpha)-k_i(\alpha))=\rho_b+1-\beta_b,\qquad
 S_{i,B,b}=e_bm_i(\alpha)
   =\sum_{D\ni b}c_{i,D}I_b(C_B,D).
\]
The latter sum includes every retained-source, missing, and exceptional
component with its full multiplicity. For smooth selected branches,
\(k_i=m_i-1\), so the first identity becomes
\(e_b=\rho_b+1-\beta_b\). RH is imposed on the same map and all its points,
including values outside \(Z_0\sqcup Z_1\) and the fiber over infinity.

## Different profile test

Use the frozen m=9 root data \(d_0=d_1=4\), with multiplicities
\(Z_0:(2,1,1)\) and \(Z_1:(1,1,1,1)\), and take the degree-two rational
map
\[
 q(u)=\frac{\eta u^2+\gamma}{u^2+1},\qquad
 \gamma\ne\eta,\quad \gamma,\eta\notin Z_0\cup Z_1.
\]
Its only ramification points are \(u=0,\infty\), each of index two, over
the two finite values \(\gamma,\eta\). The two poles \(u=\pm i\) over
target infinity are unramified. Every root in \(Z_0\cup Z_1\) therefore
has two distinct unramified preimages. In the frozen parametrization of
\(\Gamma_3\), the selected branches are smooth (the parameter derivative
\((2z,3z^2+1)\) never vanishes simultaneously), including the double root.

At each root preimage set the numerical ledger values
\[
 e_b=1,\qquad \rho_b=\beta_b=0,\qquad k_i(\alpha)=m_i(\alpha)-1,
 \qquad S_{i,B,b}=m_i(\alpha).
\]
The pointwise full-J identity reads \(1=0+1-0\). The complete contact
ledger assigns the full contact to its residual sum \(T_b=S_{i,B,b}\),
with no \(M_i\) term at these selected points. This is only an aggregate
value for all other divisor components; it does not name or invent their
source incidence.

For each index, \(\nu_i=2|Z_i|\) and \(R_i=0\). The all-root sums check as
\[
\begin{array}{c|rrrr|l}
 i&K_i&\nu_i&\rho_i&\beta_i&\delta_B(d_i-K_i)=\rho_i+\nu_i-\beta_i\\
 0&1&6&0&0&6=6\\
 1&0&8&0&0&8=8
\end{array}
\]
The full pullback contacts are \(\delta_Bd_i=8\) for both outputs: the
double root contributes four in total and each simple root contributes two
for \(i=0\); the four simple roots contribute two each for \(i=1\). The
same source map has total RH ramification \(2=2\delta_B-2\): all two
units lie over \(\gamma,\eta\), outside both root sets. Thus for either
index its root ramification is zero, its finite nonroot ramification is
two, and infinity ramification is zero. The disjoint-union RH partition
also gives \(0+2+0=2\).

This profile differs from the reviewed split profile: it puts no selected
simple-root contact on either named \(M_i\), and it has no root ramification.
It therefore does not invoke the local-rings contradiction. It shows that
the coupled pointwise and per-prime equations alone do not force triplicity
or rule out other root/contact profiles.

## Actual-source gap and retained global sums

This is a rational-map and integer-ledger control, not a finite normalizer,
Keller source, or incidence table. In particular, \(\rho_b=0\) and the
residual contact values above are not asserted to arise from the actual
boundary-divisor orders or from actual component intersections. The first
gap is to determine, for every actual \(B\mid\Gamma_3\) and every point
above both root sets, the actual ramification \(e_b\), polar order \(k_i\),
boundary contribution \(\rho_b\), residual branch contribution \(\beta_b\),
and the full component-resolved contact sum, including whether either
\(M_i\) meets that \(B\). A source theorem forcing \(M_i\)-incidence at one
of these roots would kill this profile; no such universal incidence input
is present in the frozen evidence.

All actual primes remain in the generic DVR sum
\[
 \mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B,
 \qquad \epsilon_B=\operatorname{ord}_B(\pi^*f_{\Gamma_3}).
\]
The conditional \(\mu\ge24\) conclusion applies when the two distinct
marked slots and their degree-three maps are actually realized; it is not
transferred to this degree-two curve profile. No prime is removed from the
sum, no \(\epsilon_B\) or signed \(a_B\) is assigned here, and no
retained, missing, exceptional, or other-prime term is reallocated. The
signed \(a_B\) bookkeeping from the separate m=7 boundary budget is outside
these m=9 equations and remains untouched.

**Disposition:** the reviewed rootwise full-J/divisor identities sharpen
Riemann–Hurwitz, but this degree-two profile satisfies their numerical
coupling without marked crossings. Actual all-prime source incidence and
the full local ledgers remain the first gap. No m=9 exclusion or JC2 claim.
