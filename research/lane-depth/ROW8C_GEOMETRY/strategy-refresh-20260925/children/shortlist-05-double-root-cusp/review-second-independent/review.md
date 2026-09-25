# Independent source-plane audit: shortlist 05

VERDICT: REPAIR — the frozen result fails at its source-plane genus correction; the add-only corrigendum repairs that correction under its stated same-factor hypothesis.

REVIEWED SCOPE: The frozen result, patch and pins; the actual \(M_0\)-chart and retained-incidence source at the pinned revision; and the corrigendum’s projective branch, RH identity and coarse arithmetic.

FIRST BAD BRIDGE: Applying the chart-germ \(\delta=1\) to the projective closure whose degree is the source-plane factor degree \(d_B\). The chart-to-source-plane map is not a local coordinate isomorphism at the boundary cusp. The chart resolution \((2,1,1)\) and chart genus loss \(1\) remain correct on \(Y\).

## Independent reconstruction

At the double root, write \(t=s^2\), \(w=w_*+a s^3+O(s^4)\), \(a\ne0\). From the pinned chart map,
\[
D=1+t^2w=1+w_*s^4+a s^7+O(s^8),\qquad
x=D/s^4,\quad y=s^6/D.
\]
Thus
\[
x=s^{-4}+w_*+a s^3+O(s^4),\qquad
y=s^6-w_*s^{10}-a s^{13}+O(s^{14}).
\]
In the source projective plane, \([X:Y:Z]=[x:y:1]\), the chart \(X\ne0\) has \(U=Y/X=y/x\), \(V=Z/X=1/x\). Hence
\[
V=s^4/D=s^4-w_*s^8-a s^{11}+O(s^{12}),\quad
U=s^{10}/D^2=s^{10}-2w_*s^{14}-2a s^{17}+O(s^{18}).
\]
The branch is at \([1:0:0]\). Since \(V=s^4\) times a unit, \(\tau=V^{1/4}\) is an analytic uniformizer. Using \(U/V^2=t=s^2\),
\[
U=\tau^{10}+(w_*/2)\tau^{14}+(a/2)\tau^{17}+O(\tau^{18}).
\]
The source-plane multiplicity is \(4\). The characteristic exponents in the usual gcd-drop convention are \(10,17\): the order-14 term, when present, leaves the gcd at \(2\) and is not characteristic. The gcd chain is \(4,2,1\), giving Puiseux pairs \((2,5),(2,7)\) and semigroup \(\langle4,10,27\rangle\). Equivalently the strict-transform multiplicity sequence is \((4,4,2,2,2,2,2)\). Both checks give
\[
\delta_{\mathrm{plane}}=\sum m_i(m_i-1)/2=6+6+5=17,
\]
also \(c/2=34/2=17\) from the semigroup conductor. This is the plane-branch defect; it differs from the chart cusp’s \(\delta=1\).

The corrigendum’s displayed \((4;10,14,17)\) when \(w_*\ne0\) includes a noncharacteristic Puiseux term. Its zero-weight contribution \((2-2)14\) does not affect its correct \(\delta=17\) calculation.

## Degree carrier and legitimacy

The pinned source states that \(U_0\subset Y\) is an actual chart, \(U_0\setminus X=M_0\), and on it \(x=D/t^2,\ y=t^3/D\) are the original source coordinates. The forced branch is retained, so its punctured germ (\(t\ne0\)) lies in \(X\). Its normalization therefore parametrizes a branch of the corresponding irreducible source factor \(C_B\subset\{f_3(P,Q)=0\}\subset\mathbb A^2_{x,y}\); the map extends to its projective closure at \([1:0:0]\). For an identified same retained prime/factor, applying the plane defect \(17\) to the genus of that closure is legitimate. Applying the chart defect \(1\) there is not.

Here \(d_B\) is the degree in the source plane of \(\bar C_B\), while \(\delta_B\) is the degree of its normalization map to \(\widetilde\Gamma_3\). They are distinct quantities. The frozen source adapter proves the local retained branch, but it does not group the seven marked branches into global primes. Thus the source-plane correction is conditional on the stated factor identification. Other branches over \([1:0:0]\) can only increase the total defect there.

## RH and adjunction check

For an identified factor with \(r\) distinct marked points of index \(3\), these points contribute \(2r\) to RH. If \(R_B^{\rm rest}\ge0\) includes every other ramification point, including all points above target infinity, then
\[
2r+R_B^{\rm rest}=2g_B-2+2\delta_B.
\]
Plane adjunction for an irreducible degree-\(d_B\) closure gives
\[
g_B=(d_B-1)(d_B-2)/2-\Delta_B^{\rm plane},
\]
where \(\Delta\) includes every finite and infinite plane singularity. Substitution yields the corrigendum’s correct identity
\[
R_B^{\rm rest}+2\Delta_B^{\rm plane}
=(d_B-1)(d_B-2)+2\delta_B-2r-2. \tag{C1}
\]
If \(\Delta\) is split into total defect \(\Delta^\infty\) at \([1:0:0]\) and all other defects \(\Delta^{\rm other}\), then \(\Delta^\infty\ge17\) and
\[
R_B^{\rm rest}+2\Delta_B^{\rm other}
=(d_B-1)(d_B-2)+2\delta_B-2r-2\Delta_B^\infty.
\]
Nonnegativity therefore requires
\[
(d_B-1)(d_B-2)+2\delta_B\ge2r+2+2\Delta_B^\infty\ge2r+36.
\]
All signs and constants check.

The reviewed floors \(d_B\ge2r+2\), \(\delta_B\ge3\) give lower bound \(4r^2+2r+6\) on the left. Its margin over \(2r+36\) is \(4r^2-30\): for \(r=1\), \(12<38\); for \(r=2\), \(26<40\); for \(r\ge3\), the floor suffices (margin at \(r=3\) is \(6\)). Thus the corrigendum correctly withdraws the frozen result’s claim that the coarse inequality is automatic for every block. For \(r=1,2\), the floor estimates alone neither meet the necessary bound nor prove the block impossible.

## First remaining gap and scope

After the corrigendum, the conditional same-factor RH/adjunction identity is supported. The remaining bridge is actual global grouping of the forced branches into one retained prime/source factor, followed by complete source-plane singularity and normalization-ramification data for that same factor. The local adapter provides neither grouping nor bounds on the remaining defects or ramification. No partition or \(m=9\) exclusion follows.

NON-CLAIMS: No actual source realization, global prime partition, bound on the complete remainders, partition exclusion or JC2 conclusion is established here.

REOPENING CONDITION: Identify an actual retained prime carrying the specified marks in one unchanged source pair, then determine its complete projective closure defects and full normalization-map ramification, retaining all branches at infinity and all target-infinity contributions.

## Frozen inputs

Review worktree base: d8e6952f4591741faedeaf6854de2a6246be9545. The candidate’s declared base is 52d985dbccd3bfedf415b08da0ffc47306dfb8f0. Frozen packet files were untracked at review time; their content hashes are:

- result.md: e8debc2fda3438087604f9fdad1d00a3a37ab6e4b6ac81f91345c15b6d4747ce
- freeze.json: 58b3e745efdf52ce5fede01698d4b7108e31b393dcc87c62f21e104c7bde404c
- candidate.patch: b857e4bd03f2c00cfbb25163bb43da170576145f8adc85f6c152d6a0fbb0b837

Pinned source blobs at 99e6908c17286b38e0cc497e09fe5fe709efb00a, independently hash-checked:

- m9_source: 2cd6cdf4456c95b04854f4ac6fcf17a9494873049d8aa1628dd9567d3b403e71
- m9_source_review: 2df7d61e2dd93ade2444849ca52214f77f52b3db6f6a83bb1ae3cce745e1cedc
- root_support: b9c1c66aa9597be1427f20a6be0a9df7d402cb808ccd042c80544e63a7bb5458
- root_support_review: 8490ace94b25ab557f125d5275d8aab7d2d2556c5ef003edc76532e531b03b9c

Other frozen candidate inputs: theorem shortlist 2150ef5a216000b0d82027ccc07379163473be08a4ed47a475f5cc10ef79495a; evidence index 80ea263689f416407710d96c7b478ee1fbb1718d0ed9d73aa03251d4952b7d9a; mathematical contract at the declared base 9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5.

Corrigendum checked as an add-only input: corrigendum-20260925.md d5f25839a0e1bf5400a0ae42c2b2e84860556da9655d48920fa0b1cabc4765e3; freeze 62b701b2719bf7170e8e346ded9451e670d1e34350c72f132df47abf44e9d9ab; patch ea998b04d79c0d0510e86d0795977ffb191658983d3bc23e5efbc958098b6f39. Its cited prior review hash was checked: 773455f1ff7fec6b08572c7d8bdcf5be105bfafa97fc33171170f424a8cf2369.

