# Complete marked conductor saturation

**Disposition: SCOPED NO-GO for a new source restriction.** Saturation preserves a finite marked ideal off the actual conductor and erases its full finite quotient at a singular conductor-supported point. For each individual output equation, the erased length is recovered exactly by summing orders on every normalized branch. The m=7 two-output common ideal has an unevaluated normalization correction. Saturation therefore adds no bound to the complete same-source divisor ledger.

## Carrier and local calculation

Use only the distinct-image literal split-chart m=7/m=9 sources and their actual finite normalizers. At each actual prime $B\mid\Gamma_3$ and marked point $y\in B$, put
$$
A=\mathcal O_{B,y},\quad \bar A=\text{finite semilocal normalization},
\quad C=\bar A/A,\quad \mathfrak c=(A:\bar A)=\operatorname{Ann}_A(C).
$$
For an ideal $J\subset A$, let $J^{\rm sat}=J:\mathfrak c^\infty$. If $A$ is normal, $\mathfrak c=A$ and saturation is the identity. If $A$ is singular, $\sqrt{\mathfrak c}=\mathfrak m_A$. For a finite marked intersection $J$ is $\mathfrak m_A$-primary, so some $\mathfrak c^N\subseteq J$ and $J^{\rm sat}=A$: saturation erases $\ell(A/J)$.

Normalization gives the exact sequence and length formula
$$
0\to K_J\to A/J\to\bar A/J\bar A\to C/JC\to0,\quad
K_J=(J\bar A\cap A)/J,
$$
$$
\ell(A/J)=\sum_{b\mapsto y}\ell(\bar A_b/J\bar A_b)
+\ell(K_J)-\ell(C/JC). \tag{1}
$$
For an individual output ideal $J=(h_i)$, $h_i\ne0$ in $A$. Multiplication by $h_i$ on the finite-length module $C$ has equal kernel and cokernel lengths. Thus the two corrections in (1) cancel and
$$
\ell(A/h_iA)=\sum_{b\mapsto y}\operatorname{ord}_b(h_i). \tag{2}
$$
The saturated quotient still loses this length at a singular point; (2) retains it by the complete normalized branch sum.

## Carrier-specific result

**m=7.** The reviewed source identity is
$$
(h_0,h_1)=(\Delta,R(Q_B)).
$$
On a normalization branch over a root $\omega$ of multiplicity $m_\omega$, this two-generator ideal has branch length $\min(s_b,m_\omega e_b)$, where $s_b=\operatorname{ord}_b\Delta$ and $e_b=\operatorname{ord}_b(Q_B-\omega)$. The source does not evaluate $\ell(K_J)-\ell(C/JC)$ for this common ideal at singular actual primes, so the common branch minima do not recover its local length. Formula (2) does hold for each individual $h_i$. The full per-prime ledger remains $\delta_Bd_i=3I_{iB}+T_{iB}$, with all retained, missing, and exceptional terms in $T_{iB}$. The signed two-output ledger keeps $a_B=v_B(xy)$ with either sign and $\mu=\sum_{Z\mid\Gamma_3}\rho_Zf_Z$, $\rho_Z\ge a_Z$; no sign, prime, or residue degree is altered by saturation.

**m=9.** For each actual $B$ and individual output, (2) retains the local Cartier length, including at singular $B$. The complete rootwise identity is
$$
S_{i,B,b}=\sum_{D\ni b}c_{i,D}I_b(\widetilde B,D)
=\operatorname{ord}_b(h_i)=e_b(q_B)m_i(\alpha),\qquad
\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}=4\delta_B.
$$
Every retained, missing, and exceptional component $D$ stays with its full coefficient; the target-infinity pole term $-4q_B^*[\infty]$ and all source-infinity terms remain distinct and present. Weighting by all actual coefficients gives $4\mu=\sum_{B\mid\Gamma_3}\epsilon_B\sum_{\alpha,b,D}c_{i,D}I_b(\widetilde B,D)$ and $\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B$.

Keep the conductors separate. The target-curve normalization conductor $(z^2+1)$ misses the marked roots. Separately, the reviewed actual-source adapter proves the two selected points $p_i\in B_i\cap M_i$ lie on smooth, transverse, retained actual primes. Hence $\mathfrak c_{B_i,p_i}=A_{B_i,p_i}$ and saturation is the identity at those two points; the individual output length is three, with $3=3I_{p_i}(B_i,M_i)+T_{i,B_i,p_i}$ and $T_{i,B_i,p_i}=0$. This does not determine other actual conductors, whether $B_0=B_1$, complete residue maps, unmarked fibers, or $\mu$. The conditional $\mu\ge24$ antecedent uses distinct missing-prime crossings; reviewed separation excludes it, and the selected $B_i$ are retained.

## Result and first gap

The local dichotomy also holds on the non-Keller curve controls, so it is not a Keller-specific discriminator. The m=7 individual principal-length formula is the only extension beyond the existing source ledgers; it supplies no bound on $T_{iB}$ or on signed $a_B$. The m=9 smoothness fact at the two selected points is already part of the reviewed retained-prime adapter.

The first missing bridge is a source-derived value or useful bound for $\ell(K_J)-\ell(C/JC)$ for the m=7 common ideal on every singular actual prime, together with a component-resolved $T_{iB}$ ledger. For m=9, a useful advance must constrain the complete actual residue maps and all weighted root, infinity, exceptional, and other-prime terms. No term can be removed by saturation.

**Consumer:** NORMALIZER_DIVISOR_BRIDGE, only at the stated m=7/m=9 split-chart scope. No actual-source counterexample, carrier exclusion, parent closure, or unrestricted JC2 conclusion follows. This synthesis is not independently reviewed; its cited source packets retain their recorded review status.

