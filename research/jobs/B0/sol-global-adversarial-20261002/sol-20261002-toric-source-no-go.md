# Actual-source obstruction to every nontrivial symplectic unimodular monomial chart

Exact source-wide no-go. Independently discovered/reconstructed by lead and its distinct Sol review worker from the frozen q1 reparametrization candidate. No hypothetical non-Keller polynomial map is used as a source. No claim about arbitrary Cremona transformations is made.

Base 71ee03fef92c6170a1cfb046ac8cf2dbf0798586. Full tracked HEAD patch SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 (empty). Exact preceding candidate sol-20261002-q1-reparam.md SHA256 d438baac76c561435421e5f453b222a594c65a05afe807ffc9f79220e3c1700e. Reviewed actual q1 adapter SHA256 6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4 supplies the question and high-root selector; the theorem below needs only the actual Keller hypothesis.

## Universal theorem

Let P,Q in C[x,y] have J(P,Q)=kappa nonzero. Let alpha,eta be arbitrary constants. Consider an integral monomial birational chart

    x-alpha=u^a v^b, y-eta=u^c v^d,
    ad-bc=+/-1.

If BOTH transported outputs P*,Q* belong to C[u,v], then every entry a,b,c,d is nonnegative. If in addition the transported pair is Keller with constant nonzero Jacobian, the source chart is only identity or coordinate permutation (up to the displayed translations).

Proof: expand the COMPLETE source P,Q in Taylor monomials around (alpha,eta). Nonzero source Jacobian there implies the coefficient vectors of the two linear monomials x-alpha and y-eta are independent. In particular each vector is nonzero. Under the chart their exponents are respectively (a,b),(c,d). The unimodular exponent map is injective on every source monomial; no other Taylor monomial can cancel either image. If either row has a negative entry, at least one transported output has that negative-exponent monomial and is not polynomial. Thus all four entries must be nonnegative.

The source chart Jacobian is (ad-bc)u^(a+c-1)v^(b+d-1), and J(P*,Q*)=kappa times this exact expression. A constant nonzero transformed Jacobian requires a+c=b+d=1. For nonnegative integer entries, the two columns are coordinate unit vectors; nonzero determinant forces identity or permutation. This proves the full source-wide statement without degree, root or formal cutoff.

## Application to the q1 high-root proposal

The reviewed actual edge row proves some root alpha of A has multiplicity k_alpha>g. The chart x=alpha+u^2v,y=u^-1 has determinant one, and its two top-y edges indeed acquire positive u orders. Nevertheless the theorem forces failure of simultaneous polynomial extension. More concretely its EXT condition 2i-j>=0 forces P(alpha,y),Q(alpha,y) constant, making both y-derivatives divisible by x-alpha and contradicting kappa. At least one actual lower coefficient therefore necessarily supplies a negative u power. The root selector is valid; the attempted toric repair is universally unavailable.

The transformed-RNS ceiling and lack of a decreasing measure in the prior candidate remain separate issues, but are downstream of this decisive polynomiality obstruction for every monomial pole chart. A projective linear source change preserving constant affine area is affine (its Jacobian otherwise has a cube of a linear denominator), so it offers no non-affine projective-linear escape either. This observation does not classify general birational symplectic transformations.

The only surviving legal candidates are polynomial source automorphisms beyond toric permutations, or genuinely nonmonomial birational mechanisms whose BOTH output extension and target noninverse/inverse compositions are proved. The current no-go excludes the proposed universal monomial reparametrization mechanism, not the complete B0 source route or JC2.
