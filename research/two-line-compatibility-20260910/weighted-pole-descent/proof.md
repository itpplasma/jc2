# Weighted pole certificates and the (3,4) component-degree obstruction

Status: author derivation, independent review pending. No total-degree bound or rectangle theorem is assumed. The reusable result is a weighted initial-ideal criterion for polynomial descent; its verified application here excludes a polynomial Keller pair with y degrees (3,4). No arbitrary-degree JC2 consequence or novelty claim is made.

## A reusable polynomial-descent criterion

Let z_1,...,z_s be rational functions of x, with positive integer weights w_i. Suppose they satisfy finitely many polynomial relations whose coefficients are regular at every finite x. Each relation has weighted degree at most d_l, with a fixed highest weighted part G_l(z) in C[z]. Assume the common zero set of the G_l is only the origin. Then all z_i belong to C[x].

Proof. At a finite pole choose tau=max_i pole_order(z_i)/w_i>0. For each i attaining equality let b_i be its leading Laurent coefficient, and put b_i=0 for the other indices. At least one b_i is nonzero. Terms below weighted degree d_l have strictly smaller possible pole order than tau*d_l; coefficients regular at the point cannot increase pole order. Thus the highest Laurent coefficient of each relation gives G_l(b)=0. If tau*d_l is nonintegral, G_l(b)=0 automatically, because every potentially nonzero monomial would have that nonintegral pole order, impossible for a product of rational functions. This contradicts the assumed zero set. Therefore there are no finite poles, proving the claim.

One can replace the common-zero premise by explicit identities z_i^(N_i) in the ideal (G_l). Such certificates avoid any parameter localization and can be checked algebraically. The criterion does not assert that every proposed system has an origin-only weighted initial variety.

## Coefficient integration for y degrees (3,4)

Suppose P,Q are in C[x,y], deg_y P=3, deg_y Q=4, and [P,Q]=c !=0. If A,B are the respective leading coefficients, the highest bracket row is 4A'B-3AB'=0. Hence B^3/A^4 is a nonzero constant. Unique factorization and constant target scalings allow A=h^3,B=h^4 with nonzero polynomial h.

Set t=hy+k, choosing rational k to remove the t^2 coefficient of P. Thus P=t^3+ut+v with rational u,v. Write Q=t^4+a t^3+b t^2+c_1 t+d in C(x)[t]. Since the original bracket equals h times the bracket with x derivatives holding t fixed, coefficient comparison gives

    a in C,
    b=4u/3+beta,
    c_1=a u+4v/3+gamma,
    d=2u^2/9+2beta*u/3+a v+delta,

where beta,gamma,delta are complex constants. Direct substitution then gives

    [P,Q]/h
      = t*d_x(4uv/3+gamma*u+2beta*v)
        +(4v/3+gamma)v'-(4u^2/9+2beta*u/3)u'.       (1)

Consequently

    (u+3beta/2)(v+3gamma/4)=epsilon in C,            (2)
    h[(4v/3+gamma)v'-(4u^2/9+2beta*u/3)u']=c.       (3)

Every integration constant is retained.

## The weighted initial certificate forces polynomial descent

Let C(x)=P(x,0) and D(x)=Q(x,0)-a C(x)-delta; both are polynomials. Substituting t=k gives

    k^3+uk+v=C,
    -k^4/3+2u^2/9+(4C/3+gamma)k+beta*k^2+2beta*u/3=D.

Use weights wt(k)=1, wt(u)=2, wt(v)=3. Together with (2), these equations have highest parts proportional to

    f1=v+uk+k^3,
    f2=2u^2-3k^4,
    f3=uv.

Their common zero set is the origin. More explicitly, the exact rational identity

    3k^7=2k^3 f2-(2u-3k^2)(2u f1-2f3-k f2)         (4)

proves k^7 lies in their ideal. Since f2 gives 2u^2=3k^4 modulo the ideal, a power of u also lies in it. Since f1 gives v=-uk-k^3, a power of v does as well. Thus their radical is (k,u,v). The descent criterion proves k,u,v are all polynomials in x. This works uniformly for all polynomial C,D and all complex a,beta,gamma,delta,epsilon.

Equivalently, if k had pole order e, the second equation would force u to have order 2e with leading ratio u/k^2 equal to a number rho satisfying rho^2=3/2. The first equation would force v to have order 3e with nonzero leading coefficient proportional to -(1+rho). Then uv would uniquely dominate (2), contradiction. The weighted certificate packages this pole argument without case-specific pole bookkeeping.

## Final contradiction over C[x]

If epsilon !=0 in (2), both factors are nonzero constants, so u and v are constant and (3) is zero. If epsilon=0, the domain property gives one of two cases.

If u=-3beta/2, equation (3) becomes

    (4/3)h(v+3gamma/4)v'=c.

For nonconstant v this has degree deg h+2deg v-1>=1; for constant v it is zero. Both contradict c !=0.

If v=-3gamma/4, equation (3) becomes

    -(4/9)h u(u+3beta/2)u'=c.

For nonconstant u this has degree deg h+3deg u-1>=2; for constant u it is zero. Again both contradict c !=0. These cases also cover their intersection. Therefore no such (3,4) Keller pair exists.

## Exact uniform objective and remaining gap

The positive mechanism is: identify algebraic compatibility invariants, adjoin polynomial constant-coefficient equations, and prove their weighted highest ideal has radical equal to the variable maximal ideal. The resulting finite ideal certificate forces every rational normalization coefficient to descend to C[x]. Formula (4) is one explicit certificate for this input, not a certificate for the universal inverse representative r_d.

For other degree pairs, the missing premise is precisely an origin-only highest compatibility variety (or suitable replacements covering its nonzero components). Proper-power leading faces can produce nonzero components, so this premise cannot be assumed from formal Laurent solvability or from the successful (3,4) calculation. Even when polynomial descent is proved, a separate argument must still discharge the remaining polynomial differential equations.
