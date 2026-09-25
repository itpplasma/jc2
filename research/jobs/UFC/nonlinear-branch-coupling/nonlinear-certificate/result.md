# Uniform affine-fibre contact certificate and boundary-profile gap

25 September 2026. **EXACT CONDITIONAL CERTIFICATE; no exclusion of the
G10b boundary profile.**

## Carrier and parameter scope

Fix any polynomial Keller pair
\[
F=(P,Q):\mathbb A^2_{x,y}\longrightarrow\mathbb A^2_{p,q},
\qquad P_xQ_y-P_yQ_x=\kappa\in\mathbb C^*.
\]
The parameters below range over all \((p,q)\in\mathbb C^2\), with no
genericity restriction. For every affine point \(z\in F^{-1}(p,q)\), the
two functions \(P-p,Q-q\) form a regular system of local parameters in
\(\mathcal O_{\mathbb A^2,z}\): their cotangent classes are linearly
independent because their Jacobian determinant is \(\kappa\). Consequently
\[
 \dim_{\mathbb C}\mathcal O_{\mathbb A^2,z}/(P-p,Q-q)=1.
\]
Thus every nonempty affine intersection of the two level curves is reduced
and has local intersection multiplicity exactly one, for every parameter
pair. Equivalently, the affine map is etale and every point-fibre is a
reduced zero-dimensional scheme.

The same statement gives a componentwise version. For any \(p\), the divisor
\(P=p\) is smooth and reduced. If \(C\) is any of its irreducible
components, its tangent line is \(\ker dP\), and \(dQ\) is nonzero on that
line by the Jacobian identity. Hence \(Q|_C\) is nonconstant and unramified.
For every \(q\), each point of \((Q-q)|_C\) has multiplicity one; the
divisor may be empty. These conclusions hold for every affine component,
including components on which \(Q|_C\) is not proper or surjective.

## Infeasibility test

Any proposed source profile that explicitly assigns a marked branch to an
affine point of \(P=p,Q=q\) with contact/multiplicity \(n\ge2\) is
impossible for every \((p,q)\in\mathbb C^2\). This is an exact
parameter-uniform certificate, rather than a sample calculation. The same
applies if the profile asserts finite ramification of \(Q|_C\) at an
affine point of a finite \(P\)-fibre.

## Why this does not certify the admitted target-polar profile

The G10b necessary profile places its exceptional divisor \(E\) at the
source boundary with \(q_E=-v_E(Q)>0\); \(Q\) has a pole at its generic
point. The other strongly non-equisingular divisor is also boundary data.
The reviewed profile does not identify a finite branch on either divisor
with an affine point of any \(P=p,Q=q\), nor does it assert an affine
component/contact assignment exhausting those branches. The affine
certificate therefore has no licensed application to \(E\), to the
positive gradient order \(q_E-M_E\), or to the finite-valued horizontal
terms in the compactified relative-canonical ledger. Extending it across
the compactification would require a source-valid branch-transfer theorem
that retains the actual affine fibre components and every branch at
infinity.

**Disposition:** exact exclusion of higher contact only on the original
affine source; precise block on transferring it to the admitted boundary
profile. No actual Keller source with that profile is excluded or realized,
and no UFC_SIGN or JC2 conclusion follows. This sharpens the discriminator
from `finite-source-units` by making its full \((p,q)\)-parameter scope and
its exact point-fibre length explicit; it does not duplicate that lemma as
a new boundary sign theorem.

## Provenance

Checkout base and worktree input hashes are recorded in `freeze.json`.
Relevant inputs are the immutable target, the reviewed G10b actual-source
profile, the G10d scope correction and review, and the existing affine-fibre
lemma. No test was added or run. No graph, queue, plan, or other job was
changed. No independent review or promotion is claimed.
