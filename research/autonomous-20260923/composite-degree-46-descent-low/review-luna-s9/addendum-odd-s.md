# Addendum: the first-coefficient argument for every odd mate index

**Verdict: the alpha-divides-p7 implication extends to every odd positive
integer `s`** (in particular every chart residual `s>=9`) under the same
original-plane hypotheses, with `deg_u(P,Q)=(8,4s)`,
`lc_u(P)=alpha^2`, and `alpha` nonconstant. This is a valid source
application of the reviewed argument; no use of total degrees `(32,16s)`
is needed.

Here are the only changes to the `s=9` proof. The top Jacobian coefficient
gives `lc_u(Q)=c alpha^s`; scale `Q` to make this `alpha^s`. With
`a^4=alpha`, the depressed coordinate `v=a u+b` then makes the transformed
mate monic of degree `4s`. The fixed-`tau` Faber derivation is unchanged:
`DQ=-(k/a)/P_v` still has only negative `tau` powers (its leading order is
`tau^-7`), and the expansion has constant coefficients through index `4s`.
At a root of `alpha`, its leading forms are
`x^(-8mu)g(W)` and `x^(-4s mu)psi(W)`, with both forms monic. A nonzero
leading bracket is a nonzero constant multiple of
`4s g'psi-8g psi'`; the original section `u=0` again gives a root `b0`
of `g` and forces `psi(b0)=0`, contradicting that equation at a root.

If the leading bracket vanishes, the weighted Euler identity gives
`psi^8=c g^(4s)`. At each root, with multiplicities `m_g,m_psi`,
`2m_psi=s m_g`. Since `s` is odd, `g` has even root multiplicities;
monicity gives `g=h^2` and `psi=h^s` (absorbing the constant consistently),
where `h` is monic depressed quartic. If the section root `b0` has
multiplicity `ell` in `h`, then `1<=ell<=3`: multiplicity four would force
`h=(W-b0)^4`, whose depressedness gives `b0=0` and `g=W^8`, contrary to
`mu>0`.

The coefficient of `u^(2ell)` in `P` still has order
`2ell*eta-(8-2ell)*mu` and nonzero leading scalar: `g=h^2` has root
multiplicity `2ell` at `b0`. Polynomiality therefore gives
`mu<=ell*eta/(4-ell)<=3eta`. The unchanged relation `p7=8a^7b` then yields
`ord_x(p7)>=7eta-mu>=4eta=ord_x(alpha)` at every root. Thus
`alpha | p7`.

No other step uses `s=9`; the bracket's scalar and the order of the mate's
section pole change with `s` but preserve their required nonvanishing.
The conclusion remains only `alpha | p7` (and polynomial `t3`). The
P-only control for `t2` and the absence of a target-ring consumer remain
as in the main review. This addendum does not prove the first surviving
odd chart cell invertible or exclude it.
