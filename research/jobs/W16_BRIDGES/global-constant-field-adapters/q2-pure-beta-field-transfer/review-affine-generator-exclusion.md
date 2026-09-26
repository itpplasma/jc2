# Independent review: affine-generator exclusion

26 September 2026. Scope: audit of `pure-beta-affine-generator-exclusion.md`
and its actual-source bridge through `pure-beta-euler-frontier.md`. Outcome:
the stated affine field exclusion and q=2 source degree consequence are
mathematically consistent on the stated hypotheses. No source-wide chart
coverage or JC2 conclusion follows.

## Source bridge and membership strip

For one unchanged Keller pair in `x=u^(-n), y=u^(n+1)c-u`, the chart
Jacobian is `-n`, so the lifted Euler derivation is polynomial precisely
because the pulled-back output Jacobian is the nonzero constant `-n*kappa`.
Subtracting `tau*D0` gives a divergence-free source field and hence a
polynomial Hamiltonian `H` on C[x,y]. Its pullback has polynomial partial
derivatives in u,c. Since it is a finite Laurent polynomial in u, any
negative u-power would remain in its u-derivative; therefore `H` lies in
the actual intersection `I_n`.

For `deg_y H<2n`, grouping terms by residues `r mod n` pairs only `y^r`
with `y^(n+r)`. Cancellation of the negative c^0 powers uniquely pairs
`x^m y^(n+r)` with `-epsilon*x^(m-1)y^r`. The c^1 coefficient is
`n*(-1)^(n+r-1)u^(2n+r-nm)`, which is a forbidden negative power for
`m>=3`; distinct residues cannot cancel it. The remaining pairs are generated
by `y^r G`, `y^r Z`, and powers of y. This yields the complete strip
`H=f(y)+a(y)G+b(y)Z`, with degrees of a,b at most `deg_y(H)-n`.
In particular `deg_y U<=n` implies `deg_y H<=n+1`, so a,b are affine.

## Field audit

For `a(0)=0`, on y=0 the restricted field is
`(beta*x+f'(0))*d/dx`, with `beta+gamma=tau`. If beta is zero, neither
nonzero-weight polynomial eigenfunction can restrict nontrivially there;
both P,Q divisible by y would force their Jacobian to vanish on y=0. If beta
is nonzero, the line contains an equilibrium, whose triangular linearization
has diagonal beta,gamma. The eigenpair forces these to be the distinct
positive weights h,k. The weight `wt(x)=-n, wt(y)=1` then has a least part
for each finite polynomial. All terms outside V0 strictly raise weight by
the shifts listed in the candidate. The least part of the gamma eigenfunction
is `y*r(x*y^n)`; its equation is
`(n-1)(epsilon-z)r'-2r=0`, impossible by its highest-degree coefficient
`-((n-1)deg(r)+2)`. The argument handles arbitrary polynomial b,f and all
higher coefficients of a.

For nonzero constant a, the exact eliminant F has constant term `n*a^3`
and y^2 coefficient `-n*a*t^2`, regardless of b,f; hence degree at least
two. Its roots are nonzero and yield actual equilibria. The determinant
condition makes each root simple and gives `F | F'-2hk*a`; degree then
forces `hk=-n*t^2`, contradiction.

For affine a with nonzero constant and slope, the possible root r of a is
handled before dividing: if q(r)=0, y=r is invariant and its tangential
quadratic vector field has nonzero x^2 coefficient, so no nonzero
polynomial eigenfunction of nonzero weight can restrict there. Thus q(r)
is nonzero. The formula `F(r)=r*a1*q(r)^2` also excludes r as an F-root.
All F roots therefore give equilibria and are simple. Divisibility by
`F'-2hk*a*y` bounds degree by three; degree three would force derivative
identity and contradict the nonzero constant coefficient of F'. For n>=3,
the actual cubic low coefficient forces `a1^2=t^2`, then the quadratic
coefficient is nonzero; the quotient equations force negative hk. For n=2,
the text correctly avoids using the cubic coefficient: the quadratic stratum
forces `a1^2=18t^2/11`, `hk=-125t^2/22`, and the linear stratum forces
`a1^2=t^2/2`, `hk=-125t^2/24`; constants are excluded by nonzero f1.

For squarefree a of degree m>=2 with a(0)!=0, every zero r of a is simple
and nonzero. As above, q(r)=0 is excluded by the invariant-line quadratic
field. F(0)!=0 and F(r)!=0, so F roots are actual equilibria; determinant
forces squarefreeness and divisibility. The degree comparison yields
`deg F<=m+2`. When `3m<=n`, the exact low expansion has nonzero coefficient
`(n-m)*lc(a)^3` at degree 3m, contradicting `3m>m+2`. This extension
correctly excludes squarefree a only under that bound; repeated roots need
separate treatment.

## Verification and limits

The requested `check_pure_beta_affine.py` invocation did not run: this
worktree's `python3` has no SymPy (`ModuleNotFoundError`). Its code is a
symbolic identity/control checker, not an independent proof oracle. The
manual audit above finds no failed implication in the requested strata.

On the original source, the degree consequence is `deg_y U>=n+1`; combined
with the stated same-source common-leading-form identity it gives
`ell>=q_chart+2`. The separate pending source-delay-one and higher-delay
chart proofs and running packets remain untouched. The old rational first
integral is compatible with the result: it is rational, whereas the proof
obstructs the required polynomial gamma-eigenfunction; it does not assert
trivial rational constants.
