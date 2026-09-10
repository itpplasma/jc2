# All-parameter tail compatibility: independent proof check

Status: author proof of a coprime-degree exclusion, independently checked here from the controller's proposed recurrence mechanism; no unrestricted JC2 claim. All nu_i below are arbitrary complex constants, nu_0=1.

## Finite zero block forces a polynomial power

Let n>=2, m>0, B(t)=1+sum_(j=2)^n b_j t^j in C[t], and h_k=[t^k]B^(m/n). Suppose h_(m+1)=...=h_(m+n-1)=0. The recurrence

    k h_k=sum_(j=2)^n ((m/n+1)j-k)b_j h_(k-j)

at k=m+n gives h_(m+n)=0: the j=n multiplier is zero, and every other index k-j lies in the assumed zero block (terms j>k can equivalently be omitted). There are now n consecutive zeros. At each subsequent k every h_(k-j) on the right is already zero, proving all h_k=0 for k>m. Hence H=B^(m/n) is polynomial of degree at most m, and H^n=B^m.

Write g=gcd(n,m), n=gn', m=gm'. Unique factorization implies every root multiplicity of B is divisible by n', so B=V^n' with V in C[t], V(0)=1, deg V<=g. The constant normalization is obtained by a complex scalar root; the coefficient of t in B is n' times that in V, so V has zero linear coefficient. In the coprime case g=1, V is constant and B=1. Thus a nonconstant depressed B cannot have the indicated zero block for coprime n,m.

This is a polynomial identity argument over a field. It is not a scheme-level factorization assertion over coefficient rings with nilpotents.

## Highest y degree retains all lower nu parameters

Let p_2(y),...,p_n(y) be complex polynomials and

    B_y(t)=1+sum_(j=2)^n p_j(y)t^j.

For alpha rational let h_l(alpha;p)=[t^l]B_y(t)^alpha; it is weighted homogeneous of weight l when p_j has weight j. Consider the full equations

    sum_(i=0)^(m+n-2) nu_i h_(m-i+k)((m-i)/n;p)
      + delta_(k,n-1)y = 0,     1<=k<=n-1.

Negative coefficient indices are interpreted as zero. Suppose some p_j is nonconstant and set

    tau=max_j deg_y(p_j)/j >0.

Zero polynomials may be omitted from the maximum. Set b_j equal to the leading coefficient of p_j if deg_y p_j=tau*j, and zero otherwise. At least one b_j is nonzero. The highest scaled y coefficient of h_l(alpha;p) is h_l(alpha;b), at degree tau*l, when that degree is integral; if it is not integral, the coefficient polynomial h_l(alpha;b) vanishes automatically, since every surviving monomial would have integral degree tau*l. Every lower-i summand has degree at most tau*(m-i+k), strictly less than tau*(m+k).

Moreover tau>=1/n. If m>1, then tau*(m+n-1)>1, so the prescribed y term is also strictly lower than the final highest degree. Extracting these highest coefficients from the full equations yields

    h_(m+1)(m/n;b)=...=h_(m+n-1)(m/n;b)=0.

For gcd(n,m)=1 the preceding lemma forces 1+sum b_j t^j=1, contradicting the choice of b_j. Thus every p_j must be constant. But then every summand in the final equation is constant and cannot cancel y. There are no polynomial solutions of the full all-nu tail system for n>=2, m>1 and gcd(n,m)=1. In particular this excludes n=3, m>3, 3 not dividing m, for all nu constants. The total-degree bounds on C and F are not needed for this exclusion.

The precise strict inequality is tau*(m+n-1)>1, which follows from m>1. No leading coefficient of a lower nu summand can attain the same degree as the nu_0 summand. This is why retaining all parameters does not defeat this highest-degree argument, although it defeats the earlier fixed weighted-cone factorization in (a,b).

## First obstruction for gcd greater than one

The zero-block lemma then yields only B=V^(n/g), deg V<=g and V'(0)=0. Nonconstant V exists as soon as g>=2. Exact control: n=4,m=6, B=(1+t^2)^2 and H=(1+t^2)^3. The coefficients h_7,h_8,h_9 and all later coefficients vanish, although B is nonconstant and depressed. Thus the claimed implication 'zero block forces B=1' is false without coprimality.

This control is a leading-face object, not a solution of the full equations with prescribed final y, and not a Keller counterexample. It isolates the first unresolved step: how the lower y-degree equations interact with the surviving common-power face when gcd(n,m)>1. The highest-face recurrence alone does not exclude that face or imply r_d nilpotence.

## Primary provenance and relationship to existing results

The general Laurent tail formulation comes from the system displayed in Section 1 of Ramírez–Valqui, arXiv:2506.05697v1, https://arxiv.org/html/2506.05697v1 (attributed there to Guccione–Guccione–Valqui). The recurrence, zero-block proof, and highest-y-degree argument above are derived here; no novelty priority is claimed. Coprime-degree Keller exclusions are classical, so this is a direct adapter-compatible derivation, not a new terminal theorem.
