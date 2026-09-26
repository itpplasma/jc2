# Independent audit: retained-prime adapter at m=9

VERDICT: PASS

REVIEWED SCOPE:
The exact frozen candidate `result-retained-classification-20260924.md`, at base `06d08b08e42b43ca7d16b8492f40c9781ff07461`, under the literal m=9 source and chart hypotheses recorded in the frozen inputs. This audit checks the chart-to-normalizer adapter, simple transverse order, effectivity and retainedness, the pointwise full-J calculation, the distinction from the missing-prime boundary estimate, the same/different-prime cases, RH, the generic DVR sum, and the local model's scope.

Freeze verification: candidate SHA-256 matches `78a65a399702ef25b98bb8c6026a161e746a906bbb774d398543be605c025915`; `candidate.patch` matches the manifest SHA-256 `46311aa41cf0c52cdb7d12412b2556bb2631a49fe074f84c39da7022f748a347`; all 20 input blobs hashed at the stated base match the freeze manifest. Later worktree edits to graph/queue do not enter this audit.

FIRST BAD BRIDGE: none in the reviewed claim.

EVIDENCE:

1. **Open chart and simple order.** The frozen admission result constructs
   (U_i=\operatorname{Spec}\mathbb C[t,w,D_i^{-1}]) in the same function
   field, proves the induced map to the finite normalizer is an open
   immersion, and identifies (U_i\setminus X=M_i=(t=0)). Its
   substitutions give the unchanged source form
   \(\Omega=-t^2D_i^{-1}dt\wedge dw\). The marked root is simple, the
   selected image branch is smooth there, and its normalized map is
   immersive; with target curves transverse, \(f_3\circ\pi\) restricts to
   a function of order one on (M_i\) at \(p_i\). These are the exact
   hypotheses needed for the local divisor restriction.

2. **Effectivity and unique coefficient-one component.** In the smooth
   chart, write the effective Cartier divisor
   \(\operatorname{div}(f_3\circ\pi)=\sum_D n_DD\), with positive integer
   coefficients on its local irreducible components. Restriction to the
   smooth (M_i\), which is not a component since it maps to the distinct
   curve \(\Gamma_i\), gives
   \(1=\sum_{D\ni p_i}n_DI_{p_i}(D,M_i)\). Each nonzero term is a positive
   integer. Thus there is exactly one component, its coefficient is one,
   and its intersection with (M_i\) is one. It is smooth and transverse
   at (p_i\). Finiteness makes its image a curve, hence all of
   \(\Gamma_3\); it is not (M_i\). Since the only missing locus in this
   chart is (M_i\), its generic point is in (X\). Therefore this
   component (B_i\) is retained and \(\epsilon_{B_i}=1\).

3. **Full-J calculation and contact terms.** Since the two target curve
   equations are local coordinates, and \(v=f_3\circ\pi\) has nonzero
   differential along (M_i\), \((t,v)\) are source coordinates and
   \(B_i=(v=0)\). The full Jacobian equation is
   \(dv\wedge d\psi=U(t,v)t^2dt\wedge dv\), with \(U\) a unit, where
   \(\psi=g_i\circ\pi\). The generic order-three divisor identity along
   (M_i\) gives \(\psi=t^3h\). Comparing the coefficient of (t^2) gives
   \(-3h(0,v)=U(0,v)\) up to the unit from the target-coordinate change;
   in particular \(h(0,0)\ne0\). Hence \(h\) is a local unit,
   \(\operatorname{div}(\psi)=3M_i\) near (p_i\), and
   \(\operatorname{ord}_{B_i}(\psi|_{B_i})=3\). Because \(g_i|_{\Gamma_3}\)
   is a local parameter at the transverse point, this is exactly the
   pointwise residue ramification \(e_{b_i}(q_{B_i})=3\), so
   \(\delta_{B_i}\ge3\). The same unit computation leaves no other local
   component in the pullback of \(g_i=0\) through this point: the complete
   contact equation is \(3=3I(B_i,M_i)+T\), with \(I=1,T=0\).
   Independently, the frozen full-J ledger reads
   \(e(m-k)=\rho+1-\beta\); here \(m=1,k=0,\rho=2\) from
   \(\operatorname{ord}_{M_i}\Omega=2\), and \(\beta=0\) from the local
   equation \(f_3\circ\pi=v\) with no residual component. It gives the
   same \(e=3\). These are distinct indices from the generic coefficient
   \(\epsilon_{B_i}=1\).

4. **Boundary bound stays on missing primes.** The separate estimate
   \(r_C\ge3\), hence \(\epsilon_B=r_C+1\ge4\), is proved for the later
   boundary neighbor over the original line at infinity. Its hypotheses
   place the generic point of that divisor outside the original affine
   source. They do not hold for retained \(B_i\), whose generic point is in
   \(X\) and whose generic Jacobian is étale. The missing-prime restriction
   \(1\ge\epsilon_B\ge4\) remains valid for the stated missing/boundary
   incidence; it is not a contradiction for this retained incidence.
   The candidate preserves that distinction.

5. **Global alternatives and accounting.** The two marked target points
   are distinct (the root sets are disjoint). If \(B_0\ne B_1\), their
   terms in \(\mu=\sum_B\epsilon_B\delta_B\) total at least six. If
   \(B_0=B_1\), there is one term of size at least three, and the map has
   index three at two distinct points. The full RH identity for the
   projective normalization is \(R_B=2g_B-2+2\delta_B\); an index-three
   point uses two units, so one or two marked points use two or four units.
   At \(\delta=3,g=0\), the stated polynomial and rational controls have
   total ramification four and realize respectively one finite marked
   value plus infinity, or the two distinct marked values. These are
   compatibility controls only. The generic DVR identity retains every
   other prime and supplies no upper bound on \(\mu\); the candidate does
   not infer a contradiction or a global degree-three extension.

6. **Model and scope.** The map \((p,q)=(w,t^3)\) on \(Y_0=\mathbb A^2\)
   is finite of degree three; on \(X_0=Y_0\setminus\{t=0\}\) its
   differential is nonsingular. The candidate explicitly records
   \(X_0\not\cong\mathbb A^2\) and does not identify this model with the
   Keller source or its normalizer. It is therefore only a local finite-map
   control.

CONDITIONAL SUFFIX THAT SURVIVES:
The local assertions \((\epsilon,I,e,T,\rho,\beta)=(1,1,3,0,2,0)\) and
\(\delta\ge3\) hold at each marked point under the frozen actual-source
hypotheses. Either same-prime or distinct-prime global configurations remain
open, subject to the complete RH and DVR sums and all unmarked primes. The
missing-prime boundary exclusion survives under its own hypotheses.

UNNECESSARY DEPENDENCIES:
No all-root summed RH budget is needed for the local uniqueness or the
coefficient comparison; only the frozen chart, the simple transverse marked
point, the full Jacobian, and the generic order-three identity are used.
RH and the generic DVR formula are needed only for the stated global
accounting.

NON-CLAIMS:
No assertion that \(\delta_{B_i}=3\), that \(B_0=B_1\) or are distinct,
that either abstract control is realized by the actual source, that all
primes over \(\Gamma_3\) have been classified, or that JC2 follows.

REOPENING CONDITION:
A source-valid global constraint or certificate for the fixed normalizer
that determines the relation between \(B_0,B_1\), their full residue maps
and ramification (including infinity), and the remaining terms in
\(\mu=\sum_B\epsilon_B\delta_B\). A local model or degree-three curve
control alone does not supply this.
