# The source frame does not select the marked tube braid

24 September 2026. **AUTHOR-PROOF; evidence-boundary result.** This checkpoint
tests whether the reviewed G18 source interface determines the intended tube
class, its lift, and its complete marked-divisor braid in the frame of the
source-certified path. It finds a precise missing relation. It does not show
that an independently prescribed geometric tube fails to satisfy that
relation.

## Carrier and retained marks

Assume an actual Keller source \(F=(P,Q)\) in the literal split first-free G18
carrier, with \(X=P,Y=Q\), complete reduced nonproper divisor \(D\), full
complement \(U=\mathbb A^2\setminus D\), fixed G18 basepoint \(b\), source
fibre \(\Omega\), and actual transitive action
\[
\rho:\pi_1(U,b)\longrightarrow \operatorname{Sym}(\Omega).
\]
Use the complete based frame: every nonvertical generic-fibre meridian,
every vertical lasso, and every active and inactive divisor component remain
present. Keep all missing primes and their source-sheet labels, including
both distinct \((e,f)=(3,1)\) primes and the third active component when the
two prime images are distinct. Keep the same \(A_*\), component marks, and
source labels. No filling, relabelling, conjugating-path insertion, or
seven-sheet census change is made.

For the selected active puncture \(j\), retain its G18 arc \(\alpha_j\),
positive local meridian \(m_j\), based meridian
\(\gamma_j=\alpha_jm_j\alpha_j^{-1}\), and endpoint \(q_j\). The reviewed
source-certified producer selects \(s\in A_*\), lets \(e_j>1\) be the length
of the actual \(\rho(\gamma_j)\)-cycle containing \(s\), and constructs
\[
\tau_j^{\rm prod}=\gamma_j^{-e_j}\alpha_j,\qquad
c_j^{\rm prod}=\alpha_j(\tau_j^{\rm prod})^{-1}=\gamma_j^{e_j}.
\]
Its lift matches the lift of \(\alpha_j\) at \(s\). Its reviewed disk
factorization is on the complete source plane and complete \(D\), but it is
not a complete marked G18 braid word and it does not certify all of \(A_*\).

## Exact missing relation

The G18 interface gives the comparison formula conditionally: if a separate
component-tube connector \(\tau_j^{\rm tube}\) to the same local meridian is
supplied, then
\[
c_j^{\rm tube}=\alpha_j(\tau_j^{\rm tube})^{-1},\qquad
\gamma_j=c_j^{\rm tube}
  (\tau_j^{\rm tube}m_j(\tau_j^{\rm tube})^{-1})
  (c_j^{\rm tube})^{-1}.
\]
It does not select \(\tau_j^{\rm tube}\), its endpoint-relative class, its
source lift, or its full marked-divisor \(P\)-braid. Thus no actual
\(c_j^{\rm tube}\) is instantiated by the current source interface.

For any actual path to the same \(q_j\), endpoint-fixed path classes form a
\(\pi_1(U,b)\)-torsor. Define the based difference
\[
\sigma_j=[\tau_j^{\rm tube}(\tau_j^{\rm prod})^{-1}]
  \in\pi_1(U,b).
\]
With G18's left-to-right concatenation convention,
\[
[\tau_j^{\rm tube}]=\sigma_j[\tau_j^{\rm prod}],\qquad
c_j^{\rm tube}=c_j^{\rm prod}\sigma_j^{-1}
               =\gamma_j^{e_j}\sigma_j^{-1}.
\]
Therefore the precise relation identifying the tube with the producer path
is \(\sigma_j=1\) in the **full** \(\pi_1(U,b)\), equivalently a homotopy
between them rel \(b,q_j\) inside \(U\). If the tube is specified as an
embedded geometric tube, provide an endpoint-relative isotopy. Endpoint
data or source-sheet transports alone are weaker. For an action-only
consumer, the relevant weaker datum is the action of \(\sigma_j\) on the
required marked labels, followed by the action test for \(c_j^{\rm tube}\);
it is not a full-complement path-class identity.

## Why endpoints and even all source lifts do not determine it

Let \(N_j\) be the finite order of \(\rho(\gamma_j)\), and for an integer
\(k\) set
\[
\sigma_{j,k}=\gamma_j^{kN_j},\qquad
\tau_{j,k}=\sigma_{j,k}\tau_j^{\rm prod}.
\]
These paths have endpoint \(q_j\). Since \(\rho(\sigma_{j,k})=1\), lifts of
\(\tau_{j,k}\) and \(\tau_j^{\rm prod}\) from **every** label of \(\Omega\)
have the same endpoints. But let \(f_j\) be a reduced equation of the
irreducible component met by \(m_j\). The map \(f_j|_U:U\to\mathbb C^*\)
induces winding \(\nu_j\) with \(\nu_j(\gamma_j)=1\). Hence
\[
\nu_j(\sigma_{j,k})=kN_j\ne0\quad(k\ne0).
\]
So \(\sigma_{j,k}\ne1\) in the retained full complement, despite identical
endpoints and identical source lifts on all sheets. The corresponding
comparison is
\[
c_{j,k}=\alpha_j\tau_{j,k}^{-1}
        =\gamma_j^{e_j-kN_j};
\]
it differs from \(c_j^{\rm prod}\) in the full complement, while
\(\rho(c_{j,k})=\rho(c_j^{\rm prod})\).

This is a source-compatible ambiguity for every actual source under the
stated hypotheses, not an abstract permutation example. The paths
\(\tau_{j,k}\) are **not asserted to be admissible component tubes**. The
argument proves that endpoint and finite-source-lift data cannot imply
\(\sigma_j=1\); it does not rule out further geometric data selecting one
class.

## Why the existing connector controls do not supply the relation

The reviewed projection-base-lasso result gives \(\rho(J_X)=1\) for its
specified subgroup of base lassos. It does not prove that an actual
\(\sigma_j\) belongs to \(J_X\), and it does not kill active generic-fibre
meridians such as \(\gamma_j^{N_j}\) in the full complement. The full-J
consumer audit likewise computes no actual connector word. A module or path
groupoid can evaluate a specified class but cannot select the missing
\(\sigma_j\).

A marked \(P\)-braid/van-Kampen trace for the actual tube must therefore be
supplied in the same basepoint frame as \(\tau_j^{\rm prod}\). It must retain
the complete set of punctures, distinguished arcs, vertical-lasso data,
prime-cycle marks, and the source labels transported along the trace.
Sheet permutations, linking vectors, or a braid after forgetting these marks
do not recover the full based word.

## First gap, falsifier, and next test

- **Exact first gap:** no independently specified \(\tau_j^{\rm tube}\) in
  the current G18 data, hence no actual \(\sigma_j\), source-lift comparison,
  or full marked-divisor braid to reduce in the retained frame.
- **Relation needed for path identification:** compute or prove
  \(\sigma_j=1\) in \(\pi_1(U,b)\), for example by an endpoint-relative
  isotopy in \(U\).
- **Relation needed for an action consumer:** provide the marked action of
  \(\sigma_j\) on the same \(A_*\) and verify the resulting
  \(c_j^{\rm tube}\) action (or charge its support and index). Full path
  equality is sufficient but not necessary for this weaker task.
- **Cheap falsifier:** for a frozen actual tube, a nonzero component winding
  of \(\sigma_j\) disproves \(\sigma_j=1\). Matching source lifts on every
  sheet does not pass this test.
- **Next test:** construct the independently prescribed tube from the actual
  source; freeze its endpoint-relative isotopy class, lift on each label
  required by the consumer, and complete marked \(P\)-braid/van-Kampen trace.
  Compute \(\sigma_j\) in the unchanged full-complement frame, then test its
  action on all of \(A_*\) and apply the existing support/index consumer.

This is an interface obstruction, not a geometric no-go. No tube is
exhibited, no altered path is promoted to a tube, and no assertion is made
about orbit joining, the row-8c sector, Q54, or JC2. The seven-sheet
\((3)(3)(1)\) classification is untouched. No PLAN or proof-graph state is
changed; integration and promotion remain with the controller.

## Frozen evidence

The statement reuses the reviewed scopes of the G18 full-frame proof, the
source-certified producer, the tube-class interface audit, the all-sheet
kernel/winding result, the full-J active-word no-go, and the projection-lasso
no-go. Exact input paths and SHA-256 digests are recorded in freeze.json.
The decisive checkpoint is the explicit distinction between:
\[
\sigma_j=1 \text{ in }\pi_1(U,b),\qquad
\rho(\sigma_j)=1,\qquad
\rho(\sigma_j)|_{A_*}\text{ pointwise fixing }A_*.
\]
Only the first identifies the endpoint-relative path class; the source
action controls in the latter two levels cannot reconstruct that class.
