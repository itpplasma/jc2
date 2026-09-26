# Zero excess plus an abelian Orevkov quotient excludes a Keller counterexample

Card (coordinator, 22 September 2026, base 4bbd1504):
- Claim: Theorem 1 (E=0 and O(S_F) abelian => contradiction); Theorem 2
  (M_j > mu/2 => E >= k_j); applications excluding the (2,3),h=3,mu=12 and
  (3,4),h=2,mu=10 union end configurations; Lemma 6 (the ramification knot of
  a cyclic branched germ is null-homologous, so a cyclic A_2 cusp fails
  reviewed Cor 6.2's marked-generator condition).
- Status: AUTHOR-PROOF (external derivation supplied by the user from a
  separate model session; transcribed by the coordinator). Not reviewed.
- Depends on: budget (B) and Theorem A (C_20260922_KELLER_GENUS_DROP_BUDGET,
  IPWS); Orevkov 1986 Lemma 5.2 (imported with primary read in
  research/r30-general-polar-rules/frontier-essential-jets-20260920/heavy-missing-primes-and-classical-euler-adapter.md);
  Neumann-Norbury, The Orevkov invariant of an affine plane curve,
  arXiv:math/0110286, positive-braid results (primary review
  research/frontier-global-20260920/C/08-nori-orevkov-primary-scope.md);
  Chau's no-line-component theorem; unions Theorem E end data.
- Controls: punctured-plane pairs fail (1) (chi(S')=0 shifts the budget);
  Vitushkin data lack the finite normalizer and Lemma 5.2.
- First gap: positive excess can carry nonabelian local monodromy; the
  universal step must show such monodromy costs more excess than
  E = mu-1-sum m_i allows, or find another global obstruction.

## 1. Budget and fixed sheets

With pi: X -> A^2 the finite normalization, Z = X minus A^2 = disjoint union
of unibranch Z_i with normalization A^1, m_i the generic local degree along
Z_i, d_x the local degree at x, and E = sum_{i,x}(d_x - m_i) >= 0:

    mu - 1 = sum_i m_i + E.                                          (1)

(Euler integration: chi(X) = 1 + s = mu - sum_i (m_i - 1) - E.)
Factoring Z~_i -> Gamma~_j (degree nu_i, local degrees r_x) and putting
eps_x = d_x - m_i r_x >= 0 gives mu - 1 = sum_i m_i nu_i + sum_x eps_x (2).
Over a generic point of Gamma_j the missing sheets use sum m_i nu_i <= mu-1,
so every component meridian has a fixed sheet.

## 2. Inputs

(3) Orevkov Lemma 5.2: d_x = m_i => the image branch at pi(x) is smooth
with locally embedding parametrization (the Stein finite model is X).
Orevkov quotient O(S) = pi_1(C^2 \ S) / << im [G_p,G_p] : p in Sing S >>,
G_p = pi_1(B_p \ S). Neumann-Norbury: a positive-braid link at infinity
makes O(S) abelian.

## 3. Theorem 1

Lemma 2. E = 0 => rho(G_p) abelian for every finite p. Proof: E=0 forces
d_x = m_i everywhere, so each image branch C_x is smooth by (3). A local
orbit at a source point is trivial (F etale). At x in Z_i, a small
neighbourhood contains no other missing germ (Z disjoint, unibranch), so the
local cover branches only over C_x and factors through
pi_1(B_p \ C_x) = Z: cyclic. The local image embeds in the product of its
orbit images, hence is abelian.

Lemma 3. A transitive abelian permutation group: an element with a fixed
point is the identity.

Theorem 1. A noninvertible Keller map cannot have E = 0 and O(S_F) abelian.
Proof: by Lemma 2, rho factors through O(S_F); abelian and transitive; every
component meridian has a fixed sheet (section 1), so is trivial by Lemma 3;
meridians normally generate pi_1(C^2 \ S_F), so rho is trivial, contradicting
transitivity on mu > 1 sheets.

## 4. Application: (2,3), h=3, mu=12 excluded

The end data (N = 1; meridians a 6-cycle, a 3-cycle, a 2-cycle) give missing
components with m = 6, 3, 2, so sum m_i >= 11 = mu - 1 and E = 0. Distinct
kappa_j = b_j^2/a_j^3 make the six leading branches distinct; the end is the
positive torus braid T(6,9). Theorem 1 excludes it, uniformly over
finite-distance realizations (no genericity, transversality or enumeration
into S_12 needed).

## 5. Theorem 2 and the (3,4), h=2, mu=10 case

Lemma 4. E >= sum_j k_j c_j, where k_j = number of Z_i over Gamma_j and
c_j = number of normalization points of Gamma_j with singular image branch
(contrapositive of (3) at every preimage).
Lemma 5. At a point with two target branches the local meridian supports are
disjoint (a sheet moved by both would carry two missing germs).
Theorem 2. M_j = |supp rho(gamma_j)| > mu/2 => E >= k_j. Proof: Lemma 5
forbids multibranch points; Chau excludes Gamma_j = A^1, so c_j >= 1; apply
Lemma 4.
Application: meridian type 3^2 1^4 has M_2 = 6 > 5; two missing components
of multiplicity 3 over Gamma_2 and one of multiplicity 2 over Gamma_1 give
E <= 9 - 8 = 1 < 2 <= k_2. Excluded (independently of the E_6 link argument
in research/coord-20260922/unions-realize/).

## 6. Lemma 6: marked-generator correction

For z^m = f(x,y), f an irreducible branch, the ramification knot K bounds a
page of the open book arg z, so [K] = 0 in H_1(L). For z^2 = y^2 - x^3,
u = y - z, v = y + z gives uv = x^3 (A_2), H_1(L) = Z/3, and the missing knot
does not generate it. Reviewed Cor 6.2 requires the specific class k_x to
generate, so this local model is excluded; "Z/3 is cyclic" is not enough.

## 7. Remaining universal obligation

Positive excess can support nonabelian local monodromy, and a positive-braid
end alone only makes the local-commutator quotient abelian. Needed: a bound
showing nonabelian local monodromy at positive-excess points costs more
excess than E = mu - 1 - sum_i m_i, or another global obstruction for the
configurations surviving that comparison.
