# Refinement of identity (B): per-missing-curve degree/Riemann-Hurwitz budget

22 September 2026. Base `4abaefc6`. No independent review. Oracle:
`check_refinement.py` (numpy root counting, independent of
`check_genus_drop_budget.sage`'s Singular factorization/milnor), `ALL OK`.

| Claim | Status | Base | Depends | Controls | First gap |
|---|---|---|---|---|---|
| mu-1 = sum_i m_i*nu_i + sum_p eps_p | AUTHOR-PROOF (B-level rigor) | `genus-drop-attack/proof.md` Thm A,B | Thm A3 (chi(Z_i)=1), Thm B's Euler-integration argument | Whitney cusp, punctured plane m=2..6, synthetic nu=2 example | nu_i (deg of Z_i onto normalization of its *full* (u,v)-image) is generally != zeta_i (deg of u alone on Z_i, used in Thm D5's RH). Both named controls have nu_i=1 while zeta_i=1 (Whitney) or 3 (punctured plane): the refinement does not yet connect to (D). |

## Statement

Fix a missing curve Z_i (Thm A3: Z_i ≅ A^1). Let h_i: Z_i -> normalization
of pi(Z_i) be pi=(u,v) restricted to Z_i, followed by normalizing its image
curve; source and target are both A^1, so h_i is a polynomial map, degree
nu_i>=1. For p in Z_i let rho_p be its local ramification index under h_i,
and epsilon_p := d_p - m_i*rho_p (d_p = local topological degree of pi at
p, Section 1 of the base proof). Claims: (1) epsilon_p>=0 for every p;
(2) sum_p(rho_p-1) = nu_i-1, finite p only (polynomial RH for h_i, extended
to P^1->P^1, totally ramified over the added point); (3) mu-1 =
sum_i m_i*nu_i + sum_p epsilon_p.

## Proof

(2) is standard: a finite morphism of smooth affine curves each iso to A^1
is realized by a polynomial t = h_i(s) of degree nu_i; its extension
P^1->P^1 is totally ramified over the added point (one pole, order nu_i,
at infinity). Riemann-Hurwitz on P^1 (genus 0 on both sides) forces the
finite ramification to sum to nu_i-1.

(1): fix p on Z_i, y0=h_i(s) for s near p, s!=p, generic. h_i^{-1}(y0) then
contains exactly rho_p points of Z_i near p (definition of rho_p).
Generically the normalization map is injective near pi(p), so these rho_p
points all map under pi to one point y' in A^2; each, being general on Z_i,
has transverse local degree m_i. d_p, computed via preimages of a generic
y' near pi(p) (any such y' gives the same count), thus receives at least
m_i from each of the rho_p colliding branches, plus possibly more from
points off Z_i: d_p >= m_i*rho_p. Same generic-point/limit style as
Theorem B's own weaker d_x >= m_i; inherits its rigor level, not an
independently checked limiting argument.

(3): algebraic, from (1)-(2) plus Theorem B's Euler-integral. With
d_x = m_i*rho_x + epsilon_x and chi(Z_i)=1, rho_x=1 off a finite set:

  I_i = (m_i-1) + sum_{P_i}(d_x-m_i) = (m_i-1) + m_i*sum_{P_i}(rho_x-1)
      + sum_{P_i}epsilon_x = m_i*nu_i - 1 + sum_p epsilon_p   [using (2)].

Summing over i and using chi(X)=1+s=mu-I (Theorem A3/B) gives (3); each
I_i's "-1" cancels the "-s" in chi(X)=1+s exactly as in the base proof.

## Which points the sum runs over (reconciliation)

P_i = {p in Z_i: rho_p>1 or epsilon_p>0}, finite (Thm B). *Not* the same as
the critical points of zeta_i := deg(u|Z_i) used in Thm D5's
Riemann-Hurwitz for v on the generic u-fibre — that RH ramifies where u|Z_i
is critical (index e_p), a different map (Z_i -> A^1 via u alone) from h_i
(Z_i -> A^1 via the full (u,v)-image normalization). Both named controls
show this: punctured plane has nu_i=1 (h_i=id, v=w primitive) but
zeta_i=deg(w^2+w^3)=3; Whitney cusp has nu_i=1=zeta_i by coincidence only.
No bridge lemma nu_i<->zeta_i (or rho_p<->e_p) exists here or in the base.

## Controls (independent script, `ALL OK`)

- Whitney cusp: d(0)=3, m=2, nu=1, rho=1 => predicted d=m*rho+eps=2+1=3. OK.
- Punctured plane, m=2..6 (m=4 shown; others identical): d=m_i=4 everywhere,
  including both critical points of u|Z (eps=0: nu_i=1 forces rho_p=1
  throughout, h_1=id there too) — degenerate for testing (1)-(2).
- New synthetic pi(z,w)=(z^2+w^4,w^2), Z={z=0}: nu_1=2 (h_1(w)=w^2), first
  genuinely nontrivial rho_0=2 test. Predicted d_0=m*rho=4, confirmed by
  independent root count; eps_0=0.

## Status

(1)-(2) hold on every control tried, including the first with nu_i>1; (3)
is an exact algebraic consequence, reducing Theorem B's Euler-integration
argument to a per-point statement. Verdict: PROVED at Theorem B's own
(AUTHOR-PROOF) rigor, not independently reviewed as a genericity/limit
argument. First gap: nu_i is a new invariant not connected to zeta_i, so
(3) does not by itself sharpen Theorem D5's global budget; a bridge
nu_i<->zeta_i (or rho_p<->e_p) is needed before this feeds the frontier.
