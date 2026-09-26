# Conductor correction at the split m=9 marks

24 September 2026. **NARROWED; exact curve calculation, actual-source incidence
still open.** The branch-conductor correction is zero at both selected marks.
The conductor of the whole nodal target curve is supported elsewhere and pulls
back compatibly to each degree-three curve slot. This does not construct actual
normalizer primes or a Keller source.

## Frozen inputs and exact scope

Base commit: `570518ba1380042ca20d526f0702443abc0bb823`. The 12 working-tree
input hashes in `source-pins.json` were all checked at dispatch and matched.
The relevant reviewed curve data are
\[
 H=y^2-x(x-3/4)^2,\quad \kappa=1/16,\quad
 \nu_3(z)=(z^2,z^3+z),
\]
\[
 \varphi_0=H\circ\nu_3=\tfrac7{16}z^2(8z^2+1),\qquad
 \varphi_1=\varphi_0+\tfrac1{16}.
\]
The split ledger selects a simple root \(a\in Z_0\) and a root \(b\in Z_1\),
on separate degree-three maps \(q_0(u)=a+u^3\), \(q_1(v)=b+v^3\). At both
selected points \((m_i,k_i)=(1,0)\), the assigned actual-prime incidence is
\(I(C_{B_j},M_i)=1\), and the full contact equation is \(e_b=3I+T=3\).
Those last incidence assignments remain curve-ledger data, not source facts.

## Local branch-conductor formula

Let \(C\) be an irreducible plane branch with primitive normalization
\(\gamma(t)=(x(t),y(t))\), reduced equation \(f\), and conductor exponent
\(c=\operatorname{ord}_t(\mathfrak c_C\mathcal O_{\widetilde C})\). For a
regular function \(h\) with \(m=\operatorname{ord}_t h(\gamma(t))>0\), set
\(k=\operatorname{ord}_t\{f,h\}(\gamma(t))\). In characteristic zero,
\[
 (f_x,f_y)|_\gamma=\lambda(t)(y'(t),-x'(t)),\qquad
 \{f,h\}|_\gamma=\lambda(t)(h\circ\gamma)'(t).
\]
The plane-branch different/conductor identity gives
\(\operatorname{ord}_t\lambda=c\). Therefore
\[
 \boxed{k=m-1+c.}
\]
This is the local polar correction; it concerns the conductor of the selected
irreducible branch. If one instead uses the reduced equation of a multi-branch
curve, the other branches add their intersection orders to the polar order.

For each selected mark, \(m=1\). Then \((h\circ\gamma)'(0)\ne0\), so the
branch is smooth, its conductor exponent is \(c=0\), and the correction
\(k-(m-1)\) is exactly zero. The pinned parameterization also verifies this
directly: \(\nu_3'(z)=(2z,3z^2+1)\) never vanishes. The source-Jacobian
identity at either marked row consequently remains
\[
 e_b(m-k)=e_b=\rho_b+1-\beta_b=3
\]
for the split ledger's assigned \((\rho_b,\beta_b)=(2,0)\). The full divisor
contact is independently \(S=e_bm=3=3I(M_i)+T=3+0\). No conductor term is
available to change either equation at these marks. For an actual incidence,
these statements are conditional on the pinned actual-source hypotheses and
on the listed contact assignment; they do not establish that assignment.

## Global conductor and compatibility of the two slots

The affine image curve has equation
\[
 Y^2=X(X+1)^2,\qquad X=z^2,\quad Y=z^3+z.
\]
Its only singular point is the node \((-1,0)\), with normalization preimages
\(z=i,-i\); the projective point at infinity is smooth. The whole-curve
conductor ideal pulled to \(\mathbb C[z]\) is
\[
 (z-i)(z+i)\mathbb C[z]=(z^2+1)\mathbb C[z].
\]
Thus its conductor divisor has order one at each of \(i,-i\), total degree
two. This is a whole-curve conductor contribution at the two branches of the
node, not a singular-branch correction at either marked incidence. Indeed,
\(\varphi_0(\pm i)=49/16\) and \(\varphi_1(\pm i)=50/16\), so neither node
preimage is a marked root.

For either split map \(q_j(w)=c_j+w^3\), where \(c_0=a\), \(c_1=b\), the
values \(\pm i\) are distinct from \(c_j\) and infinity. Each has three
distinct unramified preimages. The pullback conductor divisor therefore has
degree six on each slot, supported away from its marked point; across the two
slots the formal total is twelve. Each map's Riemann--Hurwitz ramification
remains exactly two at its marked finite value and two over infinity, totaling
four. The conductor points add no ramification and consume no part of that
budget. The two local zero corrections and the global nodal conductor
therefore coexist without an equation-level contradiction.

This compatibility is only for the two curve maps. It neither realizes their
conductor points as source-boundary data nor supplies the actual
component-resolved \((\rho,T,\beta,k)\) values. If both slots were distinct
actual primes, the pinned source-boundary adapter still imposes
\(\mu\ge24\); no pinned upper bound on \(\mu\) excludes them. The same-prime
tree obstruction remains unchanged and is not repeated as an across-prime
argument.

## Disposition

**NARROWED / no-go for a conductor-based local exclusion.** At the two marked
split incidences the branch-conductor correction is forced to zero. The only
global conductor of the pinned target cubic is supported at the node, away
from both zero fibers, and its pullbacks fit both hypothetical degree-three
slots and their Riemann--Hurwitz budgets. The first missing source datum is
still the actual list of primes over \(\Gamma_3\), with their \((\epsilon_B,
\delta_B)\), marked incidences, and complete all-root component contact data.
No actual-source realization, \(m=9\) exclusion, or JC2 conclusion follows.
