# B0 generic-centre weighted contact saturation

20 September 2026. **AUTHOR-PROOF; independent review required.**
Base: `1754eaf2f61ed5734e0da9c06d485be071128a3f`.

This packet combines the generic-centre theorem with the repaired clean-point
base-change formula.  It gives an exact same-source ledger for all finite
boundary points of the special-cancellation fibre.  It does not close B0.

## 1. Setup

Let `F=(P,Q)` be a literal RNS Keller pair of field degree `mu`, and choose a
legal generic recentering as in packets 25 and 35.  In the recentered target,

    T=Q^r-beta^r P^s,
    C_beta: V^r-beta^r U^s=0.

Write the actual nonproper set as `A_F=union_alpha D_alpha`.  For the normalized
parametrization

    D_alpha^nu -> D_alpha,
    xi |-> (p_alpha(xi),q_alpha(xi)),

put

    G_alpha(xi)=q_alpha(xi)^r-beta^r p_alpha(xi)^s,
    d_alpha=deg G_alpha.

Over `D_alpha`, let the missing divisors have ramification/residue pairs
`(e_j,f_j)`, and define

    m_alpha     = sum_j e_j f_j,
    F_alpha     = sum_j f_j,
    kappa_alpha = sum_j (e_j-1)f_j
                = m_alpha-F_alpha.

For the normalized irreducible components of `T=0`, retain the notation of
packets 29 and 34:

    B=sum_(finite boundary p) e_p,
    R_fin=sum_(finite boundary p)(e_p-1),
    n_fin=#(finite boundary points).

## 2. Simultaneous genericity

The centre may be chosen so that, simultaneously for every `D_alpha`,

1. every finite intersection with the translated cusp is transverse and lies
   on the smooth locus of the total divisor `A_F`;
2. every such point avoids the finite branch-value sets of the normalized
   horizontal maps `E_j^nu -> D_alpha^nu`;
3. the cusp origin lies in the finite-etale open.

Packet 35 proves the first and third conditions.  For the second, each
horizontal map has only finitely many branch values.  Centres whose translated
cusp passes through one fixed bad value form a proper translate of `C_beta` in
the centre plane.  There are finitely many missing divisors and bad values, so
removing these curves preserves a nonempty open set.

Thus `G_alpha` has exactly `d_alpha` distinct finite roots, all with contact
multiplicity `I_y=1`.  Packet 33 identifies their total multiplicity with
`deg G_alpha`; transversality turns multiplicity into cardinality.

## 3. Local contribution at one root

Fix a root corresponding to `y in D_alpha cap C_beta` and a missing divisor
`E_j` over `D_alpha`.  At the chosen clean horizontally unramified point, the
repaired tame local model is

    w^(e_j)=t,

because `I_y=1`.  Its normalization has one branch, and the map to the cusp
parameter has ramification index `e_j`.  The horizontal residue degree supplies
`f_j` distinct such points.  Therefore this one target root contributes

    e_j f_j       to B,
    (e_j-1) f_j   to R_fin,
    f_j           to n_fin

from `E_j`.  Summing over the missing divisors above `D_alpha` gives respectively
`m_alpha`, `kappa_alpha`, and `F_alpha`.

## 4. Exhaustion and exact ledger

Every finite boundary point of a normalized component of `T=0` maps to a
finite point of `A_F cap C_beta`.  Conversely the finite-normalizer local
decomposition at a generic point consists of the retained etale sheets and
the missing divisors just counted.  The retained sheets give affine points of
`T=0`, not boundary points.  Hence the preceding list exhausts the finite
boundary.

There are `d_alpha` roots on `D_alpha`, so

    B      = sum_alpha d_alpha m_alpha,                  (1)
    R_fin  = sum_alpha d_alpha kappa_alpha,              (2)
    n_fin  = sum_alpha d_alpha F_alpha.                  (3)

Equation (1) is precisely saturation of the weighted contact bound in packet
34.  With its notation `D=sum_alpha m_alpha d_alpha`,

    B=D,
    lambda_0(T)=D-B=0.                                   (4)

Thus the generic-centred special value `T=0` has no infinity Milnor jump,
assuming the Suzuki--Gavrilov interface of packet 34 at its stated scope.
Equations (1)--(3) themselves use only the finite normalization and do not
depend on that external formula.

## 5. Consequences and exact remaining gap

Packet 36 excludes the all-`f_i=1` branch, so in the same generic frame

    R_fin=sum_alpha d_alpha kappa_alpha >= 1.            (5)

Riemann--Hurwitz on the normalized components also gives

    sum_alpha d_alpha kappa_alpha
      =sum_i (2g_i-2+f_i+n_inf,i).                       (6)

This is the exact global relation between the actual contact polynomials and
the finite missing ramification.  It is stronger than an unweighted contact
inequality but is not contradictory: the known generation inequality
`r sum_alpha m'_alpha kappa_alpha >= mu-1` is compatible with
`d_alpha<=m'_alpha r s`.

The result rules out two proposed closing mechanisms at a generic centre:

- strict weighted excess `D>B` at `T=0`;
- ramification loss through gcd terms, since every contact has `I_y=1`.

The remaining B0 theorem must constrain the integers `d_alpha` or the infinity
side of (6) using the literal RNS equations.  In particular, it must produce a
quantitative degree drop or a relation among the different `G_alpha`; generic
finite-contact bookkeeping is now exact and saturated.

## 6. Review obligations

1. Verify that the horizontal branch-value avoidance is simultaneous for all
   missing divisors and survives intersection with the centering open.
2. Check exhaustion: no finite boundary point is omitted and no retained point
   is counted.
3. Check residue-degree multiplicities in (1)--(3).
4. Keep (1)--(3) separate from the review-gated Suzuki--Gavrilov interpretation
   (4).
5. Do not infer a B0 contradiction from (5)--(6); the displayed inequalities
   remain compatible.

