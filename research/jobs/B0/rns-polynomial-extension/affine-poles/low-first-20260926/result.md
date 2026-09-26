# Affine pole and finite-defect narrowing

## Generic-fiber cusp valuation

Use the generic recentering of B0/25, so each point (a) of the selected fiber has (P(a)=Q(a)=0), the fiber is reduced, and (J(P,Q)=\kappa\ne0). Thus (P,Q) are analytic local coordinates at (a). Since \(\gcd(r,s)=1\), the germ
\[
T=Q^r-\beta^rP^s
\]
is irreducible. Exactly one global factor \(T_i\) vanishes at (a); all other factors are units there, so \(H_i=T/T_i\) is a unit on the normalized branch. The cusp normalization is parametrized by \(P=z^r, Q=\beta z^s\), with \(z\) a local uniformizer at the point over (a\).

The exact cross-factor identity from B0/42 and its independent review B0/43 is
\[
H_i\,dz=\kappa\beta^{r-1}z^M\eta_i,
\qquad M=(r-1)(s-1).
\]
Here \(\operatorname{ord}(H_i)=0\), \(\operatorname{ord}(dz)=0\), and \(\operatorname{ord}(z)=1\). Therefore
\[
\boxed{\operatorname{ord}_a(\eta_i)=-M.}
\]
So the residue differential has an affine pole of exact order \(M\) at each generic-fiber cusp. The two output Jacobian equations produce this same identity; they do not cancel this pole.

## Finite nonzero points

At a point \(p\) with finite nonzero \(z(p)\), the same identity gives
\[
\operatorname{ord}_p(\eta_i)-\operatorname{ord}_p(H_i)
=\operatorname{ord}_p(dz)=e_p-1,
\]
where \(e_p\) is the ramification index of \(z:\bar C_i\to\mathbb P^1\). At a reviewed clean contact, \(e_p=e_j/\gcd(e_j,I_y)\), giving the exact positive finite defect used in B0/43 and summarized in B0/52. In particular, the identities encode the contact defect; they do not force it to vanish.

## First gap and next test

The first unsupported implication is that the full polynomial Keller source forces the total positive finite defect to vanish, or balances it using all factors and the complete source boundary tree. The next test is to find a source-global invariant that constrains that total beyond the componentwise identities and reviewed local or finite-jet controls.

This is a scoped narrowing only. It does not prove the required global sign, exclude nontrivial ramification, or close B0/JC2. It makes no claim about cancellation between different factors beyond the exact same-source identities above.

## Archive provenance

All sources were retrieved by `git show` at archive commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`:

- `research/frontier-parallel-20260920/B0/25-translation-stable-rns-and-generic-equilibrium-fibre.md` — SHA-256 `e38d9564c993919dbc953243960711072e9b8345185318503481520b632c4cd7`
- `research/frontier-parallel-20260920/B0/42-global-cross-factor-adjunction.md` — SHA-256 `64c8ac7bd66c5056dfe26553352bce66b219f78ee41ededb862db7d8055dd2dd`
- `research/frontier-parallel-20260920/B0/43-independent-review-cross-factor-adjunction.md` — SHA-256 `5b7c9a4a5bef60314471e7429992d73ee825e65a09d77259fd7fc95ef3835ae1`
- `research/frontier-parallel-20260920/B0/52-luna-review-adjunction-sign-strata.md` — SHA-256 `124617dd77eb08853a97988d69c646786efe0d24d62c462308a287afd04d84ec`
