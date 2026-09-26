# Independent Luna audit: boundary gate and bottom Laurent obstruction

Reviewed frozen inputs copied beside this report. Declared base: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`; frozen patch SHA256: `20dc50ca65f73a548340d416bf49ab12c950d35777cbb39df269f0501e690478`. These are two separate mechanisms with separate conclusions.

## A. Native boundary-linear exclusion

VERDICT: PASS
REVIEWED SCOPE: For native `F,G in B2` with the stated Poisson bracket and `{F,G}=c != 0`, their restrictions to `L1={q=0,w=1}` cannot define an injective map of the parameter `r`; consequently no polynomial in the two restrictions can be a nonconstant affine-linear function of `r`. This excludes the specified 4A/4B families as native constant-bracket members when their displayed `lambda != 0`.
FIRST BAD BRIDGE: none.

EVIDENCE: Writing `D=1+x^2y`, direct differentiation of `Phi=(xD,D^2,2y+x^2y^2)` gives the three plane Jacobian minors `2q^2`, `2(2w-1)`, `4qr`, respectively, for coordinate pairs `(q,w),(q,r),(w,r)`. These are twice the three native brackets, with the required positive sign for `{w,r}`. The chain rule therefore gives `Jac(F o Phi,G o Phi)=2c`, a nonzero constant. On `x=0`, `Phi(0,y)=(0,1,2y)`, so injectivity of the native restriction pair would imply injectivity of the decoded polynomial map on that affine line. The exact v1 primary source, Theorem 1.1, printed page 1, assumes an algebraically closed characteristic-zero field, a polynomial plane map, nonzero constant Jacobian and injectivity on one line; it concludes polynomial automorphism. All hypotheses hold over `C`. Yet `Phi(1,0)=(1,1,0)=Phi(-1,-2)` with distinct inputs. This contradicts injectivity of the decoded map.

The affine-combination consequence is valid: if `A f(r)+B g(r)+d=ar+e` with `a != 0`, then equality of both components at two parameters would force those parameters equal. More generally the same argument applies to any polynomial `H(f,g)` equal to an affine function with nonzero slope. The 4A restriction is `lambda*r+(a+b)^2+C(1)`; 4B is `lambda*r+E(1)`, as the relation gives `r` free on `L1`. Thus the family applications follow for nonzero lambda. No descent from arbitrary plane mates is used: both decoded components start from the hypothesized native pair.

Hostile controls behave as stated. Setting lambda to zero removes the nonconstant-affine restriction and this proof says nothing. For `(x^2,y)`, the y-axis restriction is injective while the Jacobian is `2x`, so the constant-Jacobian premise fails. The nodal restriction `(r^2,r^3-r)` has a collision at `r=±1`; the asserted full native bracket computes to `(2w-1)(1+3q/2)`, equal to one on `L1` but not globally constant. It is therefore not a counterexample to the theorem.

REPLACEMENT ARGUMENT: none required.
CONDITIONAL SUFFIX THAT SURVIVES: The stated scope and both 4A/4B exclusions survive without any top-row or mate-degree argument.
UNNECESSARY DEPENDENCIES: Earlier W16 application and other boundary consumers are unnecessary to this adapter; only the cited Gwozdziewicz theorem is used.
NON-CLAIMS: No exclusion of every native B2 bracket pair, arbitrary plane mate, or terminal JC2 conclusion follows.
REOPENING CONDITION: A candidate in this family must change its `L1` restriction so that it is not nonconstant affine-linear; that only reopens search and is no existence claim.

## B. Bottom Laurent nonresonance

VERDICT: PASS
REVIEWED SCOPE: In `C[q,q^-1,w]`, if finite `F` has exact least q exponent `-2` with coefficient `H=lambda*w^3*(w-1)`, `lambda != 0`, then no finite Laurent `G` with coefficients in `C[w]` has `{F,G}=1` for `{F,G}=q^2(F_qG_w-F_wG_q)`. All higher q rows of `F` are arbitrary. This also excludes native B2 mates, whose localization coefficients are polynomial in `w`.
FIRST BAD BRIDGE: none.

EVIDENCE: If `n` is the least exponent of nonzero `G` and `g` its coefficient, the unique lowest bracket row for `n<1` is `q^(n-1)(-2Hg'-nH'g)`. At the simple root `w=1`, writing `g=(w-1)^k u` with `u(1) != 0` makes its first coefficient proportional to `2k+n`; hence `n=-2k`, an even nonpositive integer. Substitution into the row gives `(g/H^k)'=0` in `C(w)`, so `g=cH^k` with `c != 0`. Then `G-cF^k` has strictly larger minimum because `F^k` has minimum `-2k=n` and coefficient `H^k`; the bracket stays one because `{F,F^k}=0`. Each iterate is still a finite Laurent polynomial with coefficients in `C[w]`. Its minimum increases by at least one, so this terminates after finitely many steps at minimum at least one. This argument uses no maximum-support bound, and the maximum remains finite at every finite iteration.

If the resulting minimum is greater than one, every bracket exponent is positive: a pair of q-exponents `i,j` contributes exponent `i+j+1`. If it is one, the only possible constant row comes from the two least terms and is `-2Hg'-H'g`. Both `H` and `H'` are divisible by `w^2`, so this polynomial cannot equal one. Contradiction. The proof is in the stipulated polynomial coefficient ring; it makes no assertion for rational functions of `w`.

Controls: with a multiple root, `F=w^4/q^2=(w^2/q)^2` has an odd `-1` kernel exponent and the integer-power subtraction argument does not apply; this is correctly labeled a failure of the mechanism, not a counterexample to the claimed theorem. With `H=w`, the endpoint-divisibility obstruction disappears and direct differentiation gives `{w/q^2,-q}=1`. For the target cubic `H`, `G=-q/(lambda*w^2)` gives bracket one for the single-term `F=H/q^2`, but is outside `C[w][q,q^-1]`; it is not a counterexample. Nonzero lambda is essential to the stated exact leading coefficient and simple-root argument.

REPLACEMENT ARGUMENT: none required.
CONDITIONAL SUFFIX THAT SURVIVES: Every step after obtaining `g=cH^k` is valid, including finite termination despite possible growth in maximum exponent.
UNNECESSARY DEPENDENCIES: No source transfer, native normal form, top support bound, or external theorem is needed.
NON-CLAIMS: This does not exclude rational-in-w mates, nonnative plane mates, or every Poisson pair; it proves only the finite Laurent statement and its native consequence.
REOPENING CONDITION: A proposed mate must leave the finite polynomial-in-w coefficient ring or violate the exact least-row hypothesis; either change requires a distinct argument and does not itself establish existence.
