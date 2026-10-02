VERDICT: INDEPENDENT-PASS-WITH-SCOPE

REVIEWED SCOPE:
Fresh audit of the frozen replacement-obstruction note for the single actual primitive r2s3g1 source. The results below establish a no-go for field-preserving polynomial replacements and for the listed low-generator constructions. They do not rule out field-changing nonlinear constructions or prove a terminal JC2 result.

FREEZE:
- Candidate: `research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-corner-obstruction-20261002/replacement-obstruction.md`
- Candidate SHA256: `d55866eedceb29cf117ffcad263c848d9b91a3512c6476bb338655eb2c43aa23`
- Base commit: `c1c29825dff433d08cee155457c924f756b33006`
- Three-proof-only patch SHA256: `1cf187443247f52f13942bcd0214bd34aafc8a61d2dbea7269640fe5361f0fbc`
- Freeze record: `/tmp/jc2-source-corner-review-freeze-20261002.json`
- All three candidate proof-file hashes and the cited committed graded-field, odd-remainder, edge-strip, contract, and target-coordinate inputs match the freeze record. HEAD equals the frozen base, and hashing the three proof paths reproduces the frozen patch digest.

FIRST INVALID BRIDGE: none in the reviewed scope.

EVIDENCE:

1. For any actual Keller pair, S intersect K equals R, without properness.
Let H=a0(P,Q)/b0(P,Q) lie in S, with coprime a0,b0 in C[r,s]. If b0 is nonconstant, choose an irreducible target factor g of b0 and an irreducible source factor h of g(P,Q). Since a0(P,Q)=b0(P,Q)H, h divides both a0(P,Q) and g(P,Q). Coprimality makes V(g,a0) finite (or empty). The irreducible source curve V(h) maps into this finite set, hence to one point (r0,s0). Thus h divides P-r0 and Q-s0. Differentiating these two h-multiples shows h divides J(P,Q), contradicting its nonzero constant value. This rules out every nonconstant denominator; it does not assume finite/proper map behavior or an inverse. Algebraic independence of P,Q ensures nonconstant target polynomials remain nonconstant after substitution.

2. Exact degree floor for every Keller pair contained in R.
The frozen graded-field input gives unique canonical monomials P^i Q^j U^k, i,k>=0, j=0,1, with distinct source leading monomials and degrees 2Di+3Dj+(D+2)k. This follows from the exact quadratic relation in Q and the distinct M,Z exponent pairs; equal total degrees do not cancel. For F=f(P,Q), G=g(P,Q), the chain rule and algebraic independence give J_(r,s)(f,g)=c/kappa as a nonzero constant.

If 0<deg F<2D, the canonical expansion leaves only F=alpha U+z, alpha!=0. The corresponding f(r,s)=alpha(s^2-beta^2 r^3-2 beta a r)+z has a critical point: take s=0 and a root of 3 beta^2 r^2+2 beta a=0. Then J(f,g) vanishes there for every g, contradicting its nonzero constant value. The same applies to G. Hence each degree is at least 2D.

If both degrees were below 3D, neither expansion could contain Q, so F,G belong to C[P,U]. Since J(P,U)=2kappa Q, their Jacobian is divisible by Q, which cannot divide a nonzero constant. At least one degree is >=3D. Therefore min degree >=2D, max degree >=3D, and sum >=5D, attained by P,Q. The argument applies to arbitrary f,g; no target-automorphism assumption is made.

Combining this with S intersect K=R, any polynomial Keller replacement of total degree below 5D has at least one component outside the original field K. This is a precise field-preserving no-go, not a prohibition on changing fields.

3. No polynomial mate can retain top M.
For any T0 with degree D and top c0 M, suppose J(T0,T) is a nonzero constant. If n=deg T, then D+n-2>0, so J(M,T_top)=0. Termwise, the kernel of J(M,-) in C[x,y] is C[M], because gcd(p,q)=1. Thus T_top=c1 M^j and n=jD. Subtracting (c1/c0^j)T0^j preserves the Jacobian and lowers degree. Repeating finitely reaches a constant, whose Jacobian vanishes, or a nonconstant of degree <D, whose nonzero top cannot lie in C[M]. Both contradict the constant Jacobian. This covers W and every W+H with deg H<D, even when the other output is allowed to change the target field.

4. All ten pairs among W,A,B,Z3,Z5 have nonconstant leading Jacobian.
The reviewed odd and edge results for every surviving source give D>=7, 4D/5<t=deg A<D, and top forms, up to nonzero scalars, M, F, F^2/M, F^3/M^2, F^5/M^4, where F=A_top. Since 0<deg F<D, J(M,F)!=0 by the same kernel calculation. The exponent vectors are (1,0),(0,1),(-1,2),(-2,3),(-4,5); the ten pair determinants are respectively 1,2,3,5,1,2,4,1,3,2, all nonzero. Hence each pair's top Jacobian is nonzero and has degree deg H1+deg H2-2.

The degree bounds are D, t, 2t-D, 3t-2D, 5t-4D. They strictly descend because t<D. In particular deg Z3=3t-2D>2D/5>=14/5, so its integer degree is at least 3; Z5 is a nonconstant polynomial and has degree at least 1. Every pair sum exceeds 2, including a hypothetical degree-one Z5 paired with the smallest other generator. Thus every pairwise Jacobian is a nonunit.

For any two-generator subring C[H1,H2], the chain rule factors the Jacobian of any two polynomial outputs through J(H1,H2). That nonunit cannot divide a nonzero constant, so no Keller replacement has both outputs in any such subring.

5. Affine combinations and remaining constructions.
For two affine combinations of the five generators with nonzero Jacobian, the coefficient rows have rank two. Invertible constant row operations put them in echelon form relative to the strictly descending degree columns. Their highest generators are distinct with nonzero coefficients. Their leading Jacobian is consequently one of the nonzero pairwise leading Jacobians above, of positive degree, contradicting a constant Jacobian. Row operations only rescale the Jacobian by a nonzero constant.

The two-generator result means any successful pair within the five-generator ring must collectively use at least three generators. The affine result means at least one output must be nonlinear in them. This does not show that any specific three-generator nonlinear construction exists or must use a particular monomial.

CONDITIONAL SUFFIX THAT SURVIVES:
All stated field-preserving and listed polynomial-construction obstructions hold for the frozen source. A lower-degree field-changing construction remains possible in principle, but it needs an independent argument transporting noninverse behavior to its new field. The source pair x,y illustrates why constant Jacobian and smaller degree alone do not provide that transport.

NON-CLAIMS:
No properness or finiteness of the original map is used in S intersect K=R. No Jung theorem, author quartic shortcut, inverse theorem, aggregate extension-degree bound, general r/s/g result, or terminal JC2 claim is used or proved. Nonlinear outputs from three or more generators and source polynomials outside the displayed list remain open.

REOPENING CONDITION:
A candidate replacement must either preserve K, in which case the 5D degree floor applies, or provide a concrete field-changing construction with a separate proof that noninverse behavior survives. Within the five-generator ring, it must use at least three generators collectively and include a nonlinear output.
