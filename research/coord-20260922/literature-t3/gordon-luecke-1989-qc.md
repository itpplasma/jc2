# Quote check: Gordon-Luecke 1989

Status: QUOTED-CHECKED (primary source), 23 September 2026. Coordinator read.

Source: C. McA. Gordon and J. Luecke, "Knots are determined by their complements",
J. Amer. Math. Soc. 2 (1989), no. 2, 371-415, DOI 10.1090/S0894-0347-1989-0965210-7.
The local copy, `literature/gordon-luecke-1989-knots-complements.pdf`, is git-ignored and was supplied by the user.

Verbatim, printed p. 371:
- "Theorem 2. Nontrivial Dehn surgery on a nontrivial knot never yields S3."
- "Theorem 3. If a 3-manifold obtained by Dehn surgery on a nontrivial knot is reducible then it has
  a lens space as a connected summand."
- Printed p. 372: "Corollary 3.1. Any homology 3-sphere obtained by Dehn surgery on a knot is irreducible."

Use in the repo:
- research/coord-20260922/w8r2-r5-singular-stein-trace/proof.md, step G3. S^3 = P_M(alpha), where P_M is
  the exterior of the nontrivial knot K_#, so alpha is the trivial slope m_M. This is exactly Theorem 2.
  The earlier secondary-only receipt is superseded. Theorem G (graph node
  C_20260923_R5_CUSPIDAL_M_STEIN_TRACE) no longer carries this literature condition.
- The same file, section 3 (case ii), cites a different result: Gordon-Luecke 1987, "only integral
  surgeries give reducible manifolds". That result is NOT covered here. Theorem 3 above gives only that
  a reducible surgery has a lens-space summand.

## Gordon-Luecke 1987 (added 23 September 2026)

Status: QUOTED-CHECKED (primary source). User-supplied PDF, local copy
`literature/gordon-luecke-1987-integral-reducible.pdf` (git-ignored).
Source: C. McA. Gordon and J. Luecke, "Only integral Dehn surgeries can yield reducible manifolds",
Math. Proc. Cambridge Philos. Soc. 102 (1987) 97-101, DOI 10.1017/S0305004100067086.

Verbatim, printed p. 97 (K a knot in S^3, K(a/b) the a/b Dehn surgery):
- "THEOREM 1. If K(a/b) is reducible then |b| = 1."
- "THEOREM 2. If a/b is the boundary-slope of an essential planar surface in the exterior of K then |b| <= 1."

Use: w8r2-r5-singular-stein-trace/proof.md section 3 (case ii). With L_# = S^3_{p/q}(K') and q >= 2,
Theorem 1 gives that L_# is irreducible, so at most one y_j is singular. The citation now matches
Theorem 1 exactly.

## Miyanishi-Tsunoda 1984 (filed, not yet used)

M. Miyanishi and S. Tsunoda, "Non-complete algebraic surfaces with logarithmic Kodaira dimension
-infinity and with non-connected boundaries at infinity", Japan. J. Math. (N.S.) 10 (1984) 195-242,
DOI 10.4099/math1924.10.195. Local copy: `literature/miyanishi-tsunoda-1984-noncomplete-nonconnected.pdf`.
Needed only if the parked deck route (w10r2 model M) reopens: the Platonic exception A^2\0/G.
