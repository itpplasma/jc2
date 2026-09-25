# Independent Luna Low audit: two-boundary jet coupling

## Verdict

**Pass for the stated scoped countermodel.** The same elements (P,Q\in I=\mathbb C[Y,Z,B]/(Y^2B-Z(Z-1))) have bracket-one first jets on both (L_0) and (L_1), and their source substitutions have the asserted diagonal terminal leading data. This defeats an obstruction based only on incompatibility of those two boundary 1-jets and those leading coefficients.

No gap found in that scoped claim. It is not evidence of a global Keller pair, an admitted source chart, a source/cover field identification, or a JC2 conclusion. Higher normal jets and the remaining same-array Jacobian/power rows are not established.

## Algebra audit

The presentation and embedding are consistent: (Z=XY^2, B=X(Z-1)) give (Y^2B=Z(Z-1)). The source map is injective on the presented ring as stated by the exact-intersection source; its defining irreducible hypersurface relation is the only relation. (L_0=(Y,Z)=(0,0)) has (B=-X) on source points. (L_1=(Y,Z-1)=(0,1)) has no source points with (Y=0), since (Z=XY^2=0) there; it is correctly retained as a normalizer boundary only.

For (d\ge4) even and coprime (h,k\ge2), (m=dh/2,n=dk/2) are integers at least 4. Put (f=mT^{m-1}+1), (g=nT^{n-1}+\tau), with \(\tau\) transcendental over \(\mathbb Q\). Any root of (f) is algebraic over \(\mathbb Q\); at it (nT^{n-1}\) is algebraic, so it cannot equal \(-\tau\). Thus (f,g) have no common root and are coprime over \(\mathbb C[T]\). Extended Euclid gives (Ug-fV=1). Standard degree control for a Bezout pair gives \(\deg U\le\deg f-1=m-2\) and \(\deg V\le\deg g-1=n-2\) (zero polynomials are harmless).

Substitution gives (B^m=X^m(XY^2-1)^m), whose unique top (Y)-degree term is (X^{2m}Y^{2m}); all other terms have lower (Y)-degree. The other P terms have source (Y)-degree at most (1+2(m-2)=2m-3), since (Z=XY^2), and (B) has degree 2 in (Y). Likewise the other Q terms have degree at most (2n-3). Consequently \(\deg_Y P=2m=dh\), \(\deg_Y Q=2n=dk\); terminal coefficients are (X^{dh}=(X^d)^h), (X^{dk}=(X^d)^k), as claimed. In particular ρ=X^d and (R=d), with (G=\gcd(d,R)=d\ge4).

## Boundary jets and signs

At either (Y=0,Z=\epsilon\), \(\epsilon\in\{0,1\}\), the relation's Z derivative is \(-(2Z-1)\ne0\). Thus ((Y,B)) are smooth local coordinates along the line. Implicit differentiation at fixed B yields \((2YB-(2Z-1)Z_Y)=0\), hence (Z_Y=0) there. The source bracket from \(\{X,Y\}=1\) gives \(\{Y,B\}=1-2Z\) (also recorded in the exact q=2 Poisson adapter); its line values are (+1) at (L_0), (-1) at (L_1).

With (P=B^m+B+Y(1-2Z)U(B)), (Q=B^n+\tau B+Y(1-2Z)V(B)), restrictions are (P_B=f(B)), (Q_B=g(B)), (P_Y=(1-2\epsilon)U(B)), (Q_Y=(1-2\epsilon)V(B)). Because the surface Poisson bivector in coordinates ((Y,B)) is \((1-2Z)\,\partial_Y\wedge\partial_B\),

\[
\{P,Q\}|_{L_\epsilon}=(1-2\epsilon)(P_YQ_B-P_BQ_Y)
=(1-2\epsilon)^2(Ug-fV)=1.
\]

This checks the determinant orientation and both signs; the transverse factor flips with the Poisson coefficient, so the same (U,V) work on both lines.

## Frozen evidence and replay

Base commit exists: `6e4f0fe925b8df5bccea5e9601a4ccfc3a7354af`. Candidate patch SHA-256 matches freeze: `6b39cf99a03a23c212f1528306d5ab6d47a6ab11fd06c694fc6f8cf577453250`. Result SHA-256 matches freeze: `c855c5607c68f113e6c13ef81324aef9bdd9d7fd66e8d95e55450c4a6b1eaa95`. All six frozen input-file hashes were recomputed and matched. `git apply --check --reverse candidate.patch` succeeds against the present worktree, confirming the frozen addition is present and exactly reversible. No candidate, freeze, queue, graph, status, or push operation was made.

The working tree contains unrelated pre-existing modifications and untracked files; this review was written only in its adjacent directory.
