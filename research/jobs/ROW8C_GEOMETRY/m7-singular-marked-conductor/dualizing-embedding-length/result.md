# Dualizing embedding versus the two-output length correction

**Disposition: scoped narrowing / no source-derived singular-ring computation.**
For the registered actual m=7 carrier, the common ideal at a marked point is
known, and finite duality gives the length of the dualizing-module embedding
defect. Neither determines the actual dualizing fractional ideal or the
two-output correction at a singular marked point because no source-local
presentation of that point is available in the dispatched evidence.

## Actual-source data and exact identities

At an actual prime (B) and finite marked point (y\in B), let
\(A=\mathcal O_{B,y}\), \(\bar A\) its semilocal normalization,
\(C=\bar A/A\), and \(\mathfrak c=(A:\bar A)=\operatorname{Ann}_A(C)\).
The accepted source ideal identity gives
\[
J=(h_0,h_1)A=(\Delta,R(Q_B))A.
\]
For this one-dimensional local domain, finite duality gives
\[
0\to\omega_{\bar A}\to\omega_A\to
\operatorname{Ext}^1_A(C,\omega_A)\to0,
\qquad \ell(\omega_A/\omega_{\bar A})=\ell(C).
\]
This fixes the embedding defect's length, but not its fractional-ideal
position in \(\omega_A\). In the Gorenstein case, after a choice of
fractional differential generator, \(\omega_{\bar A}\) corresponds to
\(\mathfrak c\omega_A\); absent Gorenstein/module-type data, the conductor
does not specify the trace embedding.

The independent normalization sequence for the actual two-output ideal is
\[
0\to K_J\to A/J\to\bar A/J\bar A\to C/JC\to0,
\quad K_J=(J\bar A\cap A)/J,
\]
so
\[
\ell(A/J)=\sum_{b\mapsto y}\min(\operatorname{ord}_b\Delta,
 \operatorname{ord}_bR(Q_B))
 +\ell(K_J)-\ell(C/JC).
\]
The branch minima are known from the source identity; the actual source packet
does not evaluate either correction term. The dualizing embedding defect is
\(\ell(C)\), which is a separate quantity and does not fix either
\(\ell(K_J)\) or \(\ell(C/JC)\). For a principal ideal \((h_i)\), the
kernel and cokernel of multiplication by \(h_i\) on finite-length \(C\)
have equal length, so those corrections cancel. There is no such cancellation
for this two-generator \(J\).

## Explicit fractional-ideal control and transfer obstruction

The formal cusp \(A_0=\mathbb C[[t^2,t^3]]\subset\bar A_0=\mathbb C[[t]]\)
illustrates the distinctions, but is not asserted to occur on an actual
Keller source. Its conductor is \(t^2\bar A_0\), and with the differential
generator \(dt/t^2\),
\[
\omega_{A_0}=A_0\,dt/t^2,\qquad
\omega_{\bar A_0}=t^2\bar A_0\,dt/t^2\subset\omega_{A_0}.
\]
Thus the dualizing embedding quotient has length one. Set
\(J_0=(t^2,t^3)\), matching the formal shape of the actual two-output
identity. Then \(\ell(A_0/J_0)=1\),
\(\ell(\bar A_0/J_0\bar A_0)=2\), \(K_{J_0}=0\), and
\(\ell(C_0/J_0C_0)=1\). Hence the normalization equation is
\(1=2+0-1\): the dualizing embedding defect does not absorb the two-output
conductor correction or give it a nonnegative sign.

The source-transfer obstruction is specific: the accepted m=7 data identify
the actual normalized curves \(\widetilde B\), their finite maps, and the
restrictions \(\Delta_B,R(Q_B)\), but provide no presentation of
\(\mathcal O_{B,y}\) as a subring of its branch DVRs (nor its value
semigroup, conductor, branch-gluing data, or module type) at singular marked
points. Consequently the cusp calculation cannot be attached to any actual
\(B,y\), and no source-derived \(\omega_A\), \(K_J\), or \(C/JC\) is
computed. This does not assert that an actual singular marked point exists.

## Status and next falsifier

The finite-duality and cusp identities have prior independent review
(`PASS WITH SCOPE` in
`research/jobs/ROW8C_GEOMETRY/joint-divisor-mechanisms/conductor-saturation/duality-20260925/review-independent-audit.md`;
the duality packet separately has `PASS-WITH-SCOPE`). This capsule result is
new and has not had independent review; no capsule-specific verifier is
registered or run. It makes no bound for \(T_{iB}\), \(\delta_B\), or
\(\mu\), and no m=7, m=9, parent, or JC2 conclusion.

The next falsifier is a single explicit actual split-chart Keller source and
singular marked \((B,y)\) for which one computes the completed local subring
\(A\subset\bar A\), conductor and dualizing fractional ideal, then evaluates
\(K_J\) and \(C/JC\) for its actual \(J=(\Delta,R(Q_B))\). Until that
source adapter is supplied, the abstract cusp yields no actual-source
constraint. **Consumer:** `NORMALIZER_DIVISOR_BRIDGE`; local m=7 scope only.

## Source hypothesis and first missing implication

The source hypothesis required here is: one frozen literal distinct-image
m=7 Keller pair \((P,Q)\), its original split-chart/common-resolution map,
an actual prime \(B\mid\Gamma_3\), and a singular marked point \(y\in B\)
with the full set of normalization branches over \(y\). The registered
actual-prime identity supplies \(J=(\Delta,R(Q_B))\) on each such actual
\(B\), conditional on that carrier. The edge that is established is
therefore
\[
\text{actual carrier and }B\quad\Longrightarrow\quad
J\bar A=(\Delta_B,R(Q_B))\bar A.
\]
The first missing implication is from the original source chart to the
completed image subring
\[
\widehat{\mathcal O}_{B,y}\hookrightarrow
\prod_{b\mapsto y}\mathbb C[[t_b]];
\]
none of the dispatched files supplies a selected \((P,Q,B,y)\), the
branchwise coordinate expansions, or even an actual singular marked point.
Consequently the later steps—determining module type/Gorensteinness, locating
\(\omega_{\bar A}\subset\omega_A\) as fractional ideals, and evaluating
\(K_J\) and \(C/JC\)—cannot be made source-specific. The generic finite
duality sequence proves only \(\ell(\omega_A/\omega_{\bar A})=\ell(C)\)
after \(A\) is known; it does not bridge this missing chart-to-ring step.

**Hostile falsifier:** produce one frozen literal m=7 Keller pair with its
common finite normalizer and an actual singular marked \((B,y)\). From the
original chart, compute every branch expansion and the completed image ring;
then independently determine its canonical fractional ideal and both
two-output correction terms. A discrepancy with the resulting exact length
identity, an omitted branch, or a source-derived module type contrary to any
claimed universal Gorenstein classification defeats that claim. This test
must retain all branches and the same source throughout; an abstract
semigroup-ring mutation or target-only curve does not falsify or establish
the actual-source statement.

## Independent audit of the formal calculation

For the cusp, \(A_0\simeq\mathbb C[[x,y]]/(y^2-x^3)\) with \(x=t^2,y=t^3\).
The hypersurface residue generator is \(dx/(2y)=dt/t^2\), so
\(\omega_{A_0}=A_0dt/t^2\). The normalization differential module is
\(\mathbb C[[t]]dt=t^2\mathbb C[[t]]dt/t^2\); it is contained in
\(\omega_{A_0}\), and the quotient is
\(A_0/(t^2\mathbb C[[t]])\), spanned by the class of \(1\), hence has length
one. For \(J_0=(t^2,t^3)A_0\), one has
\(J_0\bar A_0=t^2\bar A_0\subset A_0\), so
\(K_{J_0}=(J_0\bar A_0\cap A_0)/J_0=0\); also \(C_0\) is spanned by
the class of \(t\), and \(J_0C_0=0\). Thus the two-output identity gives
\(1=2+0-1\), while the dualizing quotient separately has length one.

In general, tensoring the normalization sequence by \(A/J\) gives the exact
sequence with kernel \(K_J=(J\bar A\cap A)/J\) and cokernel \(C/JC\);
the normalization quotient is the sum over every branch above \(y\). Its
length identity retains both correction terms with signs
\(+\ell(K_J)-\ell(C/JC)\). The duality sequence instead gives only
\(\ell(\omega_A/\omega_{\bar A})=\ell(C)\). Neither this equality nor the
cusp's Gorenstein module type evaluates either correction for an actual
source point. The registered m=7 source evidence selects the ideal
\(J=(\Delta,R(Q_B))\), but supplies no actual singular marked local ring,
normalization branch expansions, or module type; no source-specific
dualizing embedding or conductor correction follows.

## Proof-graph and global-path status

No proof-graph edge is closed by this local result. `NORMALIZER_DIVISOR_BRIDGE` remains open, including the source-specific-intersection input to `ROW8C_GEOM_CONSUMPTION`. The controller path map keeps an actual-source joint-geometry bridge as a global backup; these results supply neither the same-source marked-ring adapter nor the complete component and infinity data needed by that route.
