# Independent L1 review: m=7 normalization correction

**Disposition: L1 is valid under its stated hypotheses.** At an actual m=7 marked point it applies if (J=(\Delta_B,R(Q_B))A) has finite colength in (A=\mathcal O_{B,y}), with (A) the reduced one-dimensional local ring and all branches over (y) included. The source packet gives the ideal and normalization-branch order identities, but does not supply a concrete source point and branch/conductor data; application there remains conditional on isolatedness/finite colength. The conclusion is a local length correction in ([-\delta_y,0]), not a sign or upper bound for complete (T_{iB}).

## Proof check

For each branch (b), the coefficient vector of the order-(m_b) initial term of the generators is a nonzero linear functional on \(\mathbb C^s\). Avoiding the finite union of its proper kernels gives a constant linear combination (h\in I) with \(\operatorname{ord}_b h=m_b\) on every branch. Thus (IB=hB) in each normalization DVR, and (h) is a nonzerodivisor on reduced pure one-dimensional (A\).

With (C=B/A), multiplication by (h) on (0\to A\to B\to C\to0) gives
\[
0\to C[h]\to A/hA\to B/hB\to C/hC\to0.
\]
The finite-dimensional endomorphism (h:C\to C) has kernel and cokernel of equal dimension. Since (B/hB\simeq\bigoplus_b\mathbb C[[t_b]]/(t_b^{m_b})\), this gives \(\ell(A/hA)=\sum_bm_b\). From (hA\subset I\), \(\ell(A/I)=\sum_bm_b-\ell(I/hA)\). Finally (I\subset hB\), so (i\mapsto i/h\bmod A\) embeds (I/hA\) into (B/A): it is well-defined and its kernel is exactly (hA\). Hence \(0\le\ell(I/hA)\le\delta\), proving \(-\delta\le\kappa(I)\le0\). No Gorenstein assumption enters.

The conductor cutoff is also exact as stated: with (T=\bigoplus_b t_b^{m_b+c_b}B_b=h\mathfrak c\), one has (T\subset I\) and (T\subset A\). Therefore \(\ell(A/I)=\dim(A/T)-\dim(I/T)\); the image of (A/T\) is the inverse image of (A/\mathfrak c\) in (B/T\), and the image of (I/T\) is generated as a vector space by the products of the generator images with a basis of (A/T\). This requires the actual subring modulo conductor and full branch expansions through the derived cutoff.

## m=7 hypothesis match and boundary

The m=7 geometry path identifies (I=(\Delta_B,R(Q_B))=(h_0,h_1)) and defines (m_b=\min(\operatorname{ord}_b\Delta_B,\operatorname{ord}_bR(Q_B))), with \(\delta_y=\ell(B/A)\); these are exactly the L1 inputs when the common zero is isolated (finite colength). The actual-normalized-local-ring packet states the same normalized branch formula and explicitly records that no concrete actual marked point with all original-coordinate branch expansions is supplied. Thus no omitted-branch issue occurs in the abstract proof, but no numerical actual-source correction or conductor computation is verified here.

For component-resolved-allocation, L1 fixes only \(\kappa_y(J)=\ell((JB\cap A)/J)-\ell(C/JC)\) as a nonpositive length difference. It gives no assignment of that scalar to a retained/missing component and no control of the separate output orders. The full identity \(\delta_Bd_i=3I_{iB}+T_{iB}\) still needs every component and infinity contribution; this local sign proves neither sign nor upper bound for the complete (T_{iB}\).

**Scoped next step:** transfer the universal sign and finite-colength computation to the singular-marked-conductor owner for source-specific adaptation. Do not promote a global m=7 residual claim from L1.

## Evidence

- `research/coord-20260926/cross-lane-bridges/lemmas.md`, L1 (statement and proof under audit).
- `research/coord-20260926/proof-paths/geometry-path.md`, §C (actual m=7 marked ideal and complete- \(T_{iB}\) boundary).
- `research/jobs/ROW8C_GEOMETRY/m7-singular-marked-conductor/actual-normalized-local-ring/result.md` (actual ideal identity; no concrete marked local ring/branch data).
- `research/jobs/ROW8C_GEOMETRY/m7-singular-marked-conductor/component-resolved-allocation/result.md` (correction formula and its non-divisorial scope).
