# Independent Luna Max review: branch-separated symbolic containment

Reviewed against main@e2f41c3b3e21fd802948df3ab54e7889878e68c6.

Status: INDEPENDENT-PASS-WITH-SCOPE.

The height-one valuation proof is correct. If G has zero order at no
missing prime, then C_G=div(G) and
I_n(FG)=G^n I_n(F), hence I_n(FG) is contained in (F^n,G^n).
The branch-kernel argument correctly uses primeness of R/M and excludes the
point-image case. The analytic/algebraic base-change caveat remains explicit.

Note SHA256:
829be621a8e13bbff10fa9bf27bf487e842813dd2ba018e66a3400d1af7e9eb3

First unsupported bridge: converting this automatic local equality into a
global section/transition obstruction or a JC2 conclusion. Applying it also
remains conditional on the single-missing-germ theorem and the normal or
reflexive analytic base-change identification.
