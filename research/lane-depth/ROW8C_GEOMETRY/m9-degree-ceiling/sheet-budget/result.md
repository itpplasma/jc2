# Complete finite-sheet contact budget over Γ3

24 September 2026. **ACTUAL-SOURCE IDENTITY; no numerical ceiling.**
This uses the unchanged m=9 Keller source, its complete finite normalizer and
the reviewed all-root divisor identity. It makes no realization claim for an
abstract degree-three slot.

## Claim and conventions

Let (F=(P,Q)), (Y=operatorname{Spec}A) be the actual finite normalizer,
and let (S	o\mathbb P^2) be a common resolved source carrying the actual
map to the projective target. For every actual prime (B) over
\(\Gamma_3\), retained or missing, write
\((\epsilon_B,\delta_B)\) for its transverse multiplicity and residue
degree. Thus the complete DVR degree formula is
\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B.
\]
On the normalization of \(\Gamma_3\), write
\(\varphi_i=g_i\circ\nu_3\), \(g_0=H\), \(g_1=H+\kappa\), and
\(Z_i=\operatorname{Zeros}_{\mathbb A^1}(\varphi_i)\). The m=9 frame has
\(\deg\varphi_i=4\), with all root multiplicities retained.

For a point (b\) of the normalized (B) above a root \(\alpha\in Z_i\),
let \(C_B\) be its strict transform and let \(\mathcal D_i\) be the
complete divisor of \(g_i\circ F\) on the resolved source, with actual
coefficients \(c_{i,D}\). Define
\[
S_{i,B,b}=\sum_{D\in\mathcal D_i,\ b\in D}
 c_{i,D}I_b(C_B,D).
\]
The sum includes retained-source primes, missing primes, and every exceptional
component with its full total-transform coefficient.

## Full-sheet identity

The reviewed restriction identity is \(S_{i,B,b}=e_bm_i(\alpha)\), where
\(e_b\) is ramification of the residue map on (B). Summing over every
point above every finite root, without dropping multiple roots, gives
\[
\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}
 =\sum_{\alpha\in Z_i}m_i(\alpha)\sum_{b\mapsto\alpha}e_b
 =4\delta_B.
\]
Weight by \(\epsilon_B\) and sum over **all** actual primes, retained and
missing. This yields the complete finite-sheet identity
\[
\boxed{4\mu=
 \sum_{B\mid\Gamma_3}\epsilon_B
 \sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}
 \sum_{D\in\mathcal D_i,\ b\in D}
 c_{i,D}I_b(C_B,D).} \tag{1}
\]
This is the finite-root part of the projective intersection budget; the
remaining five intersections per sheet lie over target infinity. In
particular, (1) retains every \,\((\epsilon_B,\delta_B)\) and every divisor
correction. It is an actual-source identity, not an equation-ledger model.

Separate the coefficient-three prime \(M_i\) from the rest. Put
\[
I_{i,B}=\sum_{\alpha,b}I_b(C_B,M_i),\qquad
T^{\mathrm{ret}}_{i,B}=\sum_{\alpha,b}\sum_{D\in\mathcal R_i}
 c_{i,D}I_b(C_B,D),
\]
and define \(T^{\mathrm{miss}}_{i,B}\) and
\(T^{\mathrm{exc}}_{i,B}\) by the same sum over other missing primes and
exceptional components. Then (1) is exactly
\[
4\mu=3\sum_{B\mid\Gamma_3}\epsilon_B I_{i,B}
 +\sum_{B\mid\Gamma_3}\epsilon_B\bigl(
 T^{\mathrm{ret}}_{i,B}+T^{\mathrm{miss}}_{i,B}+T^{\mathrm{exc}}_{i,B}\bigr).
\tag{2}
\]
Here \(\mathcal R_i\) means retained components of the pullback divisor,
excluding \(M_i\). All terms use actual intersection multiplicities and
coefficients; no sign or component is suppressed.

## Effect of the reviewed no-crossing result

If (B) is a missing prime over \(\Gamma_3\), the reviewed separation
theorem says it cannot meet the distinct missing prime \(M_i\) over an
affine target point. It also cannot meet any other distinct missing prime
there. Therefore, for such (B),
\[
I_{i,B}=T^{\mathrm{miss}}_{i,B}=0,\qquad
\boxed{4\delta_B=T^{\mathrm{ret}}_{i,B}+T^{\mathrm{exc}}_{i,B}.}
\tag{3}
\]
Thus a missing sheet still needs all four finite contacts per residue sheet;
they must be supplied by retained-source or exceptional components. The
no-crossing theorem does not remove those terms. For a retained (B), the
possible contact with the missing (M_i) is retained explicitly in (2).

The exact two-mark lower-bound antecedent is consequently unavailable for
two distinct actual missing primes: its required finite \(B\)-to-\(M_i\)
contacts violate separation. This does not exclude degree-three residue
maps without those contacts, and it says nothing by itself about the sum
over retained primes.

## Ceiling status and first gap

Equations (1)–(3) give no bounded right side. The smallest additional
source datum that could turn (2) into a ceiling is a uniform bound on the
complete weighted contact capacity
\[
\sum_{B\mid\Gamma_3}\epsilon_B\left(
3I_{i,B}+T^{\mathrm{ret}}_{i,B}
+T^{\mathrm{miss}}_{i,B}+T^{\mathrm{exc}}_{i,B}\right),
\]
including the retained (B)'s, with the exact coefficients and
intersections. By (2) that capacity equals (4\mu); the reviewed data give
no independent bound for it. For missing (B), (3) pinpoints the needed
invariant as the total retained-plus-exceptional contact budget, while a
global ceiling also needs the retained-prime terms. The rootwise RH and
Jacobian equations constrain these contacts locally but do not cap their
weighted sum across all actual primes.

**Disposition:** exact actual-source bookkeeping and a sharper no-crossing
consequence; no \(\mu<24\) estimate, source construction, or m=9 exclusion.
The conditional \(\mu\ge24\) marked two-missing-prime profile is dead by
the reviewed incidence obstruction, so no ceiling is sought for that
antecedent. Consumer: `NORMALIZER_DIVISOR_BRIDGE`. Fresh independent review
is required before any parent transition.
