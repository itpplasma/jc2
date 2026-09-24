# Actual m=9 primes over the third component are horizontal multisections

25 September 2026. **NARROWED: entrance proved; no exclusion.** On the unchanged
finite normalizer, every actual prime (B\mid\Gamma_3), retained or missing,
has a canonical induced map from its normalization to the base of the resolved
cubic pencil. Its degree and pole divisor are determined up to the actual
residue degree \(\delta_B\). This proves the section/multisection entrance
needed before applying a pencil intersection or height argument. It supplies
no upper bound on \(\delta_B\), and changes no prime status or divisor ledger.

## Actual map and degree

Use the common m=9 frame
\[
 H=Y^2-X(X-3/4)^2,\quad \kappa=1/16,\quad
 \nu_3(z)=(X,Y)=(z^2,z^3+z).
\]
The actual normalized third component has
\[
 \varphi(z)=H(\nu_3(z))=\tfrac7{16}z^2(8z^2+1),\qquad
 H(\nu_3(z)) +\kappa=\varphi(z)+\kappa.
\]
In particular \(\deg\varphi=4\), with its only pole on
\(\mathbb P^1_z\) equal to \(4[\infty]\). The two marked zero divisors
have degrees four; the double root is included.

For each actual height-one prime \(B\) of the unchanged finite normalizer
mapping dominantly to \(\Gamma_3\), retain its existing status (retained or
missing), its \(\epsilon_B\), signed source exponent \(s_B=a_B\), and
\(\delta_B=[\mathbb C(B):\mathbb C(\Gamma_3)]\). The normalization map is
\(q_B:\widetilde B\to\widetilde\Gamma_3\simeq\mathbb A^1_z\), finite of
degree \(\delta_B\). It extends uniquely to a finite map
\(\bar q_B:\overline B\to\mathbb P^1_z\) of degree \(\delta_B\) between
smooth projective normalizations. The pencil parameter on \(\overline B\) is
exactly
\[
 h_B=H\circ\pi\circ\nu_B=\varphi\circ\bar q_B:
       \overline B\longrightarrow\mathbb P^1.
\]
Therefore
\[
 \deg(h_B)=4\delta_B,\qquad
 (h_B)_\infty=4\,\bar q_B^*[\infty],\qquad
 \deg (h_B)_\infty=4\delta_B.
\]
This identifies the poles including multiplicity: every point of
\(\bar q_B^{-1}(\infty)\) is a pole, with order four times its local degree
under \(\bar q_B\). No assertion is made about the number of such points or
their individual ramification indices.

## Section criterion and conclusion

Resolve the projective cubic pencil \(H=t\) to a morphism
\(\rho:\mathcal E\to\mathbb P^1_t\). The strict transform \(C_3\) of
\(\Gamma_3\) is horizontal because \(\varphi\) is nonconstant; its map to
the base has degree four. Thus (C_3) is a 4-section, not a section. Precisely,
for an irreducible curve on \(\mathcal E\) dominating the base, the degree of
its normalization map to \(\mathbb P^1_t\) is its multisection degree; it is
a section exactly when this degree is one. The normalizations \(\overline B\)
map to \(C_3\) with degree \(\delta_B\), and their induced base map has
degree \(4\delta_B\). Hence each gives a finite parametrization of the same
4-section, of degree \(\delta_B\); it is not itself a new section of
\(\mathcal E\). This distinction avoids calling a finite cover of (C_3) an
embedded curve on \(\mathcal E\).

The calculation is unchanged by resolving the pencil base locus: on the open
where the original pencil map is defined, the base parameter is (H), so its
restriction to the strict transform has the same function field degree and
pole divisor. All exceptional terms in the finite-normalizer divisor
restrictions remain in their existing complete sums; this statement neither
absorbs them into the pencil map nor drops them. It also does not identify
pencil-fiber intersections with particular retained, missing, or exceptional
source divisors.

## First bad bridge, surviving suffix, and next test

The first invalid bridge for any proposed height/intersection exclusion is to
apply a section-only estimate to (B), or to replace its actual degree by one,
without first proving what map (B) induces. The exact map above repairs that
entrance: the image curve is a 4-section and the map from \(\overline B\) has
degree \(4\delta_B\). The remaining exact control is \(\delta_B\) together
with the pole partition/ramification of \(\bar q_B\); no cited result bounds
these quantities for all actual primes. Any height inequality must be stated
for a 4-section (or for its \(\delta_B\)-fold parametrization) and retain all
source-divisor and exceptional corrections.

The reviewed suffix that survives is: the finite normalized maps (q_B),
the actual restriction identity for (H\circ\pi\), its degree (4\delta_B\),
the pole divisor above, and the criterion distinguishing section from
multisection. The conditional divisor/contact and RH ledgers in the existing
m=9 files remain valid without modification. Nonclaims: no bound on
\(\delta_B\), no actual-prime grouping or equality/difference claim among
primes, no pole-support classification, no redistribution of \(\epsilon_B),
\(s_B\), retained/missing status, or exceptional terms, no Keller-source
exclusion, and no JC2 conclusion.

**Next test:** derive a source-valid bound or congruence for the actual
\(\delta_B\) and the full pole fiber of \(q_B\), simultaneously for retained
and missing primes, while preserving every prime and the complete
coefficient-times-intersection divisor sums. A target-curve bound alone does
not meet this test.
