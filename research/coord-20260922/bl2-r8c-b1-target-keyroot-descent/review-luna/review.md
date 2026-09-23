# Independent Luna review: Proposition K7 and Lemma L0

## Card

- **Verdict:** `INDEPENDENT-PASS-WITH-SCOPE` for Proposition K7. Lemma L0 is valid as a conditional implication under its stated hypotheses; it supplies no general-h residual closure.
- **Scope:** Actual Keller pairs $F=(P,Q):\mathbb A^2_{f,u}\to\mathbb A^2$, with $J_{f,u}(P,Q)=\kappa\in\mathbb C^*$, realizing the original-plane NQ/TD contract for the $(N)$ leaf $(o,k,c)=(3,7,4)$. In particular, $v_N=4i-19j$ and $v_{E3}=i-5j$ are monomial on $\mathbb C[f,u]$, the stated twig pole relations hold, $L_0=\{f=0\}$ is not contracted, and TD(ii)-(iii) hold.
- **Excluded:** Every such realization with $h_N=7$, hence $(p_N,q_N)=(14,21)$.
- **Not excluded:** $h_N\ge8$, the $(N)$ leaf as a whole, arbitrary row-8c sources before production of this NQ contract, or JC2.
- **Chart scope:** The proof does not use $v_{E2}=-\deg_u$, Theorem OC, or any E2 chart identity. Its novelty over the reviewed marked-chart AM-stuck $(14,21)$ exclusion is exactly removal of that E2 identity, while retaining the NQ original-plane contract.
- **3D control:** No step transfers to `docs/control-normalization.md`: that control has no NQ twig, node valuation, or source line $L_0$ with these pole data. The argument therefore does not establish invertibility of the control.

## Frozen inputs

Review was reconstructed against base commit `f027aad84a5bc53a53dfd1b375ee56fa7d16e846` (also the commit containing the target proof); working-tree HEAD was the same. The proof-context node name supplied for K7 is not indexed in `docs/proof-graph.yaml`; the nearest indexed AM-stuck result is `C_20260923_ROW8C_AM_STUCK_14_21_EXCLUSION`. I read that context and its source/review as the hostile overlap, then read the exact NQ and TD proof/review cards and the Morrow control.

SHA-256 of decisive inputs:

- K7 `proof.md`: `ae62e9971bcca65ae60f515d4235374c965dae7d2309ed36e4940f5e31824a8e`
- NQ `proof.md`: `6c4090fad60d2cb85b88d5cfba6124fa2418cd8c5b9677294bafd7a1c08864df`
- NQ Opus review: `850b71d2797ed18b46c9ed40d3552b6614289a08fa3b81d80485d08ccd30b30b`
- TD `proof.md`: `6eacc80d91c561ad538b79f1e7cb69a8c6752be14658670bf2a4cb3d8b695a3f`
- TD Opus review: `1e0f01079841a3da2bcab9f01473f30fe1c6e1b64c23079f395c2cb38c8c1105`
- Existing K7 Opus review (comparison only): `f7b9baeaea90ecc5ab5b8d0e23fc864d5981723de10f46b3acbb54579e08416e`
- `docs/control-normalization.md`: `6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5`

## Independent reconstruction

Set $R=P^3-\lambda Q^2$, with $v_N(P)=-14$, $v_N(Q)=-21$, and $\lambda\ne0$. TD proportionality gives $v_N(R)>-42$. The $N$-weight of a Jacobian is the sum of input weights plus 15: differentiating lowers the $f$-weight by 4 and the $u$-weight by $-19$, for net shift $+15$.

TD's twig identities $z=2m$, $z'=3m$ and NQ's intersection formulas give
\[
7m_1+4m_2+m_3=4.
\]
The only nonnegative solutions are $(0,1,0)$ and $(0,0,4)$. The latter has $p_3=2,q_3=3$; NQ's line-degree bound forces both $P|_{L_0}$ and $Q|_{L_0}$ constant, contrary to quasi-finiteness on $L_0$. For $(0,1,0)$, $p_3=4,q_3=6$. If $P|_{L_0}$ had positive degree $d$, its $u^d$ term would imply $p_3\ge5d$, impossible; thus $P(0,u)=p_0$. The same bound for $Q$ gives degree at most one, and noncontraction forces $Q(0,u)=a+bu$ with $b\ne0$.

Next, $\operatorname{in}_N P=c m^2$ where $m$ has weight $-7$. Every weight-$-7$ monomial is $f^{3+19k}u^{1+4k}=f^3u(f^{19}u^4)^k$. If the largest $k$ appearing in $m$ is $K$, the square has a nonzero top-$k$ monomial whose $E3$-value is $-4-2K$. Since every monomial of $P$ has $E3$-value at least $-p_3=-4$, $K=0$. Hence $m=\gamma f^3u$, and $\operatorname{in}_N P=c f^6u^2$, $\operatorname{in}_N Q=c'f^9u^3$. Primitivity here follows from the E3 bound.

Let $\rho=v_N(R)$. The exact Keller identity is
\[
J(P,R)=-2\lambda\kappa Q,
\]
whose least $N$-weight is $-21$. If $\rho>-22$, all terms of $J(P,R)$ have weight greater than $-21$, impossible. If $\rho<-22$, the least part $J(\operatorname{in}_N P,\operatorname{in}_N R)$ must vanish. For any monomial,
\[
J(f^6u^2,f^iu^j)=(6j-2i)f^{i+5}u^{j+1}.
\]
Distinct exponent pairs map to distinct pairs, so the kernel consists exactly of monomials with $i=3j$. Thus $\operatorname{in}_N R$ is a scalar multiple of a power of $f^3u$, and $\rho$ is a multiple of 7. With $-42<\rho<-22$, this leaves $-28,-35$. At $\rho=-22$, comparison at weight $-21$ forces a nonzero $f^4u^2$ term in $\operatorname{in}_N R$. Therefore
\[
\rho\in\{-22,-28,-35\}.
\]

But $R(0,u)=p_0^3-\lambda(a+bu)^2$ has $u^2$-coefficient $-\lambda b^2\ne0$. Because $v_N$ is monomial on $\mathbb C[f,u]$, this surviving term forces $\rho\le v_N(u^2)=-38$. TD gives $\rho>-42$, hence $-42<\rho\le-38$. This interval contains none of $-22,-28,-35$, a contradiction. This proves K7. The source-line term and TD lower bound are both load-bearing; the level-2 target discrepancy calculation alone only recovers $\rho\le-22$, as the packet correctly says.

## Lemma L0 and exact window

Under its stated hypotheses for general $h=h_N\ge4$,
\[
-6h<\rho\le-19D<-5h.
\]
The first strict bound is TD; the second comes from the surviving $u^D$ term in $R(0,u)$. Since $19D>5h\ge h+15$, $\rho<-h-15$. The Jacobian $J(P,R)$ has least weight $-3h$, while the least possible weight in $J(\operatorname{in}P,\operatorname{in}R)$ is $\rho-2h+15<-3h$; it must vanish. The algebraic-dependence step is valid with the stated grading and primitivity condition: the algebraic closure of $\mathbb C[m^2]$ inside $\mathbb C[f,u]$ is a one-variable polynomial algebra stable under the nonzero-weight $\mathbb C^*$-grading. Its homogeneous generator $g$ satisfies $m=G(g)$; homogeneity forces $G$ to be a monomial. If $m$ is not a proper power this generator is $m$ up to scalar, so $\operatorname{in}R=r m^j$. No integer multiple of $h$ lies in $(-6h,-5h)$, contradiction. The two hypotheses are real restrictions: neither primitivity nor $19D>5h$ follows for general residual $h$, so L0 remains conditional exactly as labelled.

At $h=7$, $D=2$ gives $19D=38>35=5h$, and the E3 argument above proves primitivity. The direct K7 proof has the exact window
\[
-42<\rho\le-38,
\]
while the Jacobian permits only $\{-22,-28,-35\}$. There is no endpoint ambiguity.

## Hostile control and review comparison

The Morrow-shaped pair $P=c(f^3u)^2+p_0$, $Q=c'(f^3u)^3+a$, with $c^3=\lambda c'^2$, can realize a candidate $\rho=-28$ and the same leading forms. It is not a Keller pair: its Jacobian is zero, and both outputs are constant along $L_0$. It therefore fails precisely the Keller inputs that supply the Jacobian identity and nonzero $u^2$ term on $L_0$. This is a useful hostile control for the two load-bearing steps. The 3D normalization control likewise does not furnish the plane twig or $L_0$, so the proof has no dimension-free conclusion that would invert that map.

The Opus review independently lands on the same scoped pass and the same candidate/window calculation. My reconstruction verifies its main claims, including that the proof has no hidden E2 use. I found no mathematical defect or additional scope extension. No separate code oracle adds a behavioral check here: the contradiction is an exact argument for arbitrary polynomials, and a finite sample cannot independently certify its universal polynomial steps.
