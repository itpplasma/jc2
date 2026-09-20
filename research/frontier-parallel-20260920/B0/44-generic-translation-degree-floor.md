# B0: generic translation forces a contact-degree floor

20 September 2026. **AUTHOR PROOF; independent review required.**

This note supplies a lower bound relevant to the proposed closing target

    D=sum_alpha m_alpha deg(G_alpha) <= mu-2.

The bound is universal in the same generic-centred RNS frame used to exclude
the all-`f_i=1` branch.  It does not construct a control outside the Keller
problem: it applies to the actual contact polynomials of any putative Keller
source. It does not itself disprove the upper target; proving that upper target
from additional same-source structure would instead give a contradiction.

## 1. Translated contact polynomial

Before recentering, write the normalization of a nonproper component as

    P=p_alpha(xi),       Q=q_alpha(xi),
    deg p_alpha=n_alpha r,   deg q_alpha=n_alpha s,

where `n_alpha=m'_alpha>=1`.  Let `a_alpha` be the nonzero leading
coefficient of `p_alpha`.  For a target centre `c=(c_1,c_2)`, the translated
special cusp restricts to

    G_(alpha,c)(xi)
      =(q_alpha(xi)-c_2)^r
        -beta^r (p_alpha(xi)-c_1)^s.                       (1)

The already-proved common-leading-coefficient relation cancels degree
`n_alpha r s` in (1).

## 2. The first coefficient moved by the centre

**Theorem 2.1.**  Outside one proper affine hyperplane in the `c_1`-line for
each `alpha`,

    deg G_(alpha,c) >= n_alpha r(s-1).                     (2)

Hence one simultaneous nonempty Zariski-open set of centres satisfies (2)
for every nonproper component.

### Proof

Put `N_alpha=n_alpha r(s-1)`.  Expand (1).  Its coefficient in degree
`N_alpha` receives from the `p_alpha` translation the term

    beta^r s c_1 a_alpha^(s-1).                            (3)

This is nonzero as a linear function of `c_1`.

No other centre-dependent term has this degree.  Indeed, the terms involving
`c_2` have degree at most

    n_alpha s(r-1)=n_alpha(rs-s)<n_alpha(rs-r)=N_alpha,

because `r<s`.  Terms involving `c_1^k`, `k>=2`, have degree at most
`n_alpha r(s-2)<N_alpha`.  The untranslated coefficient of
`q_alpha^r-beta^r p_alpha^s` in degree `N_alpha` is independent of `c`.
Therefore the full coefficient at degree `N_alpha` is a nonconstant affine
linear polynomial in `c_1`, with slope (3).  It vanishes for at most one
value of `c_1`.

There are finitely many components.  Removing their finitely many exceptional
hyperplanes leaves a nonempty open set, and proves the simultaneous claim.
QED.

This open condition may be intersected with the generic-centre open used in
B0/35: finite etaleness, clean transverse contact with every nonproper
component, and the degree floor therefore hold in the same literal RNS
recentring.

## 3. The weighted floor

Let

    W=sum_alpha m_alpha n_alpha,
    D_c=sum_alpha m_alpha deg G_(alpha,c).

All missing weights `m_alpha` are positive.  Theorem 2.1 gives

    D_c >= r(s-1) W.                                      (4)

The independently reviewed fibre-escape identity and Suzuki formula give

    mu-1=rW-lambda_P,

with `lambda_P>=0`.  Therefore

    D_c >= (s-1)(mu-1).                                   (5)

Since `s>=2` and a nonbirational pair has `mu>1`,

    D_c >= mu-1 > mu-2.                                   (6)

Consequently, any proof of `D<=mu-2` in the same hypothetical-survivor scope
would contradict this floor and close the B0 branch. The floor does not itself
prove or refute that upper bound.

## 4. What remains viable

The upper bound

    deg G_(alpha,c) <= n_alpha r s-1

and the new lower bound (2) leave a translation-stable band of width at most
`n_alpha r-1`.  A second leading-coefficient cancellation inside that band
does not approach the proposed global inequality (6).

The viable contradiction targets remain the upper bound above and the one
isolated by the reviewed cross-factor adjunction theorem B0/42--43:

    R_fin
      =sum_p (ord_p eta_i-ord_p(prod_(k!=i)T_k)).

Generic centering forces `R_fin>=1`.  Therefore B0 can close by proving the
opposite sign for this actual source adjunction divisor, or by an equivalent
source-boundary theorem forcing `R_fin=0`.  It cannot close through the
discarded degree target without contradicting Theorem 2.1.
