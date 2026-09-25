VERDICT: PASS
REVIEWED SCOPE:
The character-only assertion for one chart with integers `q>1`, `e>=1`,
`n=q+e`, and `kappa != 0`: source invariance of `A,B` is consistent with the
forced chart Jacobian character. This review does not solve the full coefficient
system, prove a chart-admission theorem, or infer a W16 or JC2 consequence.

FIRST BAD BRIDGE: none in the reviewed character-only scope.

EVIDENCE:
Write the source map on the chart field as
`Phi(u,c)=(u^(-q), u^n(c-beta(1/u)))`. Under the cover deck map
`(w,y)->(zeta*w,y)`, the induced chart field substitution is
`Gamma(u,c)=(zeta^(-1)u, zeta^n(c-beta(1/u))+beta(zeta/u))`.
Indeed, its second coordinate is `(zeta*w)^n*y+beta(zeta*w)` after
`w=1/u` and `c=w^n*y+beta(w)`. Substitution in `Phi` gives
`Phi(Gamma(u,c))=(u^(-q),u^n(c-beta(1/u)))`; the terms involving
`beta(zeta/u)` cancel, and `zeta^q=1` fixes the first coordinate. Thus
`A=P o Phi` and `B=Q o Phi` are invariant as rational functions.

Direct differentiation gives
`det D Phi = -q*u^(n-q-1) = -q*u^(e-1)`. This agrees with
`dx wedge dy = -q*u^(e-1) du wedge dc` and the source identity
`Jac_(x,y)(P,Q)=kappa`. For any `q`th root `zeta`, including nonprimitive
ones, differentiate `Phi o Gamma=Phi`:
`det D Phi(Gamma)*det D Gamma=det D Phi`. Since
`det D Phi(Gamma)=zeta^(-(e-1))*det D Phi`, it follows that
`det D Gamma=zeta^(e-1)`. Applying the same chain rule to
`(A,B) o Gamma=(A,B)` yields
`Jac_(u,c)(A,B) o Gamma=zeta^(-(e-1))*Jac_(u,c)(A,B)`.
The forced value `-q*kappa*u^(e-1)` has exactly this transformation law.
When `e congruent 1 mod q`, its character is trivial; in all other residue
classes it is nontrivial and still has the required law. There is no forbidden
character mismatch.

The complete source-membership coefficient formula also checks: for
`F(X,Y)=sum_(j=0)^d f_j(X)Y^j`, substitution of
`X=w^q`, `Y=w^(-n)(c-beta(w))` gives the coefficient of `c^ell` as
`w^(-nd) J_ell,F(w)` with the displayed `J_ell,F`. Since `J_ell,F` is a
polynomial in `w`, this coefficient is in `C[u]` exactly when
`deg_w J_ell,F <= nd` (with zero polynomial allowed). These rows encode
literal polynomial-source membership, not merely membership in the source
function field. They do not change the chain-rule character calculation.
However, this calculation does not establish that the simultaneous rows and
exact Jacobian have a solution, nor that they imply no solution by some other
coefficient argument.

For `q>1`, `K_source=C(w^q,y)` is a proper subfield of `K_cover=C(w,y)`;
`u=w^(-1)` is generally not in `K_source`, while `u^q=1/x` is. The deck
action is defined on the cover/chart function field. It need not preserve
`T=C[u,c]`; the differentiation and composition identities are identities
of rational maps and do not require a regular action on all of `T`. No
quotient-ring or source-field descent of `u` is used. The assumed edge
conditions `q>1`, `e>=1` make the formulas valid, including `e=1` where
the determinant character and forced Jacobian monomial are constant.

REPLACEMENT ARGUMENT: none.

CONDITIONAL SUFFIX THAT SURVIVES:
If an admitted chart and source pair satisfy the stated hypotheses and all
membership rows, the exact chart Jacobian must transform by the determinant
character computed above. This is compatible with the displayed forced
monomial. Any further contradiction or full-pair construction must use
additional coefficient content beyond this character comparison.

UNNECESSARY DEPENDENCIES:
No singular-normalizer, quotient-stabilizer, or source-wide admission result
is needed to verify these formal identities once the chart map is given.
Those assumptions may be retained to interpret a chart as arising from the
intended source, but they do not enter the character calculation.

NON-CLAIMS:
No existence of `P,Q` satisfying all rows and the exact Jacobian; no full
coefficient solution; no literal-output-ring integrality; no conclusion for
other charts, W16, or JC2. In particular, compatibility of character weights
does not prove compatibility of the entire coefficient system.

REOPENING CONDITION:
To prove a stronger no-go, derive a specific contradiction from the complete
`P,Q` membership rows and exact Jacobian beyond their deck transformation
law. To establish a survivor, provide a full pair satisfying those rows and
the exact identity, with the required source-field and chart hypotheses.
