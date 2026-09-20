# B0 finite cusp contact: exact capacity and smooth base-change ramification

20 September 2026. **AUTHOR-PROOF; independent review pending.**
Base: current main `283b22ac347189899c7dbaac37fbdf410abacfbd`.

This packet closes the purely intersection-theoretic part of B0-A2 and repairs
the local ramification/contact interface after B0/30. It does not close B0.

## 1. Setup

Let

    C_beta : V^r-beta^r U^s = 0,     1 <= r < s, gcd(r,s)=1,

and let D_alpha be an irreducible component of the actual nonproper set A_F.
Use the reviewed Chau parametrization of its normalization

    nu_alpha : A1_xi -> D_alpha,
    U=p_alpha(xi),  V=q_alpha(xi),

with

    deg p_alpha = m'_alpha r,
    deg q_alpha = m'_alpha s.

The centered cusp origin is outside A_F, so D_alpha is not C_beta and
p_alpha,q_alpha have no common zero.

Put

    G_alpha(xi)=q_alpha(xi)^r-beta^r p_alpha(xi)^s.        (1)

## 2. Exact finite contact capacity

**Theorem A2-contact.** The total finite intersection multiplicity is

    I_fin(D_alpha,C_beta)=deg G_alpha.                    (2)

Hence

    I_fin(D_alpha,C_beta) <= m'_alpha r s.                (3)

The projective closures have degrees m'_alpha s and s, so Bezout gives

    I_infinity(D_alpha,C_beta)
      =m'_alpha s^2-deg G_alpha
      >=m'_alpha s(s-r).                                  (4)

Summing over all nonproper components,

    I_fin(A_F,C_beta)
      =sum_alpha deg G_alpha
      <= r s M',           M'=sum_alpha m'_alpha.         (5)

Moreover equality in (3) holds exactly when the two leading terms do not
cancel:

    lc(q_alpha)^r != beta^r lc(p_alpha)^s.                (6)

If (6) fails, the common infinity contact is strictly larger than the
universal minimum m'_alpha s(s-r).

### Proof

Pulling the reduced cusp equation back to the normalization gives the
nonzero polynomial G_alpha. For every finite xi_0, the order of G_alpha at
xi_0 is precisely the local intersection multiplicity of the corresponding
branch of D_alpha with C_beta. Summing all finite orders gives deg G_alpha,
proving (2).

Both terms in (1) have degree m'_alpha r s, proving (3), with equality
criterion (6). The projective degree of D_alpha is max(deg p_alpha,deg
q_alpha)=m'_alpha s, while deg C_beta=s. There is one point at infinity for
D_alpha and C_beta, so projective Bezout gives (4). Summation gives (5). QED.

This is the exact infinity subtraction requested by A2. It is a capacity
statement only; after the repaired B0/30 review there is no valid inference
R_fin <= I_fin.

## 3. Exact smooth-intersection base-change formula

Let y be a finite point of D_alpha cap C_beta satisfying:

- y is a smooth point of D_alpha and C_beta;
- no other component of A_F passes through y;
- E_j is a missing divisor over D_alpha with ramification index e_j and
  generic residue degree f_j;
- y is outside the finite branch-value set of the normalized horizontal map
  E_j^nu -> D_alpha^nu (so the f_j generic points remain distinct over y).

Write

    I=I_y(D_alpha,C_beta).

At the generic point of E_j the finite normalization has the tame DVR form

    u = unit * w^(e_j),

where u=0 is a local equation of D_alpha. On the normalized cusp branch,

    u = unit * t^I.

After absorbing units, the local base change is

    w^(e_j)=t^I.                                          (7)

Put g=gcd(e_j,I). Its normalization has g branches, each mapping to the
t-line with ramification index e_j/g. Including residue degree f_j, the total
ramification contribution from E_j above y is therefore

    R_(j,y)=f_j (e_j-gcd(e_j,I)).                         (8)

This is the correct local replacement for the false pointwise inequality
e_p-1 <= I rejected in B0/30.

Consequences:

1. R_(j,y)=0 iff e_j divides I.
2. R_(j,y) <= f_j(e_j-1).
3. If the whole pulled-back cusp is degree-one componentwise at y, every
   missing ramification index meeting y must divide I.

The formula is asserted only at the clean smooth target points above, including
horizontal-unramifiedness of E_j^nu -> D_alpha^nu. Singular points of A_F,
horizontal branch values, component collisions and points where several branch
divisors meet require their full local normalization and are not silently
folded into (8).

## 4. What A2 now says

The universal finite contact capacity is completely explicit:

    I_fin(A_F,C_beta)=sum_alpha deg(q_alpha^r-beta^r p_alpha^s)
                    <= r s M'.                            (9)

Therefore a B0 closure cannot come from raw Bezout or from an unweighted
comparison of ramification to target contact. A closing argument must use at
least one of:

- an RNS-specific forced degree drop in the polynomials G_alpha;
- divisibility constraints e_j | I_y in the all-f_i=1 branch;
- singular-point gluing that makes (8) incompatible with the reviewed
  generation/escape budgets;
- a source-global constraint on the unit lattices of B0/31.

## 5. Scoped split-branch corollary

Assume all f_i=1. Then the restricted complement cover over

    C_beta minus (A_F cap C_beta)

is the disjoint union of mu degree-one sheets, hence its monodromy is trivial.
At every clean smooth, horizontally unramified intersection y as in Section 3,
a small loop on C_beta
maps to a conjugate of the D_alpha meridian raised to I_y. Therefore

    rho(m_alpha)^(I_y)=1.                                (10)

Equivalently, the order of the meridian permutation divides every such clean
intersection multiplicity.

This is a real arithmetic restriction on the contact polynomial G_alpha, but
singular intersection roots are exceptional and prevent a universal
perfect-power conclusion without an additional theorem controlling them.

## 6. Remaining blocker

A2 is now computed, but its universal upper bound is too large by itself.
The sharp remaining B0 question is:

> Force an RNS/Keller-specific degree drop or multiplicity/divisibility
> pattern in the actual G_alpha, strong enough to contradict the reviewed
> all-f_i=1 unit-lattice lower bound or the f_i>1 ramification budget.

No B0 or JC2 conclusion is claimed.
