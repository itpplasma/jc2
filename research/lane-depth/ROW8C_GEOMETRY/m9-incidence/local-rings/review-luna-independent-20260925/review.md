# Independent Luna audit: retained and exceptional local divisor test

25 September 2026. **PASS-WITH-SCOPE** (`INDEPENDENT-PASS-WITH-SCOPE`). Direct Luna review; no OpenCode or external model runner was used.

## Frozen inputs

The audited target is `continuation-retained-exceptional-20260925.md`, SHA-256 `9467a58c79cf2ef169ac9c2ab13219704077f2215a81ef7e54b4e1bfcc06bc2f`. Its `freeze-residual-20260925.json` pins 17 inputs at base `69dce916f1e872fe61059446686550cb1ce9d60f`, with `docs/proof-graph.yaml` specifically pinned to that base blob. Every listed digest was recomputed and matched. For the committed research evidence, the listed hashes also match the blobs at the frozen base and observed shared HEAD `99b75cc7fe0b3c1fa65f90432b37968971fa4a5c`. The complete exact hash list is in adjacent `input-hashes.json`.

## Local order calculation

At the generic point of a source divisor $D$, write $\Phi=t^m a$, $\Psi=t^n b$ with $a,b$ units. The coefficient of $t^{m+n-1}dt$ in the leading wedge term is the tangential residue form
\[
\eta_D=m\bar a\,d_D\bar b-n\bar b\,d_D\bar a.
\]
Thus if $m+n>0$, the full pulled-back Jacobian has order at least $m+n-1$. Its order is exactly that value precisely when $\eta_D\ne0$; if the residue form vanishes, the leading coefficient vanishes and the order is at least $m+n$. This establishes (2), including its equality case, from the full wedge without deleting either divisor. The $m=n=0$ case is correctly left unconstrained.

For a smooth curve $C$ not contained in the divisor of a regular function $\Phi$, restricting its complete effective divisor gives
\[
\operatorname{ord}_p(\Phi|_C)=\sum_D \operatorname{ord}_D(\Phi) I_p(D,C).
\]
All local components contribute nonnegative terms. The same argument gives (4) when $B\not\subset\operatorname{div}(\Psi)$ and $g|_{f=0}$ is a local parameter, identifying the left side with the retained branch index. No contact is assigned to a different prime.

## Applicability and scope

The use of the criterion is valid under the frozen hypotheses: the actual smooth source completion carries the unchanged full source-Jacobian identity; the target point is finite and the two target branches are smooth and transverse. A target-coordinate change contributes a unit. At a retained point centered in $X$, the Keller map is locally an analytic isomorphism, so each branch pulls back as one coefficient-one local branch and the transverse index is one. The divisor restriction at boundary points must continue to include every retained, missing, and exceptional component, as the packet states.

Both hostile controls check algebraically. In the retained-prime control, $a\ne0$ makes $(u,v)=(w-\alpha,t^3-a^3)$ valid analytic coordinates, so the full Jacobian equals $du\wedge dv$; the retained curve has global degree three but local index one. In the blowup control, $x=uv, y=v$ gives $dx\wedge dy=v\,du\wedge dv$, with complete divisors $B+E$ for $\Phi$ and $E$ for $\Psi$. The packet properly labels these as local controls, not admissible realizations of the frozen JC2 source.

## Verdict boundary and first missing datum

No invalid bridge was found in the stated local result. The necessary componentwise orders do not give a realization criterion, an actual incidence table, a global \(\mu\) bound, or an m=9 exclusion. The first missing datum is the source-valid complete table of components of both pullback divisors, their intersections with each retained branch and their orders at every relevant boundary point, together with the remaining finite and infinity RH terms. The result correctly leaves these claims open.
