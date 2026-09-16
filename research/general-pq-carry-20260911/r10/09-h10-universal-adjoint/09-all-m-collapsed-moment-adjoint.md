# All-m collapsed residual system is a finite residue-adjoint system

2026-09-15. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Universal H10 is not promoted by this note.

Decision: FOLLOW THROUGH. The controller's `s-coordinate-reduction.md`
proved the collapsed residual formula and checked its total-derivative
integrability only for m<=6. The residue construction below proves the
integrability and the exact adjoint triangularization for EVERY m>=2,
without a fixed-n or d=4 specialization.

## 1. Exact collapsed setup

Work over K=C(w). Assume the post-H9/r-collapse interface supplies

    F(s,w)=s^m + sum_(a=0)^(m-2) D_a(w) s^a,              (1)

with m>=2, and a polynomial G in s obtained after the complete high-mode
projection. Let

    S=sum_k c_k F^(k/m),
    T=S-G=sum_(l>=1) t_l(w) s^(-l)                       (2)

be the complete formal tail at s=infinity. The monic branch is used, so no
coefficient root extension is introduced. Since J(F,S)=0,

    J(F,G)=-J(F,T).                                      (3)

Retain the exact collapsed source

    J_(s,w)(F,G)=-kappa*(s/M^2 + C_0),                   (4)
    C_0=w/M-T_0/M^2,                                    (5)

where M,T_0 are the exact recovered functions of the adapted chart. Every
original endpoint and source mark remains an additional equation; nothing in
this note discards them.

## 2. Universal moment adjoints

For j=1,...,m-1 define

    I_j=Res_(s=infinity) G F_s F^(-j/m) ds,               (6)

where `Res` means coefficient of s^-1 in the formal Laurent expansion. Only
finitely many coefficients contribute.

**Theorem 1 (all-m moment identity).** For every j=1,...,m-1,

    I_j' = Res_s J(F,G) F^(-j/m).                         (7)

Proof. For q=-j/m,

    d_w(G F_s F^q)-d_s(G F_w F^q)=J(F,G)F^q.             (8)

The q-dependent terms cancel identically. The residue of an s-derivative is
zero, proving (7). This is coefficientwise formal algebra and is valid over
any characteristic-zero coefficient field. QED.

Because F is depressed, its formal power has

    F^(-j/m)=s^(-j)*(1+O(s^-2)).                          (9)

Therefore

    Res_s F^(-j/m) = 1 if j=1, and 0 otherwise,
    Res_s s F^(-j/m) = 1 if j=2, and 0 otherwise.        (10)

There is no j=1 correction in the second line: the missing s^(m-1)
coefficient makes the first correction to F^(-1/m) occur at s^-3.
Substituting (4) yields the exact sourced system

    I_1' = -kappa*C_0,
    I_2' = -kappa/M^2,                                   (11)
    I_j' = 0,                    3<=j<=m-1.              (12)

For m=2 only I_1 exists and (11)'s first equation is the sole moment; the
usual m=2 normalization may place the source in that equation before the
same coordinate comparison. For m>=3, (11)--(12) are literal.

This proves the total-derivative integrability of ALL collapsed residual
rows for every m, not merely the m<=6 symbolic checks.

## 3. Exact triangular equivalence with the m-1 residual rows

The S contribution to (6) has zero residue. Indeed each term is

    c_k F_s F^((k-j)/m)

and is an s-derivative of a formal power; the only logarithmic resonance
would require k-j=-m, impossible for k>=0 and 1<=j<=m-1. Thus

    I_j=-Res_s T F_s F^(-j/m).                            (13)

The leading contribution of t_l s^-l is

    -m*t_l*s^(m-1-l-j).

Hence the coefficient of t_(m-j) in I_j is exactly -m, while every other
contribution uses only t_l with l<m-j together with D_a. Ordering

    j=m-1,m-2,...,1                                      (14)

makes (I_j) a unit-lower-triangular polynomial transformation of

    (t_1,...,t_(m-1)).                                   (15)

Its diagonal is the constant -m. Therefore it is invertible over every
characteristic-zero coefficient ring, with no generic pivot, root
separation or coefficient localization.

**Theorem 2 (complete residual equivalence).** The m-1 coefficient rows of
(3) are equivalent to the m-1 scalar equations (11)--(12). Every integration
constant occurring in the row-by-row solution is exactly one of the
constant homogeneous moments I_j for j>=3, or the additive constants of
I_1,I_2.

Proof. The controller's coefficient formula for J(F,T) gives m-1 rows.
Theorem 1 shows every solution of those rows satisfies (11)--(12). Conversely
(13)--(15) are an invertible triangular change of residual coordinates, so
(11)--(12) imply all m-1 rows. QED.

This is a dual statement: the rows of the inverse triangular matrix are an
explicit basis of the residual adjoint module. It remains meaningful when
some D_a, t_l or integration constants vanish.

## 4. Source-character block and its exact rank

Equations (11)--(12) prove that after collapse the affine source occupies
exactly a TWO-dimensional moment block (one-dimensional for m=2):

    source block = span{I_1,I_2}.                         (16)

All j>=3 moments are homogeneous character/kernel coordinates. They cannot
cancel the source directly; they enter only through the original endpoint
and polynomial-descent marks that constrain their integration constants.

Thus a universal H10 dual need not search the full m-1 residual target.
After the exact high-mode quotient and the triangular moment transform, it
is enough to show that the affine pair

    (-kappa*C_0, -kappa/M^2)                              (17)

is incompatible with the transported endpoint/source marks. This is the
smallest universal source block currently licensed by the exact equations.

## 5. First primitive and one-root reduction

The second equation of (11) says 1/M^2 has a rational primitive whenever
m>=3. This is exactly the rational-primitive condition already used in the
reviewed collapsed endgame; at its established scope it forces the allowed
leading polynomial M to have one distinct root. This note does not enlarge
that theorem's geometric hypotheses. After translating that root to v=0,
write

    M=mu*v^b,        mu!=0.                               (18)

Then

    I_2 = a_2 + kappa/(mu^2*(2b-1))*v^(1-2b).            (19)

The remaining sourced equation is

    I_1'=-kappa*(w/M-T_0/M^2).                            (20)

Consequently ALL further H10 difficulty is in one scalar rational-primitive
condition (20), together with the exact marks determining T_0 and the
homogeneous constants. The earlier m-dependent row cascade is not a separate
obstruction.

## 6. Why this does not yet close H10

For arbitrary rational T_0, the right side of (20) can have zero residues;
one cannot declare it nonintegrable without using the H9/support marks.
Likewise, the d=4 `(Res_j)` family is precisely a specialization of the
remaining equality-order/mark compatibility after (18), so this theorem
cannot honestly bypass that open uniform source-membership problem.

The gain is structural and universal:

1. all-m residual integrability is now proved rather than conjectured from
   m<=6 checks;
2. the complete residual transpose is explicitly triangular;
3. only two moment coordinates carry kappa, and after the one-root primitive
   only the I_1 equality-order equation remains sourced;
4. every other residual degree of freedom is homogeneous and must be fixed
   by global marks, not by another local source calculation.

The next adjoint target is therefore the pullback of I_1 through the exact
H9 equality-order/source-mark map. A terminal separator must annihilate the
homogeneous moment constants and have nonzero value on (20).
