# Exclusion of the fixed two-line degree-(6,9) prototype

Consider complex polynomials

P=x^4y^2+terms of degrees1,...,5,
Q=x^6y^3+terms of degrees1,...,8,

with zero constants and [P,Q]=1. The packet excludes this fixed prototype using exact algebraic reductions and the included positive-weight lemma. It does not claim a general Jacobian-conjecture result or an ordinary-ideal unit certificate in all64 original coefficients.

The standalone command is:

    sage -python replay.py

The default replay is read-only; `--output-dir PATH` optionally exports fresh reconstruction/results. It reconstructs all87 original Jacobian coefficient equations directly from monomial brackets, then checks51 rational-constant pivots, three variable-power implications, ten squarefree-product implications and one invertible row operation. No branches of a product are discarded. The purely algebraic implications are zero-set/radical statements when powers are removed, not assertions that the underlying ideals are unchanged.

The geometric input is isolated in `geometric-premise.md`, copied from sections1–2 of the positive-weight argument. Root reports independent review main4317336. The replay verifies the actual full-polynomial leading forms for weights(1,2):

Ptop=H², Qtop=H³, H=y(x²+c*y), c=q44/3.

For c≠0, H is squarefree and primitive. The lemma supplies a polynomial S of weight3 with [S,H]=lambda*H, lambda≠0. Write S=Axy+Bx³. Comparing coefficients gives B=0, lambda=−A, and3c*lambda=0, a contradiction. Thus every Keller point has q44=0.

The translations x↦x−q53/6 and y↦y−q62/3 kill the indicated Q coefficients q53 and q62 and leave q44 unchanged; their coefficient identities are checked exactly. Subtracting the new target constants restores zero constants without changing the Jacobian or leading forms. Consequently every hypothetical Keller orbit meets the normalized slice q44=q53=q62=0. This is an orbit-coverage argument for the last two parameters, not a nilpotence assertion about their original values. Every translated representative is again in the original polynomial family, so all previously proved compatibility conditions apply to it.

In that slice, exact powers first give q34=q24=0. If g_ij denotes the current equation indexed by the original source monomial x^i y^j, the invertible row operation

    3*g_04+(q43/7)*g_24=q33³

then gives q33=0. A remaining square gives q23=q43²/3. Seven parameters and eight equations remain. The final literal rows are in `final-rows.json`; their exact unit identity is

    1=(q52/6)*g_11−(q52²/27)*g_22−g_00.

The replay checks this identity directly, closing the normalized slice and hence, by the separately stated coverage, the fixed prototype. `final-PQ.json` contains the resulting full P,Q, with collections using K=x²y and L=K+(q52/3)x+(q43/3)y. These are expressions on the contradictory normalized slice, retained for structural inspection.

`certificate.json` is the replay data. `replay-result.json` and `replay.log` record the successful run. `sha256.json` freezes the packet. No Gröbner basis is needed for this replay.
