# G08 — UFC differential and target-polar divisor dictionary

24 September 2026. **AUTHOR-PROOF, exact bookkeeping at stated scope; no status promotion.**

## Result and scope

Let `F=(P,Q)` be an actual Keller map on `A^2_(x,y)`, let `Y` be its full finite normalizer, and use the reviewed source coordinate `t=ax+by` and complementary linear coordinate `z`. Let `V` be the clean completion supplied by reviewed G01, so

\[
 V|_{\mathbb A^1_t}=\mathbb P^1_z\times\mathbb A^1_t,
 \qquad U=\mathbb A^1_z\times\mathbb A^1_t.
\]

Write `S={z=infinity} x A1_t`. Retain the full fibre over `t=infinity`, including every strict missing-prime transform, resolution component, and completion component. Resolve both rational target-coordinate maps on a common smooth surface `Vhat -> V` by blowups centered in `V minus U`. This can add finite-base vertical trees; those curves are not actual missing primes of (Y).

For a prime divisor `E` on `Vhat`, set

\[
 m_E=-v_E(t),\qquad k_E=\operatorname{ord}_E(\omega),\qquad
 u_E=k_E+m_E+1,\qquad \omega=dx\wedge dy.
\]

The exact dictionary is:

1. Under every boundary point blowup, the signed recurrences below hold.
2. On the target-polar sets `H_P,H_Q`, the full Jacobian gives `u_E=m_E-q_E` or `u_E=m_E-p_E`, respectively.
3. The full target-fibre polar degrees are `sum_(H_P) q_E d_P(E) = mu = sum_(H_Q) p_E d_Q(E)`.
4. The source-coordinate pole-degree identities include both actual missing primes and target-polar components:
   \[
   \deg_zP=\sum_i m_i f_i n_P(D_i)+\sum_{E\in H_P,\,m_E>0}m_Ed_P(E),
   \quad
   \deg_zQ=\sum_i m_i f_i n_Q(D_i)+\sum_{E\in H_Q,\,m_E>0}m_Ed_Q(E).
   \tag{1}
   \]
   Here (Z_i) are the actual missing primes of (Y), (D_i=\pi(Z_i)),
   (m_i=-v_{Z_i}(t)>0), (f_i=[\mathbb C(Z_i):\mathbb C(D_i)]), and
   (n_T(D_i)=\deg(T|_{D_i^\nu})), with (n_T=0) for a constant restriction.
5. The signed target-polar sums obey an exact identity, but their nonnegative-floor version needs an additional sign/admission hypothesis; the clean finite-base completion alone does not supply it. In particular G08 yields no JC2 contradiction.

All sums retain both outputs on the same source and divisor model. No `e_i f_i` factor is inserted into the reviewed Euler budget.

## Source projection and differential orders

On `V|_(A1_t)`, the rational form is a nonzero constant multiple of `dz wedge dt`. Since `dz` has a double pole at `z=infinity`,

\[
 \operatorname{div}(\omega)|_{V|_{\mathbb A^1_t}}=-2S,
 \qquad k_S=-2,
 \qquad m_S=0,
 \qquad u_S=-1.
\]

The finite fibres are whole smooth projective lines in the `z` coordinate, with no finite vertical boundary component in G01's chosen completion. For the base coordinate (t),

\[
 \operatorname{div}_V(t)=F_0-\sum_{E\subset F_\infty}m_EE,
 \qquad F_0=\mathbb P^1_z\times\{0\},
 \qquad m_E>0\ (E\subset F_\infty).
 \tag{2}
\]

Equation (2) is about the entire scheme-theoretic fibre: its coefficients are the orders of (t^{-1}), not ramification indices of (\pi:Y\to\mathbb A^2_{P,Q}). On the resolution, a strict transform of an actual missing prime retains its reviewed (m_i); exceptional divisors over singular points and further infinity blowups receive valuation orders from pullback. They are not assigned (e_i) unless they are genuine divisors of the finite map on (Y).

For any rational function (g) and a blowup (\sigma:V'\to V) at (p), write (r_j=v_{C_j}(g)) for the signed orders on the SNC components through (p). The exceptional valuation is

\[
 v_{E_{new}}(g)=\operatorname{ord}_p(g)=\sum_j r_j\,\operatorname{mult}_p(C_j)
\]

when the displayed components contain the local divisor of (g); equivalently, compute the order of its local numerator minus denominator. Thus for (t), (m_{new}=-v_{E_{new}}(t)). If (\omega=h(u,v)du\wedge dv), the pullback (du\wedge dv) vanishes once on the exceptional curve, so (k_{new}=\operatorname{ord}_p(h)+1). In an SNC chart with no other divisor through the center, the recurrences are:

| Center | New signed base order | New differential order | New (u) |
|---|---:|---:|---:|
| Strict transform of an old component | m unchanged | k unchanged | u unchanged |
| Smooth point of one component ((m,k)) | (m_{new}=m) | (k_{new}=k+1) | (u_{new}=u+1) |
| Crossing of two components ((m,k),(n,\ell)) | (m_{new}=m+n) | (k_{new}=k+\ell+1) | (u_{new}=u_1+u_2) |
| Point off (\operatorname{div}(t)) and (\operatorname{div}(\omega)) | (m_{new}=0) | (k_{new}=1) | (u_{new}=2) |

These are signed formulas. A zero of (t) has (m<0); a finite-base component over (t=c\ne0) has (m=0); an infinity component has (m>0). For example, the chart (u=s,v=sw) at a crossing gives
(\omega=s^{k+\ell+1}w^\ell\cdot\text{unit}\,ds\wedge dw) and
(v_{E_{new}}(t)=v_{C_1}(t)+v_{C_2}(t)). The (u)-recurrences follow by adding these two equalities.

For target functions, keep signed valuations (r_E=v_E(P),s_E=v_E(Q)). They obey the same local-order rule; polar coefficients are (p_E=[-r_E]_+) and (q_E=[-s_E]_+). Positive pole orders do not add across a crossing if a zero of the same function is also present. If the target maps are already morphisms at the center, the exceptional curve maps to the center image and has degree zero under each target coordinate. At an indeterminacy center its target degree must be computed from the resolved map; it is not inferred from (m,k).

The full Jacobian is an equality of rational forms on every common model:
\[
 dP\wedge dQ=\kappa\,\omega,\qquad
 \operatorname{ord}_E(dP\wedge dQ)=k_E.
 \tag{3}
\]
In particular, under a point blowup both sides acquire the same exceptional order. A blowup does not create a new Jacobian coefficient independently of the source differential.

## The two target-polar identities

Work on one common smooth model resolving the rational functions (P,Q) and retaining every boundary component. Define

\[
 H_P=\{C:\ P|_{C^\nu}\text{ is nonconstant and }q_C:=-v_C(Q)>0\},
 \quad d_P(C)=\deg(P|_{C^\nu}:C^\nu\to\mathbb P^1),
\]

and define (H_Q) by interchanging (P,Q), with
(p_C=-v_C(P)>0) and (d_Q(C)=\deg(Q|_{C^\nu})). These are target-polar divisors: (H_P) lies over (Q=\infty) while (P) varies; it is not by definition an actual missing prime of (Y).

At the generic point of (C\in H_P), take a normal coordinate (s) and a parameter (w) on (C). Then

\[
 P=p_0(w)+O(s),\quad p'_0(w)\ne0,\qquad
 Q=s^{-q_C}h(s,w),\quad h(0,w)\ne0.
\]

The tangential-normal term of (dP\wedge dQ) has order exactly
(-q_C-1); the other term has order at least (-q_C). Therefore no cancellation changes the order, and (3) gives

\[
 k_C=-q_C-1,\qquad u_C=m_C-q_C.                 \tag{4P}
\]

On (C\in H_Q), the symmetric calculation gives

\[
 k_C=-p_C-1,\qquad u_C=m_C-p_C.                 \tag{4Q}
\]

These equations do not assign finite-map ramification indices to the target-polar divisors.

For generic (P=\lambda), take the smooth projective completion of every component of that affine fibre. The generic fibre is connected by the reviewed generic-line result; allowing a disjoint union would give the same sum. The map (Q) on this complete fibre has degree (\mu=[\mathbb C(x,y):\mathbb C(P,Q)]): a generic pair ((\lambda,\eta)) has exactly (\mu) points. Its poles occur precisely at intersections with (H_P). A divisor (C\in H_P) contributes pole order (q_C) at each of its (d_P(C)) intersections, counted with multiplicity. Hence

\[
 \sum_{C\in H_P}q_Cd_P(C)=\mu,
 \qquad
 \sum_{C\in H_Q}p_Cd_Q(C)=\mu.                 \tag{5}
\]

This is the complete target-polar degree identity. In signed form, (4)–(5) give

\[
 R_P^{\rm sgn}:=\sum_{H_P}m_Cd_P(C)
       =\mu+\sum_{H_P}u_Cd_P(C),\qquad
 R_Q^{\rm sgn}:=\sum_{H_Q}m_Cd_Q(C)
       =\mu+\sum_{H_Q}u_Cd_Q(C).               \tag{6}
\]

The superscript matters: (m_C) can be zero or negative on a finite-base component of the common resolution. Thus (6) by itself is not a lower bound by (\mu).

## Complete source-coordinate pole-degree identity

On the original source coordinate chart (U=\mathbb A^1_z\times\mathbb A^1_t), write (P,Q\in\mathbb C[z,t]). For generic (P=\lambda), the degree of the map (t) on the normalized fibre is (d_z(P):=\deg_zP): a generic (t=c) gives exactly that many solutions of (P(z,c)=\lambda), counted with multiplicity. Its pole divisor is supported at the boundary of that fibre. At a genuine missing prime (Z_i), the number of points on a generic (P)-fibre is

\[
 \delta_P(Z_i)=f_i n_P(D_i),
 \quad D_i=\pi(Z_i),
\]

so its contribution to the pole degree of (t) is (m_i\delta_P(Z_i)). Every remaining point at which (t) has a pole and (P) is generic finite lies on (H_P), with contribution (m_Cd_P(C)). Components on which (P) is constant or (P=\infty) are avoided by a generic finite (P)-fibre. Boundary points where (t) is finite are not poles and contribute zero. This proves (1), and the same argument proves its (Q) version.

Let

\[
 R_P^+=\sum_{C\in H_P,\,m_C>0}m_Cd_P(C),\quad
 R_Q^+=\sum_{C\in H_Q,\,m_C>0}m_Cd_Q(C).
\]

Combining (4)–(5) with (1) yields the fully signed consumer form

\[
\begin{aligned}
 \deg_zP={}&\sum_i m_if_in_P(D_i)+\mu
       +\sum_{H_P,\,m_C>0}u_Cd_P(C)
       -\sum_{H_P,\,m_C\le0}q_Cd_P(C),\\
 \deg_zQ={}&\sum_i m_if_in_Q(D_i)+\mu
       +\sum_{H_Q,\,m_C>0}u_Cd_Q(C)
       -\sum_{H_Q,\,m_C\le0}p_Cd_Q(C).
                                                        \tag{7}
\end{aligned}
\]

This records the omitted nonpositive-(m) polar terms explicitly. If an independent source argument proves (m_C>0) and (u_C\ge0) on all of (H_P,H_Q), then (7) simplifies to the useful lower bounds
(\deg_zP\ge\mu+\sum_i m_i f_i n_P(D_i)) and
(\deg_zQ\ge\mu+\sum_i m_i f_i n_Q(D_i)). Those signs are not consequences of G01 alone.

For actual missing primes the reviewed source Euler theorem gives

\[
 \mu=1+\sum_i e_i+\sum_i\sum_{p\in Z_i}(d_p-e_i)\ge1+\sum_i e_i.                              \tag{8}
\]

Here `e_i` is the generic normal index of the finite map `Y -> A^2_(P,Q)`, and `d_p` is its local degree at a closed point `p in Z_i`; only finitely many `d_p-e_i` are nonzero. The residue degree `f_i` occurs only in the separate curve degree `f_i n_T(D_i)`. No `e_i f_i` term is justified in (8). On a genuine missing divisor the generic tame finite-map calculation supplies (k_{Z_i}=e_i-1) when the divisor is considered on its smooth generic locus. A resolution component contracted to a point of (Y), or a target-polar component over target infinity, receives no such (e_i) label.

## Signed calibrations and blowup table

The following admissible model is the identity Keller automorphism
(P=t=x, Q=z=y), (Y=U=\mathbb A^2), so the actual missing-prime set is empty and (\mu=1). Take
(V=\mathbb P^1_z\times\mathbb P^1_t), (U=\mathbb A^1_z\times\mathbb A^1_t). Let (S=(z=\infty)) and (F_\infty=(t=\infty)). Directly, (dx\wedge dy=dt\wedge dz), so

\[
 \operatorname{div}(dx\wedge dy)=-2S-2F_\infty.
\]

| Component | Role | (m=-v(t)) | (k=\operatorname{ord}(dx\wedge dy)) | (u=k+m+1) | Target polar data |
|---|---|---:|---:|---:|---|
| (S) | horizontal completion section | 0 | −2 | −1 | (H_P): (q=1,d_P=1) |
| (F_\infty) | full source-projection infinity fibre | 1 | −2 | 0 | (H_Q): (p=1,d_Q=1) |
| (Z_i) on (Y\setminus U) | actual missing primes | none | none | none | none |

Thus
(\sum_{H_P}qd_P=\sum_{H_Q}pd_Q=1=\mu), but
(R_P^{sgn}=R_P^+=0) and (R_Q^{sgn}=R_Q^+=1). Formula (7) gives
(\deg_zP=0) and (\deg_zQ=1), as it should. This is the required empty-boundary falsifier: an identity equating a target-polar total or (mu) to a sum over actual missing primes alone is false. Completion-boundary polar components must be included. It also shows that the claim (R_P\ge\mu) is false for an allowed source direction unless its nonpositive-(m) term is excluded.

For comparison, use the equally valid generic linear source direction (t=x+y, z=x) for the same automorphism. On a generic (P=\lambda) fibre, (t=\lambda+y) has one simple pole, (q=1), and (u=0); the (Q)-fibre gives the symmetric calculation. Both target-polar terms then equal (mu=1). This repairs that example by a direction choice; it proves no uniform sign theorem for arbitrary maps or for all target-polar divisors.

The blowup checks below all use the same identity model. A center on the boundary is allowed; a center in (U) is not.

| Blowup center | New ((m,k,u)) | New target role in this model | Effect on (5)–(7) |
|---|---:|---|---|
| General free point away from (\operatorname{div}(t)) and (\operatorname{div}(\omega)) | ((0,1,2)) | If the maps extend there, both target coordinates are constant on the exceptional curve | (d_P=d_Q=0); no polar sum changes |
| Smooth point of (S), (t=c\ne0,\infty) | (m=0,k=-1,u=0) | (Q) still has pole order 1, but (P=t) is constant (c) | Not in (H_P); generic (P)-fibre misses this vertical finite tree |
| Smooth point of (F_\infty), away from (S) | (m=1,k=-1,u=1) | (P) has a pole; (Q) is constant on the exceptional curve | Not in (H_Q); existing (F_\infty) term stays fixed |
| Crossing (S\cap F_\infty) | (m=1,k=-3,u=-1) | Both (P,Q) have poles; the exceptional maps to ((\infty,\infty)) | Not in either horizontal target-polar set; its negative (u) is not a negative surplus term |
| Crossing (S\cap F_0), (F_0=(t=0)) | (m=-1,k=-1,u=-1) | (P) is constant (0); (Q) has pole | A finite-base vertical component, not in (H_P); this is F01's removable tree |
| Blowup at a point of retained (U), (t(p)\ne0) | Formally ((m,k,u)=(0,1,2)) | Not a boundary divisor of the same retained source | **Disallowed:** it changes the model over (U) and invalidates G01's unchanged-open contract |

The crossing (S\cap F_0) row is computed from (k_S=-2,m_S=0) and (k_{F_0}=0,m_{F_0}=-1). The new exceptional has (k=-2+0+1=-1), (m=-1), and (u=-1). The crossing (S\cap F_\infty) similarly has (k=-2-2+1=-3), (m=0+1=1), (u=-1). Contracting the first exceptional curve recovers G01's clean finite fibre; no infinity component is changed.

At a smooth point on a polar component (C\in H_P), (q_{new}=q_C), but if (P) is already a morphism there the exceptional is (P)-constant and contributes (d_P=0); the strict-transform contribution is unchanged. At an SNC crossing, (v_E(P)) and (v_E(Q)) are the sums of the signed orders of the branches. If a target-coordinate map is unresolved at that center, its degree on the exceptional is determined only after resolving its initial forms. These rules prevent counting every polar exceptional divisor as a new generic-fibre sheet.

## Exact limitation and first surviving gap

G01 gives a clean finite-base completion of the actual full normalizer, not a bound on target-polar degrees or signs of (u_E). Resolving (P,Q) can reintroduce finite-base vertical trees outside the resolved normalizer; their signed (m_E) may be (0) or negative, and they must remain separate from the actual missing primes. Even on the clean identity model, (u_S=-1) on a target-polar horizontal section. Thus the exact identity (R_P^{sgn}=\mu+\sum u_Ed_P(E)) is the correct universal bookkeeping statement, while a floor (R_P\ge\mu) needs a new source-admission/sign theorem. Choosing the source direction away from finitely many target-polar centers removes the particular (m=0) identity example but does not prove that missing theorem.

**JC2 effect:** none. Equation (8) and the complete pole-degree identity are necessary constraints on one actual source; they neither bound (\deg_zP,\deg_zQ) nor force the target-polar surplus/deficit to have a contradictory sign. The closest controls establish the e-only budget and the special (t=xy) polar floor; they do not transfer that floor to an arbitrary linear source projection without an extra identity. This packet supplies the blowup dictionary and isolates the exact sign/admission gap.

## Frozen inputs

Base repository commit: `de4c2a107186eeec260021c83740fa3a409a2290` (`HEAD=origin/main` at task start). The file hashes below pin the claims used; the review manifest records the candidate hash and exact worktree patch digest.

- `docs/full-normalization-ruling.md`: `323082eafa97b020b9c9b925abfe1af85a613449091459873466e913d05f7a7c`.
- Its scoped review `research/coord-20260922/bp1-normalizer-ruling-pilot/review-luna-max/review.md`: `091d8053fa3ed1c49a1871c4d68d6f784247246f64f1e9a435b91252d3b0393d`.
- G01 `result.md`: `8a578d3662dbe565e6b518dd9a050c758a1baa7850d40342d084d546302fc52d`.
- G01 fresh PASS review: `b14770c41b34182cb38ab5632723402be670bcfeac9d2542549c52ce20f06441`.
- F01 `result.md`: `8f8fcb85f7105f0f34fb9f7b59a7cc7ac68722e52fb36aba50edeca476e33c49`.
- F01 completion-control review: `2af5ae037e19cfd7490417f9d6176af9ce3cf3081588114ac11182c4ebbaa58d`.
- `docs/plane-boundary-and-fibers.md`: `4fc3e88112d05c9cdf11b7e5200691613541f8c5bbb6acf5697a91506565aa7d`.
- `research/coord-20260924/row8c-global-polar/proof.md`: `2ee548021d714f326f828a88a391e680373a3b9dcdb0478cc8604ed984ca02d2`.
- Its scoped review `review-luna-low.md`: `e8bd0c5e6a0d58ab2074c84e595974d08c5e62bc261722a79218ee4360856223`.
- `docs/agent/mathematical-contract.md`: `45efb4961604999e598643a489f5a5a3975209776f2b0badb5ae7e84cf2482fe`.

No CAS or numerical computation was used. All checks above are exact local-coordinate pullbacks, divisor orders, and generic-fibre degree counts. The independent review should recompute (4)–(7), the six recurrences, and the identity automorphism table against the frozen inputs.
