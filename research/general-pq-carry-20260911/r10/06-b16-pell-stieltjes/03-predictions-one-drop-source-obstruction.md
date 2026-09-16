# Source-preserving fallback: one active top drop at m0=0

Status: predictions before the next exact symbolic computation; no exclusion claimed yet.

## Pivot being tested
The local root identities retain arbitrary nonbranch multiplicities and an unknown Cbar logarithmic derivative. Before attempting a broad polynomial-Pell classification, test a directly source-preserving uniform coefficient obstruction. Work ONLY with the actual source b=xi^2,c=-3b,m0=0. The candidate subtheorem is emptiness for every d>=5 when q has exactly one nonzero lower monomial, in particular the potentially surviving weight-one case

    q=y^d+a*y^(d-1), a!=0.

This is not the terminal theorem; all multivariable supports must still be treated.

## Established identity to be independently checked
Since ord_0 q=d-1, the actual-source origin recurrence forces

    [y^j]A=-3^(j-1)*f_(j-1)*b, 2<=j<=2d-3,
    f_1=1,
    f_n=(n-1)/(2n-1)*sum_(i=1)^(n-1) f_i*f_(n-i)>0.

The rows of degree greater than 2d+1 are unaffected by b,c. Write the high expansion A=y^(2d)*F(a/y). They should force

    4x F F_x+(6-8d)F^2-3(1+x)^2 F+3(1+x)^4/8=0

to all high orders in question, with F(0)=lambda. Therefore [y^(2d-j)]A=K_j(d,lambda)*a^j for j<=5 (d>=5), where K_j=[x^j]F.

## Frozen tests/predictions
1. Derive K_1,...,K_5 symbolically with d=3theta^2, lambda=1/[4(2theta+1)], retaining theta=+-sqrt(d/3); verify each coefficient against direct expansion, including nonvanishing pivot denominators for d>=5.
2. Test whether the mandated strictly negative source coefficients at j=2d-3,2d-4,2d-5 contradict a sign of K_4, or the consecutive-coefficient invariant K_3*K_5/K_4^2. No sign has yet been computed, so these are alternative candidate mechanisms, not claimed facts.
3. The source-side ratio is f_(2d-4)*f_(2d-6)/f_(2d-5)^2. If a strict log-convexity inequality is needed, prove it rather than infer it from a finite table. If the comparison fails, record the exact failure and keep the full source leading coefficients in the next attempt.
4. All calculations remain necessary consequences of the actual-source equations; no relaxed polynomial is called a counterexample and no finite sample is promoted to all d.

Decision: PIVOT within the same m0=0 source-fibre target while retaining the cover route. A successful restricted lemma will be checkpointed and followed by the remaining-support attack, not called mission completion.
