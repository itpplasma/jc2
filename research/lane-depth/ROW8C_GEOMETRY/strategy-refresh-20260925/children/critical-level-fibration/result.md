# Critical-level fibration adapter

25 September 2026. **AUTHOR ANALYSIS; no source exclusion claimed.** This local-literature check tests whether Euler characteristic, reducible-fiber, or rational-fibration results exclude the reviewed all-at-infinity profile. They do not, under the current source data.

## Frozen source hypothesis and consumer

Use one unchanged Keller pair \(F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2_{X,Y}\), with \(J(P,Q)=1\), and the reviewed d=0 chart. The distinct missing primes \(M_0,M_1\) lie above the same nodal cubic \(\Gamma=(g=0)\), with \((\epsilon,\delta,a)=(3,1,1)\) each. If the actual active \(\Gamma_3\) has no finite contact with \(\Gamma\), the reviewed source-conditional result forces

\[
g=V^2-\lambda^2s(s+\rho)^2,\quad \rho\ne0,\quad
\Gamma_3=(g=\kappa),\quad \kappa=4\lambda^2\rho^3/27\ne0.
\]

The two marked primes contribute missing degree (6) over (Gamma); the active (Gamma_3) contributes missing degree at least (1). Other primes, signed norms, and boundary terms remain open. The consumer is the ROW8C geometry strategy's no-finite-contact branch. This note does not use based paths, pencil monodromy, or Hurwitz actions.

## Local primary literature: scope test

| Source and exact result | Hypotheses and fit to this task |
|---|---|
| Chau 2004, Theorem 1, printed pp. 203–204 | For a Keller map with the stated degree profile and nonempty nonproper-value set, every component has a polynomial parametrization with the prescribed degree ratio. Applies to (F) and supports the already reviewed same-frame ((2n,3n)) adapter for (Gamma_3). It gives no theorem about fibers of the scalar composition (H=g(P,Q)), or about genera of retained source primes. |
| Chau arXiv:0710.5212v1, Theorem 1.1, arXiv p. 2 | Newton–Puiseux restrictions on dicritical/singular series of a polynomial map; for a Keller map, the nonproper-value components have the stated degree ratio. Applies to (F)'s target nonproper locus. It supplies no Euler bound for (H). |
| Jelonek 1993, Theorem 15, printed p. 259; Proposition 6, p. 261 | For dominant (f:\mathbb C^n\to\mathbb C^n), the nonproper-value set is uniruled with a degree bound; properness at a value is characterized by the generic fiber multiplicity count. Applies to (F), not (H:\mathbb A^2\to\mathbb A^1). It does not bound the finite omitted places of a retained prime over (Gamma_3). |
| Razar 1979, Theorem 3, printed pp. 104–105; Proposition 9, p. 106 | Requires a pair (f,g) with constant Jacobian and studies the *linear pencil* (f+a g+b), with the theorem's irreducibility/generation or all-level genus-zero assumptions. Proposition 9 rules out genus one for members of such a pencil. (H) is a nonlinear cubic composition; no polynomial (R) with (J(H,R)=1) is supplied. The target's elliptic generic fibers therefore do not meet the theorem's hypotheses. |
| Kaliman 1993, main theorem, printed p. 45; Theorem A, p. 46 | The weak-JC reduction concerns a coordinate function of a Keller pair whose every fiber is irreducible. Theorem A assumes an extra (h) with \(\mathbb C[p,q,h]=\mathbb C[x,y]\). (H\in\mathbb C[P,Q]); using it as (h) makes that premise the desired generation conclusion, and (H) is not a target coordinate. |
| Bonnet–Venereau 2008, Theorems 1.2–1.4, pp. 1–2 | The stated leading-term results assume a polynomial automorphism. They do not apply to a hypothetical noninvertible Keller map or to (H). |

Thus the listed literature controls target components of (F), linear coordinate pencils of Keller pairs, or automorphisms. None gives a source-level exclusion for (H) with the present hypotheses. No external search was needed.

## What the Euler calculation actually says

For (c\notin\{0,\kappa\}), the projective closure of (C_c=V(g-c)) is a smooth cubic with one point at infinity, hence genus one and compact-support Euler characteristic \(\chi_c(C_c)=-1\). The two special affine fibers (C_0,C_\kappa) are nodal cubics with \(\chi_c=0\). These target facts alone are consistent: for (F=\mathrm{id}), (H=g) has
\[
\chi_c(\mathbb A^2)=(-1)\chi_c(\mathbb A^1\setminus\{0,\kappa\})+0+0=1.
\]
This is a target-fibration control, not the required active nonproper source.

Let (A_F) be the nonproper-value set of (F). For general (c\notin\{0,\kappa\}), set (S_c=A_F\cap C_c); choose (c) away from constant levels and finitely many exceptional intersections. On (C_c\setminus S_c), (F) is a finite étale cover of degree \(\mu\). Write (r_s=\#F^{-1}(s)\) for (s\in S_c). Additivity and multiplicativity of \(\chi_c\) give the exact identity
\[
\boxed{\chi_c(H^{-1}(c))=-\mu-\sum_{s\in S_c}(\mu-r_s).}
\tag{E1}
\]
At a very general point (s\) of an active component \(A_i\subset A_F\), the degree ledger identifies
\[
\mu-r_s=D_i:=\sum_{B\ \mathrm{missing}\mid A_i}\epsilon_B\delta_B,
\]
because retained primes have \(\epsilon=1\). Thus (E1) is nonpositive and may be strictly below \(-\mu\). It is an identity, not an obstruction: it includes all active components meeting the generic cubic, and the source fiber may be disconnected and may have genus greater than one; the current data give no genus or puncture bound.

At (c=\kappa), the normalization of the smooth locus of the nodal target cubic is \(\mathbb P^1\setminus\{\infty,z_+,z_-\}\), where (z_\pm^2=\rho). For each connected piece (T_j\) of the source fiber over this smooth locus, let (n_j) be its degree and let (E_j) be the omitted points over the remaining finite target values, with ramification indices (e_b) in the completed map \(\bar T_j\to\mathbb P^1\). Retaining genus and every puncture, Riemann–Hurwitz reads
\[
\chi_c(T_j)=2-2g(\bar T_j)-r_{j,\infty}-r_{j,+}-r_{j,-}-r_{j,\mathrm{extra}}
             =-n_j-\sum_{b\in E_j}e_b.
\tag{E2}
\]
The first equality keeps the genus and all deleted points; the second follows by accounting for ramification above all three deleted target points and the extra finite omissions. If (N_\kappa=\#F^{-1}(\operatorname{node}(\Gamma_3))), then
\[
\chi_c(H^{-1}(\kappa))=-r_\kappa-M_\kappa+N_\kappa,
\quad r_\kappa=\sum_jn_j=\mu-D_\kappa,
\quad M_\kappa=\sum_j\sum_{b\in E_j}e_b,
\quad D_\kappa\ge1.
\tag{E3}
\]
There is an analogous formula over \(\Gamma\), with \(D_0\ge6\). The reviewed no-contact condition sets no value of (M_0,M_\kappa,N_0,N_\kappa); it also does not control other finite omissions. In particular (E2) does not assume a retained prime has rational normalization or that its cover has genus one.

Finally, polynomial-map Euler integration uses the full finite Euler-atypical set (S_H\) of (H):
\[
1=(1-|S_H|)\chi_c(H^{-1}(c_{\rm gen}))+\sum_{a\in S_H}\chi_c(H^{-1}(a)).
\tag{E4}
\]
The source profile does not show (S_H=\{0,\kappa\}). Even under that extra assumption, substituting (E1)–(E3) leaves the omitted-place weights, node preimages, generic intersections with other active components, and all source-fiber genera/punctures. The result is a consistency identity with uncontrolled terms, not a new bound on \(\mu\) or a contradiction.

## Barrier, next task, and controls

**Exact inapplicability barrier.** The local theorems above have no hypothesis matching the scalar (H) together with the actual prime profile. The available identities leave free (i) (S_H), (ii) finite omitted-place weights in retained covers over both nodal levels, (iii) node preimage counts, and (iv) other active-component intersections and infinity terms. No fibration/Euler exclusion follows until an original-plane theorem controls these quantities.

**Theorem-sized next task for the source lane.** From the full finite normalizer and the original \(\mathbb A^2\) source, derive a bound or exact formula for (S_H), (M_0,M_\kappa), and (N_0,N_\kappa) for the two nodal levels, retaining every other actual prime and every point at infinity. Feed those values into (E1)–(E4). A decisive output must force the Euler identity to fail or produce a contradiction with the complete prime ledger; a bare RH/Euler restatement is not progress.

**Cheapest decisive test.** First compute the complete retained/missing split over \(\Gamma_3\), its node preimages, and the finite omitted-place weights (M_\kappa) from the actual source compactification. If these remain free, the \(H=g(P,Q)\) Euler route has no numerical bound and should stop before broad fibration searches. Repeat over \(\Gamma\) only if the first ledger yields a constraint that couples the two levels.

**Closest hostile control.** At archive commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, `row8c-nodal-second-component-low/proof.md` and its independent Luna review give the exact formula \(\chi(T)=n-\sum e_b\) for an unramified normalization over \(\mathbb A^1\), and a globally étale \(\mathbb C^*\times\mathbb A^1\) example with a nodal residual curve, two transverse line intersections, and two finite omitted places. It defeats curve-only properness/Euler inference, but is not an original-plane constant-Jacobian Keller source. The identity-map calculation above separately shows that the target's two nodal critical levels already satisfy Euler integration.

**Stopping rule.** Stop this local-literature adapter here. Reopen only with a source theorem or complete compactified prime ledger that controls the free quantities in (E1)–(E4). No theorem found here excludes the all-at-infinity critical-level profile; no source proof or JC2 conclusion is claimed.

## Source hashes

Base checkout: `2bbc15bc041e8fed4a4b961c449d4336924e81e5`. Historical control snapshot: `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.

Reviewed inputs (SHA-256):

- `coincidence-no-crossing-20260925/result.md`: `24cb85b45d7eb2ea074acfa19f6558baf2bf57e5c8a3e03c1fbd9c0ec24ef69d`
- `coincidence-no-crossing-20260925/review-independent-luna/review.md`: `fd18045b4603bca51b2d5fb7cafb25ac15a6e354cf196be847f95530b638b648`
- `coincidence-contact-complement-20260925/result.md`: `07479d920cce281125a79303c6ab5046b87cb5440d66ca0237978ce6c5d3d05d`
- `coincidence-contact-complement-20260925/review-independent-luna-max/review.md`: `e16026392711e63148b1e8b1efb01627c963f28b7bf010e0387fdf0e66ac2e79`

Local literature PDFs (SHA-256):

- `chau-2004.pdf`: `68b968f0fd7e69946a10e1dfb5033e56a89e38f9e6eaba9861de0ef7fe9150af`
- `chau-arxiv-0710.pdf`: `177e9589273c01b2ed507b0d38381b33fdbe919236f39fca680c413be33e3311`
- `jelonek-1993-nonproper.pdf`: `30b497466c1c27923a918db1c7277e90485667647fb3f2d6505f3f2c26ef420e`
- `razar-1979.pdf`: `30aad71f1b3e7a5b611cb93dbc0ed9f8b717898fcbfaec63387d53ec41b01be2`
- `bonnet-venereau-2008.pdf`: `120a0c93a928096660cc4e456b5eece966e934c41e8fd3bc6061b926e6193df9`
- `kaliman-1993.pdf`: `1b04d6b922f801976cbbcd093a6b89a94390bc749a5476be12ba0ba57aa979af`

Historical hostile control at the stated commit (Git blob SHA-1; SHA-256):

- `row8c-nodal-second-component-low/proof.md`: `6fb632217fda9f14daceacfd0cf1cda824f1aaaa`; `6ed11167d43a2abdf726685c05c0e007bbc2b5cba4c3eba6b633e9db1cf4d348`
- `row8c-nodal-second-component-low/review-luna/review.md`: `cce4c87eca15512c2962841a7f794c0668ed168d`; `0c16cae9dcf904bad6a93a51e1ef602eeee59e1a1d10f74716541af3a3cdd808`
