# Independent check: norm valuation in the finite normalizer

A separate Luna check independently derived
\[
[L:K]=\sum_{C\mid\Gamma}\epsilon_C\delta_C,
\qquad
\operatorname{ord}_{\Gamma}N_{L/K}(z)
 =\sum_{C\mid\Gamma}\delta_C\operatorname{ord}_C(z).
\]
The DVR ideal factorization \(\mathfrak m\mathcal O_L=\prod_C\mathfrak p_C^{\epsilon_C}\)
gives the degree sum. The principal fractional ideal
\((z)\mathcal O_L=\prod_C\mathfrak p_C^{\operatorname{ord}_C(z)}\), after ideal
norm, gives the norm valuation weighted by residue degrees only.

For each \(M_i\), \((\epsilon,\delta,a)=(3,1,1)\) contributes three to the
generic degree and one to the signed norm valuation. As an exact check, take
\(K=\mathbb C(t)\), \(L=\mathbb C(s)\), \(t=s^3\), \(z=s\). Then
\((\epsilon,\delta,\operatorname{ord}_Cz)=(3,1,1)\) and \(N(s)=t\), so
\(\operatorname{ord}_tN(s)=1\), not three.

This check covers only the degree/norm convention; it does not review the
source-chart adapter or the continuation's full scope.
