VERDICT: PASS

REVIEWED SCOPE:
Fresh independent audit of the edge-strip theorem for the frozen actual primitive r2s3g1 Keller source. The review checks the formal support bounds, all retained forcing terms, whole-edge coefficient extraction, and the stated low-degree consequences. It does not establish a terminal JC2 result or any claim for the 2:3 family beyond this source constraint.

FREEZE:
- Candidate: `research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-constraints-20261002/edge-strip-theorem.md`
- Candidate SHA256: `8109f93be5ccc9db1f34f92e87d08f07427a3fb4f62e935d1bd3a9c47fe71252`
- Base commit: `932c0e15b25f415432a18b251224edeb23412ba3`
- Restricted two-path staged patch SHA256: `a2f49cfad2b181472e4d013bde185b8426c7206f0a03fb2650c9fe8fcc9e6441`
- Freeze record: `/tmp/jc2-source-constraints-addendum-freeze.json`
- Candidate and adapter hashes match that record. The endpoint input has SHA256 `c82ace48aeeb4fd3ce4ed8d0858eb808e05023a81679b44c06392ca8ac22e332`; its cited two-infinity-gap input has SHA256 `ef3e8842dc56f4fa86f1ac02497413e3a9dc2093ff262fba4bf76d1a6f52e522`.
- The full current staged patch contains unrelated paths; hashing only the two frozen proof paths reproduces the frozen digest above.

FIRST BAD BRIDGE: none in the reviewed scope.

EVIDENCE:

1. Coordinate support and forcing.
In the original common formal carrier, `rho=M(1+XY C[[X,Y]])`, while W is its nonnegative-source-exponent polynomial part and `epsilon=rho-W` lies in `(X,Y)C[[X,Y]]`. Thus epsilon has x- and y-degrees at most zero, with infinite tails allowed in either other variable. The strict support of W gives coordinate degrees `(p,q)` and edge coefficients `[x^p]W=y^q`, `[y^q]W=x^p`. For A, the actual source rectangle and absence of the M corner give `deg_x A<=p`, `deg_y A<=q`, `deg A_p<=q-1`, and `deg A^q<=p-1`.

The reciprocal and gap supports give coordinate degrees `(-p,-q)` for `rho^-1` and `(1-2p,1-2q)` for delta. Hence r=a/rho-delta has degrees at most `(-p,-q)`, B0 has degrees at most `(p,q)`, and B0*r and r^2 have degrees at most `(0,0)` and `(-2p,-2q)`. Also `W/rho-1=-epsilon/rho`, so `A(W/rho-1)` has degrees at most `(0,0)`; `AW delta` has degrees at most `(1,1)`. Epsilon^6 has degrees at most `(0,0)`. These bounds preserve every a- and delta-forcing term in (3). Since p>=3 and q>=2, none reaches either target edge. The estimates are support-wise and remain valid with infinite tails; no substitution into a mixed valuation or branch is made.

2. Formal extraction of the complete x-edge.
In `A=2W epsilon+epsilon^2`, epsilon^2 has x-degree at most zero. For the product W epsilon to have x-exponent p, W must contribute its unique x^p term y^q and epsilon must contribute x-exponent zero. In the injective carrier this coefficient is a formal series in Y, and therefore

    [x^0]epsilon=A_p(y)/(2y^q).

This equality is valid with the infinite y-tail: the right side belongs to `Y C[[Y]]` because `deg A_p<=q-1`. For the first term of Z5, a sum of five nonpositive x-exponents from epsilon can be zero only when each is zero. Thus

    [x^p]Z5=(3 beta^2/16)y^q([x^0]epsilon)^5
            =(3 beta^2/512) A_p(y)^5/y^(4q).

All other terms have x-degree strictly below p by the bounds above. Z5 is an actual polynomial, so its x^p coefficient is in C[y]. Equality in the formal Laurent coefficient ring then implies `y^(4q)|A_p^5` in C[y]. This argument also covers A_p=0 without dividing by it. Interchanging x,p with y,q gives the symmetric identity and `x^(4p)| (A^q)^5`.

UFD valuations yield `y^ceil(4q/5)|A_p` and `x^ceil(4p/5)|A^q`, including zero coefficients. For q=2,3,4 the exponent is q and `deg A_p<=q-1`, so A_p=0 and `deg_x A<=p-1`. For p=3,4 the symmetric argument gives A^q=0 and `deg_y A<=q-1`.

3. Small-degree exclusions.
For D=5, the only admissible coprime pair is (p,q)=(3,2). Both edge coefficients vanish, so A lies in the 2-by-1 lower rectangle and `deg A<=3`. The independently frozen odd-remainder result applies to these same source hypotheses and gives `deg A>2D/3=10/3`, hence `deg A>=4`, a contradiction. For D=6 there is no admissible p>q>=2 coprime pair. Thus every source remaining after the reviewed D>=7 fifth-remainder bound has D>=7 and `deg A>4D/5`. Among p<5, the only further admissible pair is (4,3); both edges vanish and `deg A<=(p-1)+(q-1)=5<28/5`, contradicting the odd-remainder bound. Therefore any surviving source in this combined scope has p>=5.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES:
The full-edge divisibilities, strip vanishings, D=5 exclusion, and p=4,q=3 exclusion follow under the frozen actual-source hypotheses. The remaining p>=5, D>=7 family stays open.

NON-CLAIMS:
No strict two-coordinate hypothesis on A is assumed; only its closed rectangle and missing M corner are used. No terminal claim for the 2:3 family, invariant line, degree-decreasing transformation, or general r,s,g endpoint follows. The formal support argument is not transferred to the henselian extensions in the gap adapter.

REOPENING CONDITION:
To narrow the remaining family, use further actual lower-coefficient source identities or a separate lawful reduction. Do not infer whole-edge support after transfer to a mixed henselian branch without a new support theorem.
