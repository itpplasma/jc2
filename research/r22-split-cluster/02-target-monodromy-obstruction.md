# Finite limits do not automatically give a graph

17 September 2026. Status: **AUTHOR-PROOF** for the orbit-degree restriction
and **EXACT NEGATIVE CONTROL** for the Kummer models below. Terminal verdict:
`R20_HGEN_GAP` remains **OPEN**, with its first gap moved from branchwise
finiteness to target monodromy.

## 1. The limit field

By note 01, every normalized subbranch has a finite limit

    q_i(p)=lim Q(x_i(sigma,p),y_i(sigma,p)).           (1)

Because `P,Q` and the branch equation have coefficients in `C[p]`, this limit
is algebraic over `C(p)`. Nothing in the valuation proof puts it in `C(p)`,
let alone `C[p]`. The Galois conjugates of (1) occur among the same `k=r*mu`
local Puiseux roots: the constants `alpha` and all coefficients of the local
equation are fixed by `Aut(overline{C(p)}/C(p))`.

Let

    ell_i=[C(p,q_i):C(p)].                            (2)

The closure of `(p,q_i(p))` is an irreducible curve `Gamma_i` contained in
`A_f`, by the primitive escaping-sequence definition. Its normalization has
function field `C(p,q_i)`, so the degree of the first coordinate on it is
exactly `ell_i`. Chau's proper-parameterization theorem therefore gives

    ell_i=m_i*r,       m_i>=1.                        (3)

All conjugates in (2) are supplied by the local cluster, hence

    r <= ell_i <= k=r*mu,      1<=m_i<=mu.            (4)

In particular no split-branch limit can be single-valued over `C(p)`: degree
one would contradict (3). The total-ramification proof succeeded precisely
because it produced such a degree-one limit. For `mu=1`, (4) forces
`ell_i=r`: all `r` local roots have distinct target limits and form one full
orbit. Any source-ramified subbranch would repeat its constant target limit
under the `tau`-root conjugates, so the `mu=1` survivor must in fact split
into `r` index-one branches. This is a classification, not a contradiction.

For general `mu`, target-value orbits have sizes `m_i*r`; their total size is
at most `r*mu`. Thus there are at most `mu` target components contributed by
the cluster. Source ramification indices do not replace the `ell_i` in (3).

## 2. Exact Kummer obstruction

The possibility left by (3) is real at the exact rational level. Set

    w=y(xy-alpha),       alpha!=0,

and take coprime `1<r<s`. The rational pair

    P=w^r,
    Q=w^s-kappa/r * y^(-r)(xy-alpha)^(1-r)            (5)

satisfies `J(P,Q)=kappa` exactly. On the `r` escaping branches

    w=xi,       xi^r=p,       y -> infinity,

the correction in (5) tends to zero and

    (P,Q) -> (xi^r,xi^s).                             (6)

The image curve is

    q^r=p^s,

properly parameterized by `xi -> (xi^r,xi^s)`. Its first-coordinate degree is
`r`, exactly the allowed `m=1` case of Chau's theorem. Each individual limit
`xi^s` has degree `r` over `C(p)`; none is a graph over the `p`-line.

There is also an exact polynomial-`Q` version:

    P=w^r+kappa/s * y^(-s)(xy-alpha)^(1-s),
    Q=w^s.                                             (7)

Again `J(P,Q)=kappa` and (6) is unchanged. Here `Q` is an original polynomial
while `P` has the displayed rational correction. Thus polynomiality of the
function whose limit is taken does not kill the target monodromy. What is
missing from both (5) and (7) is simultaneous original-plane polynomiality of
the full Keller pair. Proving that simultaneous polynomiality collapses an
orbit of size `mr` to size one would be new global information, and (3) shows
that such a collapse would immediately give the contradiction.

These are controls, not plane Keller counterexamples. Their poles are
essential and are recorded explicitly.

## 3. Standing rational control and the `r=1` boundary

The repository's standing control

    C=x(1+xy),       Z=y/(1+xy),       J(C,Z)=1,
    P=C^r,           Q=C^s+Z/(r C^(r-1))              (8)

also has `J(P,Q)=1` and genuine finite poles. It confirms that exact bracket
one plus common powers and all edge identities do not imply original-ring
descent. Notes 01 and 02 use the polynomial RNS support only for the strict
inequality (10) and never erase the poles of (8).

At `r=1`, the Kummer curve in (6) is a graph and degree one is allowed. This
is why the target-degree contradiction must retain `r>=2`; the valuation
calculation itself correctly continues across the boundary.

## 4. First unsupported implication and next usable target

The old gap

    split cluster => some branch has a finite Q-limit

is closed by note 01. The first unsupported implication is now exactly

    simultaneous polynomial RNS realization
       => some target-limit orbit has degree one.      (9)

Equivalently, one may exclude every partition of the `k=r*mu` local roots
into target orbits of sizes `m_i*r`. Any successful continuation must use
information absent from (5)--(8): simultaneous polynomial descent, the
coupled lower native rows, or a global restriction on components of `A_f`.
Face multiplicity and source ramification alone cannot do it.
