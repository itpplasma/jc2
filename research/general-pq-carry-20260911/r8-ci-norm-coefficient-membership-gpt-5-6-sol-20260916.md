# R8 CI: every generic norm coefficient already lies in the row ideal

**Hypotheses.** Same finite-free setup as
`r8-ci-norm-support-gpt-5-6-sol-20260916.md`: B is a commutative
characteristic-zero domain, U a finite free commutative B-algebra of rank D,
`f_1,...,f_a in U`, and

    N(T)=det(M_g),   g=sum_i T_i f_i,
    N(T)=sum_alpha C_alpha T^alpha.                              (1)

All statements are **AUTHOR PROOF**, unreviewed.

## 1. Coefficient-membership theorem

**Theorem 1.** Every coefficient `C_alpha`, viewed as the scalar element
`C_alpha*1_U`, belongs to the actual ideal `(f_1,...,f_a)U`. More strongly,
there exist explicit `H_(alpha,i) in U` such that

    C_alpha = sum_i H_(alpha,i) f_i.                              (2)

Proof. Work first in `U[T_1,...,T_a]`. The multiplication matrix of g is

    M_g=sum_i T_i M_(f_i).

The adjugate identity gives

    M_g adj(M_g)=det(M_g) I_D=N(T) I_D.                            (3)

Apply both sides to the coordinate vector of `1_U`. Since multiplication by g
is `M_g`, if `h(T) in U[T]` is the element represented by
`adj(M_g)(1_U)`, (3) says in the algebra itself

    g h(T)=N(T)*1_U.                                               (4)

Write `h(T)=sum_beta h_beta T^beta`. Taking the coefficient of `T^alpha`
in (4) yields

    C_alpha = sum_i f_i h_(alpha-e_i),                             (5)

where absent indices contribute zero. This is (2). No division occurs; the
cofactors are polynomial expressions in the entries of the multiplication
matrices. QED.

Thus the coefficient ideal C of the generic norm satisfies the genuinely
strong inclusion

    C*U subset (f_1,...,f_a)U.                                    (6)

The previous norm-support theorem supplied equality only after radicals at the
base level. Equation (6) is stronger and is the mechanism needed for recursive
free covers.

## 2. Monic norm coefficient gives a smaller polynomial base

Suppose `B=B'[q]`, and for some coefficient of (1)

    C_alpha = u q^N + lower(q),   u in B'^*,                        (7)

is monic after scalar normalization. Since `C_alpha` itself is in the row
ideal by Theorem 1, the full quotient

    A=U/(f_1,...,f_a)U

is annihilated by `C_alpha`, not merely supported on its zero locus. Therefore
A is a finite B'-module: B/(C_alpha) is finite free of rank N over B', and A
is a finite module over that quotient.

For a NEW finite-free COVER suitable for another norm step, set

    U'=U/(C_alpha)U.                                                (8)

If U is free over B and (7) is monic in q, then U' is free over B' of rank
`D*N`, with basis obtained by multiplying a B-basis of U by
`1,q,...,q^(N-1)`. The map U->A factors through U'. All remaining row
relations descend to U'. Hence the norm-support construction may be ITERATED
one coordinate at a time without introducing a localization or a radical
power.

This is the precise algebraic bridge missing from the previous strategy:

    section exclusion
      -> nonzero norm coefficient modulo lower coordinates
      -> monic norm coefficient in q
      -> actual row-ideal relation by (5)
      -> smaller finite-free polynomial base.                       (9)

No Nullstellensatz exponent is required.

## 3. Automatic monicity from a one-coordinate section exclusion

Let now

    B=K[q_1,...,q_r],   B'=K[q_1,...,q_(r-1)],                       (10)

with positive weights, and assume the whole construction is weighted
homogeneous. Suppose that after putting `q_1=...=q_(r-1)=0`, the remaining
rows generate the unit ideal in the finite-dimensional algebra

    U_0 := U/(q_1,...,q_(r-1))U [q_r^(-1)]                           (11)

(or equivalently at q_r=1 by weighted scaling). By the norm-support lemma,
the specialized generic norm polynomial is not identically zero. Hence some
coefficient `C_alpha` specializes to a nonzero polynomial in the single
variable q_r. Weighted homogeneity forces that polynomial to be exactly

    c q_r^N,  c in K^*.                                             (12)

Before specialization, the same coefficient therefore has the triangular
form

    C_alpha=c q_r^N+G(q_1,...,q_(r-1),q_r),                         (13)

where every other monomial contains at least one lower coordinate. Natural
weighted homogeneity forbids a different pure q_r power. Ordering monomials
first by the presence of lower coordinates makes (13) monic in q_r over B'
after collecting lower-coordinate coefficients. If lower variables are given
coefficient-ring status, (13) is literally a monic q polynomial after scaling
by c.

Combining Theorem 1 with (13) yields an ACTUAL scalar relation in the row
ideal, and Section 2 constructs the next finite-free cover. Thus the following
induction principle is proved.

**Theorem 2 (section-to-global finite-free descent).** Start with a monic
finite-free cover over `K[q_1,...,q_a]`. If for r=a,a-1,...,1 the remaining
actual rows have no common zero on the normalized section

    q_1=...=q_(r-1)=0, q_r=1                                      (14)

inside the current finite-free cover, then successive norm coefficients
construct monic scalar row relations and finite-free covers over

    K[q_1,...,q_(r-1)].                                           (15)

After r=1 the actual quotient is finite-dimensional over K. Consequently the
full homogeneous prefix has origin support and is a regular sequence.

The theorem is formal and exact. What remains mathematical is the section
exclusion (14) at each stage. Existing high-band and boundary certificates
were deliberately proved with ALL higher variables retained, exactly the
scope needed to establish several of these section exclusions.

## 4. Why axis-only results are still insufficient

A section theorem that additionally sets HIGH variables to zero does not prove
(14), because those high variables are elements of the finite algebra U and
may be nonzero in a fiber. By contrast, a certificate

    q_r^N in J+(q_1,...,q_(r-1))                                  (16)

with every higher coordinate retained immediately proves (14): at q_r=1 the
row ideal contains 1. This distinction explains why the committed d=3h and
d=3h+2 cascade certificates feed the induction, whereas a bare `(q_r,c)`
coordinate-plane computation does not.

## 5. First gap

The remaining task has now become a sequence of section exclusions (14), not
an uncontrolled global Fitting problem. The committed d=3h and d=3h+2
certificates close specific frontier coordinates; the high cubic strip closes
all coordinates for which the corresponding all-higher-mode polynomial
certificate has been constructed. The new quartic-pivot theorem closes the
scalar coefficient needed for the next strip, but a mixed-tail certificate or
another direct proof of (14) is still required there.

Full `CI_d`, B16 and JC2 remain OPEN. No independent review or repository-wide
promotion is claimed.
