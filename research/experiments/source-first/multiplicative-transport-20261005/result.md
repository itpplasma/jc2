# Multiplicative calculus on the maps themselves: ordered inverse transport

2026-10-05. Author derivation and exact control; independent review NOT RUN.
Read base: `82164965f1dcf4c23ed7766c27a0f6f119e55391`, itpplasma/jc2.
No JC2 proof, new universal exclusion, historical-priority claim, or acceptance
promotion. This is a correction of scope: the preceding probability/entropy
packet did not test general multiplicative calculus as a method of proof.

## 1. Which multiplication is relevant?

Scalar non-Newtonian calculus and noncommutative product integration are distinct
constructions. The scalar identities relating products to logarithms can be useful
changes of representation; their equivalence to ordinary calculus does not prove
that they cannot help discovery. Complex logarithms also require their actual
branch/domain bookkeeping. No positivity hypothesis is imposed on P or Q here.

A direct choice for JC2 is multiplication of substitution operators (composition
of maps), not multiplication of probabilities. This preserves the full source
algebra. For noncommuting operators, an ordered product is not obtained by simply
exponentiating the ordinary integral of its generator. The calculation below is
in this broader, group-valued product-integral sense, not a claim that every scalar
multiplicative calculus is noncommutative.

Even the full Jacobian-matrix product has a limitation. For J=DF with constant
nonzero determinant, the polynomial one-form (dJ)J^{-1} has trace zero and its
ordered transport on a source path is exactly J(z_1)J(z_0)^{-1}. This is a pure
change of frame, not a new restriction on inverse sheets. We therefore retain the
substitution action on all source polynomials, not just its matrix determinant.

## 2. Exact multiplicative generator for an arbitrary Keller pair

Normalize an actual F=(P,Q) by the invertible affine target change

    Fhat(z) = DF(0)^{-1}(F(z)-F(0)).

Then Fhat(0)=0, DFhat(0)=I and det DFhat=1. Both compositions of a polynomial
inverse transport through the displayed affine change. In the formulas below
write F for Fhat and let d=max(deg P,deg Q). For d=1 the normalized map is the
identity; suppose d>=2.

Set

    F_t(z)=t^{-1}F(tz),    F_0(z)=z,
    M_t=D_z F_t,          v_t=-M_t^{-1} partial_t F_t,
    V_t=v_{t,1} partial_x+v_{t,2} partial_y.                 (1)

The first expression extends polynomially across t=0: if F_k is homogeneous of
degree k, F_t=z+sum_{k=2}^d t^{k-1}F_k(z). Since det M_t=1, its inverse is its
polynomial adjugate. Hence v_t is polynomial on the WHOLE C_t times A2_source,
with no localization or unspecified inverse coordinate. In dimension two,

    deg_z v_t <= 2d-1,       deg_t v_t <= 2d-3.             (2)

More precisely, the coefficient of t^j is homogeneous of source degree j+2.

The vector field is divergence-free. Differentiate partial_t F_t=-M_t v_t in
source coordinates. Symmetry of the Hessian rows gives

    partial_t M_t=-(v_t . grad) M_t-M_t Dv_t.

Taking the trace after multiplying by M_t^{-1}, and using det M_t=1, gives

    div(v_t)=0.                                           (3)

Consequently a polynomial Hamiltonian can be written explicitly:

    H_t(x,y)=integral_0^y v_{t,1}(x,s) ds
                    -integral_0^x v_{t,2}(s,0) ds,
    v_t=(partial_y H_t,-partial_x H_t).                    (4)

These are polynomial antiderivatives over C, not analytic existence assertions.

There is an exact link with the repository's existing Euler fields. If
E_F(z)=DF(z)^{-1}F(z), then

    v_t(z)=t^{-2}(E_F(tz)-tz).                             (5)

The apparent t^{-2} singularity is removable because E_F(z)=z+O(|z|^2).
Thus this construction does NOT introduce an independent source constraint
beyond the actual Euler lift. It is a multiplicative representation of its
inversion problem and must not be promoted merely for changing notation.

## 3. Ordered product, formal scope, and the missing polynomial conclusion

Since F_t=id mod t, it has a unique formal inverse
G_t in C[u,v][[t]]^2, obtained by coefficient recursion. It satisfies both
formal compositions. Define substitution operators, on the t-adic completion,

    T_t h=h composed with F_t,      U_t h=h composed with G_t.

They are mutually inverse formal algebra automorphisms. Chain rule in the
ORIGINAL source gives

    T_t'=-V_t T_t,      U_t'=U_t V_t,      U_0=identity.   (6)

Equation (6) fixes the ordering convention. Its product-integral expansion is

    U_t=I+integral_0^t V_s ds
          +integral_{0<s1<s2<t} V_s1 V_s2 ds1 ds2+... .    (7)

The earlier parameter stands on the left. Each product is composition of
differential operators. This is a FORMAL expansion; no bounded-operator norm or
analytic convergence theorem is applied to these unbounded-degree operators.

For V_t=sum_{k=0}^r t^k V_k and U_t=sum_{n>=0}t^n U_n, a usable exact recurrence is

    U_0=I,
    U_n=(1/n) sum_{k=0}^{min(r,n-1)} U_{n-1-k} V_k.       (8)

It follows directly from (6). Thus the multiplicative calculus computes the
inverse through its action on the two coordinate functions, without ever
choosing log P or log Q.

The required new theorem would concern POLYNOMIAL termination of U_t(x),U_t(y).
To identify its exact strength, let G=sum_{j>=1}G_j be the homogeneous formal
inverse of the normalized fixed F. Uniqueness gives

    G_t(w)=t^{-1}G(tw)=sum_{j>=1}t^{j-1}G_j(w).            (9)

Therefore polynomiality of both coordinate outputs in t is equivalent to
polynomiality of the inverse of F. Evaluation at t=1 is not allowed on an
arbitrary infinite formal series. Equations (1)-(8), bounded bidegrees, and
Hamiltonian structure do not prove the necessary termination.

## 4. Exact positive control: time ordering performs genuine cancellations

Take the full polynomial family

    A_t=x+t y^2,
    F_t=(A_t, y+t A_t^2).                                 (10)

It is exactly the homothety (1) of its fixed t=1 member. Its two polynomial
inverse coordinates are

    Y_t=v-t u^2,
    X_t=u-t(v-t u^2)^2.                                   (11)

For every t, A_t(X_t,Y_t)=u and Y_t+t u^2=v. Conversely
Q_t-t P_t^2=y and P_t-t(Q_t-t P_t^2)^2=x. These prove all four polynomial
inverse identities, not just a one-sided or formal inverse.

The generator and Hamiltonian obtained from (1) are

    v_t=(-y^2+2t y(x+t y^2)^2, -(x+t y^2)^2),
    H_t=((x+t y^2)^3-y^3)/3.                              (12)

Put A=y^2 partial_x and B=x^2 partial_y. Each is locally nilpotent on S, so its
exponential acts polynomially on every source polynomial. The exact inverse
substitution operator factors as

    U_t=exp(-t B) exp(-t A),
    V_t=-A-exp(t ad_A)B.                                  (13)

The operators A and B DO NOT commute. Their nested ad_A^4(B) vanishes, making
the last expression in (13) a polynomial in t of degree three. This finite
conjugation, rather than a scalar log, gives (12).

The ordered recurrence (8) independently recovers

    U_t(x)=x-t y^2+2t^2 x^2 y-t^3 x^4,
    U_t(y)=y-t x^2.                                       (14)

The coefficients after t^3 vanish on these two generators because of the exact
factorization (13), not because each frozen V_t is locally nilpotent. On a general
source polynomial the termination order can be higher; no uniform operator
nilpotence is asserted.

## 5. Do not test the wrong multiplicative object

At t=0, the vector field in (12) is

    V_0=-y^2 partial_x-x^2 partial_y.

It preserves the diagonal ideal (y-x), and on that line induces -x^2 d/dx.
Therefore for EVERY n>=0,

    (V_0^n x)|_{y=x}=(-1)^n n! x^{n+1}.                    (15)

It is not locally nilpotent. Its autonomous flow starting at (c,c), c!=0, is

    (c/(1+tau c), c/(1+tau c)),                            (16)

which has a finite complex-time pole. Nevertheless the TIME-DEPENDENT ordered
transport of (12) is the polynomial automorphism (11) for every t.

This disproves the proposed shortcut 'the multiplicative inverse is polynomial
only if every instantaneous Hamiltonian generator is locally nilpotent or
complete'. It does not disprove ordered product calculus; (13) is an explicit
successful use of it. It also explains why replacing the full ordered product
by the exponential of a frozen field can change the problem entirely.

The reverse unsupported shortcut also fails generically: a polynomial
Hamiltonian generator such as V_0 does not have a polynomial autonomous flow.
This is not a Keller counterexample. That rational flow is not the inverse of
a polynomial family satisfying (1) at every parameter, so the special original
Keller-family hypothesis cannot be dropped.

## 6. Outcome, prior evidence, and literature receipts

The corrected interpretation is to study exact products of substitutions,
Hamiltonian flows and Jacobian matrices, not to assess all multiplicative
calculus by the preceding log-moment or entropy constructions. Those preceding
screens retain their narrow stated scope. No probability model is used here.

The executed result is the explicit transport formulation and the cancellation
control (10)-(16). The construction is classical differential/algebraic material,
not a claimed new JC2 theorem. The unsupplied step is a cancellation or lawful
finite-factorization theorem for the SPECIAL arbitrary Keller-generated v_t of
(1). Merely restating termination, general ordered-exponential convergence, or
completeness of its frozen generators is not such a theorem. No successor lane
or change to proof acceptance is requested.

Repository receipts at the read base: PLAN.md; the previous
log-information-screen-20261005/result.md; and the existing Euler coefficient
and frame/Rees arguments in this source-first library. Searches for 'product
integral', 'time-ordered', 'Maurer', and '0209312' found the previous log-packet
remarks but no duplicate of the present explicit transport control; this is not
an exhaustive historical-priority audit. Identity (5) credits the old Euler
input and prevents treating this representation as independent evidence.

Primary external receipts:

- Bashirov and Riza, Complex Multiplicative Calculus, arXiv:1103.1462.
  Abstract and HTML: https://arxiv.org/html/1103.1462 . This is scalar complex
  multiplicative calculus, not the noncommutative operator product (7).
- Arnal, Casas and Chiralt, A general formula for the Magnus expansion in terms
  of iterated integrals of right-nested commutators, arXiv:1710.10851v1.
  Read introduction and the ordered-integral formulas in Section 2 at
  https://arxiv.org/html/1710.10851 . Their left-generator convention is not
  silently substituted for the right-generator convention explicitly fixed in
  (6)-(8). No analytic convergence result for finite matrices is imported for
  our formal differential operators.
- Zhao, Exponential Formulas for the Jacobians and Jacobian Matrices of Analytic
  Maps, arXiv:math/0209312. Read official abstract only; full HTML retrieval
  failed. https://arxiv.org/abs/math/0209312 . It records formal substitution
  exponentials and the relation of unit Jacobian to divergence-free logarithms.
  The present elementary derivation is supplied in full and does not claim that
  this general formal-exponential mechanism is new.

verify.py executes exact identities, all four inverse compositions on four
samples of a general two-shear family, and an independent operator recurrence
through order seven. Equation (13), not the finite sample, proves termination
in the displayed family. Independent review and full repository CI have not run.
Shared strategy, instructions, target and mathematical acceptance are unchanged.
