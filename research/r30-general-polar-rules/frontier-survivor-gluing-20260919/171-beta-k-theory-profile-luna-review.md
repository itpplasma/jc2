# Luna review 171 — K-theory profile

Frozen Astra packet base: 39b5af03; reviewed against the current slice
correction. **PASS WITH SCOPE for (K1), (K3), and the generic-rank formula;
FAIL WITH SCOPE for beta-zero.**

- Finite flatness gives \([\bar B/h\bar B]=N[A/(h)]\) in \(K_0(A/(h))\)
  for every \(h\). Generic smoothness is needed for branch language, not for
  this base-change identity.
- The decomposition \([\bar M_h]=[R_h]+[M_h]-[C_h]\) requires an exhibited
  exact normalization/conductor sequence, for example
  \(0\to C_h\to R_h\oplus M_h\to\bar M_h\to0\), with all terms pushed
  forward to \(A/(h)\). It is not automatic from labels.
- With that sequence and the retained-source quotient identified, the
  correct slice formula is
  \(\beta_h(d)=\length(M_h/dM_h)-\length(C_h/dC_h)\). The simpler
  \(\length(M_h/dM_h)\) holds only when the conductor term vanishes on the
  slice or is absorbed into the definition of \(M_h\).
- On the normalization of a reduced smooth target curve, the missing
  module has generic rank \(\sum e(q/D)f(q/D)\), and a slice family has
  length \(r_{\rm miss}\length(R/dR)+O(1)\). Torsion/conductor corrections
  are bounded; singular and nonreduced cases need separate treatment.
- Localized controls, HK transverse slices, formal lifts, non-Keller
  infinite quotients, nodes/cusps and automorphisms retain their stated
  scopes.

**FIRST UNSUPPORTED IMPLICATION**

\[
B=\mathbf C[x,y],\ B^\times=\mathbf C^\times,\ J=1
\Longrightarrow [R_h]-[C_h]=N[R]\Longrightarrow\beta_h(d)=0.
\]

The exact local beta identity and the conditional K-theory profile are useful
new structure, but no source-plane argument removes the missing module.
