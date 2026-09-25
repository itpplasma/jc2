# Source-factor test for m=9 place identification

**Disposition: NARROWED; author proof, independent review pending.** This
gives an exact source-level admission test for the marked degree-three slots.
It does not exclude every residual m=9 profile, produce a Keller source, bound
\(\mu\), or close `NORMALIZER_DIVISOR_BRIDGE`.

The candidate, all read inputs, and the unexecuted prompt are frozen in
[`continuation-freeze-20260925.json`](continuation-freeze-20260925.json).
The prompt is provenance only; no OpenCode route or separate review was run.

## Exact source and established marked data

Fix one unchanged polynomial Keller source
\[
 F=(P,Q):X=\operatorname{Spec}S=\mathbb A^2_{x,y}
       \longrightarrow \mathbb A^2_{P,Q},\qquad
 R=\mathbb C[P,Q]\subset S=\mathbb C[x,y],
\]
with \(K=\operatorname{Frac}R\), \(L=\operatorname{Frac}S\),
\(\mu=[L:K]\), and the actual finite normalizer
\(Y=\operatorname{Spec}A\), where \(A\) is the integral closure of \(R\)
in \(L\). Use the reviewed open immersion \(X\hookrightarrow Y\), not an
abstract cover. Let \(\Gamma_3\) be the actual irreducible target component,
\(\nu_3:\mathbb A^1_z\to\Gamma_3\) its normalization, and \(f_3(P,Q)\)
its reduced irreducible equation. Write \(v_3\) for its generic valuation.
For every actual prime \(B\mid\Gamma_3\), keep its generic divisor index
\(\epsilon_B\) and residue degree \(\delta_B\) distinct from pointwise
ramification \(e_b(q_B)\). The complete identity is
\[
       \mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B.
\]

For the two marked simple roots \(\alpha_i\in Z_i\), the reviewed local
adapter supplies \(p_i\in M_i\) and a unique local component through \(p_i\)
whose global prime \(B_i\mid\Gamma_3\) is retained. It has
\[
 \epsilon_{B_i}=1,\qquad I_{p_i}(B_i,M_i)=1,\qquad
 e_{b_i}(q_{B_i})=3,\qquad \delta_{B_i}\ge3.
\]
The global primes \(B_0,B_1\) may coincide. The roots \(\alpha_0\ne\alpha_1\)
because \(Z_0\cap Z_1=\varnothing\).

## Actual affine factors are exactly the retained places

Set \(G=f_3(P,Q)\in S\). The marked adapter ensures \(G\) is nonconstant.
Factor it in the original source ring:
\[
                         G=c\prod_{j=1}^s H_j^{n_j},
\]
where the \(H_j\in\mathbb C[x,y]\) are pairwise nonassociate irreducibles.

Each component \(C_j=V(H_j)\subset X\) maps dominantly to \(\Gamma_3\).
Indeed \(F\) is étale, hence quasi-finite, so no curve component of
\(F^{-1}(\Gamma_3)\) can map to a point; its one-dimensional image is
therefore dense in the irreducible curve \(\Gamma_3\). Its generic image is
smooth on \(\Gamma_3\). At that generic point, étaleness pulls a reduced
local equation of \(\Gamma_3\) back with order one. Thus \(n_j=1\) for every
factor in this actual marked source.

The open immersion \(X\hookrightarrow Y\) identifies the generic point of
each \(C_j\) with one retained height-one prime \(B_j\mid\Gamma_3\), and
every retained prime arises this way. At the generic points the residue
fields agree:
\[
 \kappa(B_j)=\operatorname{Frac}(S/(H_j)),\qquad
 \mathbb C(z)=\kappa(v_3)\hookrightarrow\kappa(B_j),\qquad
 \delta_{B_j}=[\operatorname{Frac}(S/(H_j)):\mathbb C(z)].
\]
The displayed inclusion is induced by the restrictions of the same source
polynomials \(P,Q\) and the target normalization coordinate \(z\). It is the
full residue extension of this place, not a curve map selected independently
of \(L/K\). Its generic divisor coefficient is
\(\epsilon_{B_j}=n_j=1\), since the component is retained in the étale source.

At each marked point the local adapter identifies its unique component with
one factor \(H_{j_i}\). Consequently
\[
                 B_0=B_1\quad\Longleftrightarrow\quad j_0=j_1.
\]
This is the source-level test missing from the abstract-slot ledger: whether
the marks share a place is decided by whether they lie on the same global
irreducible factor of \(f_3(P,Q)\), not by assigning two parameter symbols
after the fact.

This factorization only records retained places. Primes contained in
\(Y\setminus X\) need separate valuation data and remain in the full DVR sum.
An exceptional component introduced on a smooth source resolution is not a
new DVR place when it contracts to a point of \(Y\); its full coefficient and
intersection contribution must still remain in each resolved rootwise
contact sum. A component over a singular target point cannot be a divisor
factor: quasi-finiteness makes fibers over points zero-dimensional. Branches
over singular points and target infinity in the normalization of an actual
place still belong in its complete map ledger.

## What the two cubic slots can mean

Write the abstract slots as extensions of \(K_0=\mathbb C(z)\):
\[
 E_0=K_0(u),\quad u^3=z-\alpha_0,
 \qquad
 E_1=K_0(v),\quad v^3=z-\alpha_1.
\]
For slot \(i\) to be the **whole residue field** of \(B_i\), there must be an
explicit \(K_0\)-isomorphism \(E_i\simeq\kappa(B_i)\), respecting the marked
point and the complete normalized map. In particular \(\delta_{B_i}=3\).
If \(\delta_{B_i}>3\), the slot can only be an intermediate subextension if
there is an actual embedding \(E_i\hookrightarrow\kappa(B_i)\); then
\(3\mid\delta_{B_i}\) and the full map factors through the degree-three map
with remaining degree \(\delta_{B_i}/3\). Divisibility alone is not such an
embedding, and an intermediate cover is not identification of the slot with
the actual place. All lifted root fibers, other branches, and infinity terms
must be recomputed on the full map.

If \(B_0\ne B_1\), then \(j_0\ne j_1\): the two whole slots require two
different factors and \(\delta_{B_0}=\delta_{B_1}=3\). Because these marked
primes are retained, their terms in the same-field degree sum are
\(1\cdot3+1\cdot3=6\); hence \(\mu\ge6\), with every other retained or
missing prime still included. This supplies no upper bound. The boundary
adapter \(\epsilon_B\ge4\) concerns a missing/boundary prime meeting \(M_i\);
it cannot be transferred to these retained \(B_i\). The reviewed actual
missing-prime separation likewise does not identify the retained factors.

If \(B_0=B_1=B\), there is only one actual residue field and one map
\(q_B\), with two distinct points of local index three. It cannot equal both
whole slot extensions: their branch loci are respectively
\(\{\alpha_0,\infty\}\) and \(\{\alpha_1,\infty\}\), so they are not
isomorphic over the fixed base \(\mathbb C(z)\). The two-slot prime count is
therefore inadmissible in this case. The replacement is a single-place
profile whose full root fibers, finite ramification, and infinity data must
be supplied together. If that one residue field is required to contain both
slot fields as intermediate extensions, the Kummer classes of
\(z-\alpha_0\) and \(z-\alpha_1\) are independent: valuations at
\(\alpha_0\) and \(\alpha_1\) show no nontrivial product
\((z-\alpha_0)^a(z-\alpha_1)^b\), \(a,b\in\{0,1,2\}\), is a cube. Thus
\([E_0E_1:\mathbb C(z)]=9\), and this stronger interpretation requires
\(9\mid\delta_B\). It does not follow merely from the two local indices.

For the one-place alternative, Riemann--Hurwitz keeps the exact residual
\[
 R_B=2g_B-2+2\delta_B,
 \qquad R_B-4=2g_B+2\delta_B-6\ge0,
\]
after the two marked ramification contributions. At \(\delta_B=3\), the
residual is \(2g_B\); if also \(g_B=0\), the two marks exhaust ramification.
The reviewed rational curve map with two totally ramified finite values is a
control showing this merged curve profile is compatible with RH. It is not
an actual source factor or place certificate.

In every case the identity \(\sum_{b\mapsto\alpha}e_b(q_B)=\delta_B\) holds
for each root, and the reviewed complete-sheet equation retains all
\(4\delta_B\) finite-root contacts for each \(i\). Do not split, discard, or
move an unassigned root slot between places. Keep every retained and missing
prime, all exceptional total-transform terms, signed terms, and target
infinity terms explicit in the full ledger.

## Added information, limit, and next checkpoint

The closest reviewed controls prove the marked retained adapter, allow
\(B_0=B_1\) or \(B_0\ne B_1\), and give \(\delta_{B_i}\ge3\); they do not
compute the source factors or their full fields. The source-factor test adds
an exact criterion for the equality/difference of the two actual retained
places and for when a degree-three slot is a full place versus an
intermediate cover. Its same-place, two-subfield case sharpens the degree
condition to \(9\mid\delta_B\). It does not decide whether either factor or
either field extension occurs in a Keller source. The reviewed branch-support
control also remains in force: any ramification over a finite target value
on a retained \(B\) lies over a point omitted from \(X\). It does not assign
the other finite-root branches. All other abstract curve slots remain
unassigned until their full fields are matched to actual factors or boundary
valuations.

**First checkpoint:** for one unchanged source, compute and certify
\(f_3(P,Q)=\prod_j H_j\) in \(\mathbb C[x,y]\), locate the two marked
branches among those factors, and compute each associated inclusion
\(\mathbb C(z)\hookrightarrow\operatorname{Frac}(\mathbb C[x,y]/(H_j))\).
This decides whether \(B_0=B_1\), the actual \(\delta_{B_i}\), and whether
each \(E_i\) is the whole residue field or an intermediate field. The next
checkpoint is the complete decomposition of the same \(v_3\) in \(L/K\),
including all missing places, and the full per-place root/contact/branch
ledger with every resolution correction. No source factorization, common
field certificate, or complete decomposition is supplied by the current
inputs.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE`.

**Falsifier for the exact two-place profile:** a source computation showing
\(H_{j_0}=H_{j_1}\), or showing either \(\delta_{B_i}\ne3\) or no required
\(\mathbb C(z)\)-field isomorphism, rejects its admission as two whole
degree-three places. Conversely, two distinct factors with the prescribed
degree-three maps would pass this test and would leave a nonempty residual
profile. A same-factor source with both slot fields as subextensions but
\(9\nmid\delta_B\) would falsify that stronger proposed identification.

**Non-claims:** no actual \(P,Q\) factorization; no actual realization or
exclusion of the distinct-retained or merged-retained profiles; no bound on
the other \(\epsilon_B\delta_B\) terms or on \(\mu\); no m=9 or JC2
conclusion. Independent scope-matched review is pending.
