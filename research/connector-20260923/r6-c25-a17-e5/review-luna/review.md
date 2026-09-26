# Independent review: marked special-end exclusion for (4,10), a2=17, e=5

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** I find no invalid bridge in the frozen proof blob `eef6a5fb140b98b56dd96b062d3d5cf2c6e8c6a6` (proof SHA-256 `f1f80297377142b9e5209e6eae42f9fe5dbd1828cdc18d13cf56e8bc67063aa6`). Its marked-cover contradiction is valid under the literal actual-source marked-cap contract. The reviewed actual-source entrance and cable-frame dependencies apply to the ((4,10)), (I=1), special (j=3) source. The conclusion excludes this exact source cell; it is not an obstruction to arbitrary abstract actions or to other R6 cells.

## Independent reconstruction

For (m=2,(r,s)=(2,5),a=17), I recompute

\[
c_{\infty}=2(1)(4)+(1)(16)=24,\qquad B=ma-c_{\infty}=34-24=10.
\]

Thus at (e=5), (g=\gcd(e,B)=5), (N=1), (A=2), and the cap meridian relation is (h_*=2m_M-\lambda). This uses the marked cap meridian $lambda$, not the missing normal meridian. The actual (j=3) two-pair cable is (C_{2,17}(T(2,5))), as (a=2\cdot2\cdot5-j=17). The literal special-end source admission is supported by the independently reviewed (I=1) producer (SP1/SP3 at every degree frame) and the reviewed CAP-SI / Bridge-B reductions; (m'=2) and odd (j=3) satisfy the two-pair cap condition. Those inputs give the needed smooth (Y), unique residue-one missing prime (M\simeq\mathbb A^1), normal index (e), source boundary (S^3), and actual cable end. The end-level identification (j=3,a_2=17) is independently recorded in the reviewed ((4,10)) source analysis.

The meridian of the cable has one 5-cycle and five fixed sheets. On the distinguished connected cable lift (C_*), its five-cycle is the missing orbit. Since (B=10\equiv0\pmod5), the cable fibre acts trivially there, so its regular-fibre degree is (N=1). The remaining (k\) boundary orbits in that cable lift each have degree one, with (0\le k\le5), and the total degree of the lift is (5+k). The stated orbifold Euler equation gives

\[
4b+2(t-1)+v=5-k.
\]

After the missing filling there are (v+1) genuine order-two cones. For an orientable Seifert piece with (t>0) torus boundaries, embedded in (S^3), the homology rank is (t) and its first homology is torsion-free. The Seifert abelianization has rank (2b+t), so (b=0); two order-two cone relations create 2-torsion, so (v+1\le1), hence (v=0). Substitution leaves exactly ((k,t)=(1,3),(3,2),(5,1)).

The companion slope computation checks directly. With (h_C=17m_0+2\ell_0), (h_0=10m_0+\ell_0), and (d=9m_0+\ell_0), the determinant of ((d,h_C)) is one and

\[
m_0=2d-h_C,\qquad h_0=3d-h_C.
\]

This is the load-bearing factor three: on the boundary orbit where (h_C) is trivial, (h_0) acts as (d^3). If the (d)-orbit has length (L_i), then (q_i=\gcd(L_i,3)\in\{1,3\}) cycles of (h_0) each have length (n_i=L_i/q_i). Centrality of (h_0) in the torus-knot group makes that fibre-cycle length the same throughout the connected companion cover. Its (r_i) other boundary orbits match the purely retained cable leaves; each such leaf is an unbranched connected cover of the filled companion solid torus and has degree (n_i). Thus its full degree is (D_i=L_i+r_i n_i=n_i(q_i+r_i)). This counts all leaves and does not discard their sheets.

The incidence argument is consistent: after meridional filling, every cable component except (C_*) is an unbranched connected cover of the companion solid torus, hence a solid torus with one outer boundary and therefore a leaf. Cutting the filled source (S^3) along the lifted splice tori has a tree incidence graph; every companion component has one edge to (C_*). Filling its purely retained leaf boundaries produces (Q_i\subset S^3) with one torus boundary. Its orbifold base is genus zero and has at most one cone of either order 2 or 5, by the same torsion-free homology restriction. Its orbifold Euler characteristic is (1-a_2/2-4a_5/5). The companion cover has total degree (D_i=n_i(q_i+r_i)), but fibre degree (n_i), so its orbifold-base covering degree is (D_i/n_i=q_i+r_i). Attaching each of its (r_i) retained leaves fills an ordinary base disk. Therefore

\[
1-a_2/2-4a_5/5=-3D_i/(10n_i)+r_i=-3(q_i+r_i)/10+r_i,
\]

which is exactly (7r_i=10+3q_i-5a_2-8a_5). This correction to the displayed degree factor leaves the verdict and the resulting record exhaustion unchanged.

For (q=1), this forces (r=0,(a_2,a_5)=(1,1)), (D=L=n\le10). The central fibre is a full (D)-cycle. In the torus-knot group $<x,y\mid x^2=y^5=h_0>)$, both (x) and (y) commute with that cycle and so are powers of it. Existence of its square and fifth root forces $gcd(D,10)=1$; together with (3\nmid L), the only values through 10 are (D=L=1,7).

For (q=3), the equation forces (r=2,(a_2,a_5)=(1,0)); (L=3n,D=5n\le10), so (n=1) or 2. At (n=2), (h_0) has five 2-cycles on the full degree-10 companion cover. Such a permutation cannot be a square: each square-root cycle producing 2-cycles contributes them in pairs. Thus the only remaining (q=3) record is (L=3,D=5). These are necessary records; keeping the (D=L=7) record even if additional peripheral data rejects it only enlarges the candidate set.

Finally, the source star gives $\sum_i L_i=5+k$, $\sum_i D_i=10$, and exactly (t) companions. For (k=5,t=1), (D_1=10) is unavailable. For (k=3,t=2), only (5+5=10) is possible, but then (L_1+L_2=3+3=6\ne8). For (k=1,t=3), three odd (D_i)'s cannot sum to ten. This exhausts all cases and proves the marked-cover exclusion.

## Scope and evidence boundary

The argument is an actual-source exclusion because its cap, source sphere, retained tubes, and companion/cable fillings all come from the same Keller source under the reviewed cap contract. Its homology and star restrictions use that embedded (S^3) source. The arithmetic can also be read as an obstruction to abstract marked covers satisfying this entire package, but an abstract action that lacks the embedded source package is not excluded by this proof. Conversely, the prior finite-group controls for other ((4,10)) levels or low-degree parameter ranges do not realize or defeat this ((\mu,e)=(10,5)) actual source.

The proof names `check_c25_e5.py` and a separate finite-group oracle, but neither checker is present in the current target directory/checkout. I therefore do not certify those computational statements or their provenance. This is not load-bearing for the displayed symbolic exhaustion, which I reconstructed directly. The cited geometric source/cap dependencies are separately reviewed at their recorded scopes; this review does not upgrade their broader claims.

**Exact scope:** actual plane Keller sources with complete irreducible A1-normalized nonproper divisor of degree frame ((4,10)), intrinsic (I=1), special end (j=3) (equivalently the stated (a_2=17) cable), and (e=5,\mu=10), under the literal smooth one-prime residue-one marked-cap contract. No conclusion follows for other ((4,10)) ends, (e), (I\ge2), reducible support, other R6 cells, or unrestricted JC2.
