# S8: no fixed power can replace direct ideal membership in all degrees

Author derivation, 9 September 2026; independently reviewed by Sol low.
The complete frozen proof (SHA-256
`ee049ee5fa133f64ff1220e01dda6931f948e35325884ce8035bc9c281031685`)
passed review of the parameter range, specialization, truncation and residual.
The universal rings, ideals, truncations and residuals are those of
`research/strategy-screen-20260909/SCREEN.md`, Section 3.
This all-degree argument also excludes direct ideal membership for every d>=3.

**Claim.** For each d >= 3 there is a specified coefficient e_d of the
second component of E_d such that

    e_d^M in I_d  implies  M >= floor((d+1)/2).

In particular, there is no integer M independent of d for which every
coefficient e of every E_d satisfies e^M in I_d. This does not refute
radical membership, whose exponents may depend on d and on e.

## A polynomial automorphism over a longer nilpotent ring

Choose integers N >= 2 and p >= N, and put d = p+N-1. Work in
B_N = Q[epsilon]/(epsilon^N). Define two triangular automorphisms

    T(x,y) = (x,y+epsilon x^2),
    S_p(x,y) = (x+y^p,y).

Their composition is

    F(x,y) = (x+(y+epsilon x^2)^p, y+epsilon x^2)
           = (x+sum_(i=0)^(N-1) binom(p,i) epsilon^i x^(2i) y^(p-i),
              y+epsilon x^2).

The displayed expansion uses p >= N, so all terms with i >= N vanish
and the term i=N-1 is nonzero. Its total source degree is
p+(N-1)=d, while every other displayed nonlinear term has degree at
most d. The pair has zero constant term and identity linear term.
The exact triangular factorization gives det DF=1 and the two-sided
polynomial inverse

    G(r,s) = (r-s^p, s-epsilon (r-s^p)^2)
           = (r-s^p, s-epsilon r^2+2 epsilon r s^p-epsilon s^(2p)).

Its degree 2p is strictly greater than d because p >= N. In contrast,
p+1 <= d because N >= 2. Hence the degree-d truncation is exactly

    G_[d](r,s) = (r-s^p, s-epsilon r^2+2 epsilon r s^p).

Applying the first triangular factor gives

    T(G_[d]) = (r-s^p, s+epsilon s^(2p)).

The second component of S_p is unchanged, so without any truncation or
neglect of higher epsilon powers,

    [F(G_[d])-(r,s)]_2 = epsilon s^(2p).

The first residual, not needed for the claim, is exactly
(s+epsilon s^(2p))^p-s^p in B_N[r,s].

## Universal coefficient and exponent obstruction

Specializing C_d to the displayed coefficients defines a Q-algebra map
phi:C_d -> B_N. The determinant identity kills I_d. Formal inverse
uniqueness and coefficientwise truncation identify the specialized
universal G_[d] and E_d with the formulas above.

For e = [s^(2p)] (E_d)_2, one therefore has

    phi(e)=epsilon,       phi(I_d)=0.

For every integer M with 1 <= M < N, epsilon^M is nonzero in B_N.
Consequently e^M cannot belong to I_d. This proves the parameterized
claim for d=p+N-1.

For any specified d >= 3, choose

    N = floor((d+1)/2),     p = d-N+1.

Then N >= 2 and p >= N, so the construction applies, with
e_d = [s^(2p)] (E_d)_2. Every possible certificate e_d^M in I_d has
M >= floor((d+1)/2), as asserted.

## Exact first obstruction and surviving task

The quadratic starter cannot extend to all degrees through identities
with one fixed radical power: the required exponent is unbounded even
on specializations consisting of two explicit triangular automorphisms
over nilpotent rings. The lower bound is at least linear in d.

This family does not establish universal radical membership and does
not prohibit any proposed exponent that grows sufficiently with d.
It also does not establish an upper bound for the required exponents.
Every homomorphism B_N -> C kills epsilon and leaves the ordinary
triangular plane automorphism (x+y^p,y). There is no complex Keller
counterexample here.

The missing positive input remains an actual elimination or recurrence
that derives vanishing on the reduced coefficient locus and then produces
degree-dependent radical certificates. No such recurrence is supplied
by this obstruction.

## Provenance

The universal problem is the project definition in
`research/strategy-screen-20260909/SCREEN.md`, Section 3. The family and
all displayed formulas were derived independently here. No external
theorem, code, or proof text is used, and no finite-degree experiment is
claimed as evidence for the all-degree statement.

## Literature scope and mixed-degree obstruction

The inverse-coefficient ideal/radical formulation is established prior work:
David Wright, *The Jacobian conjecture: ideal membership questions and recent
advances*, Contemporary Mathematics 369 (2005), 261–276,
[DOI 10.1090/conm/369/06817](https://doi.org/10.1090/conm/369/06817).
The [primary institutional abstract](https://openscholarship.wustl.edu/math_facpubs/6/)
explicitly records that formulation and specialized direct-membership questions.
That abstract and the author's bibliography were checked on 9 September 2026;
the full paper was not obtained in this check. No theorem-number attribution
or new-reduction claim is made from the abstract.

Mario DeFranco's [arXiv:2111.10739v1](https://arxiv.org/pdf/2111.10739)
was inspected at Definition 1, Theorem 1, Lemma 3 and Theorem 2 (pp.1–8).
It supplies tree-sum ideal cancellations for two-variable power-linear maps:
each nonlinear component is a fixed-degree power of one linear form.
Its common vertex arity and factored coefficient tensors are additional
hypotheses, absent from the general S8 input. The earlier
[arXiv:2111.03771v1](https://arxiv.org/abs/2111.03771) abstract was inspected
for context only; no additional theorem is used from it.

A direct mixed-degree nilpotency extension already fails on the polynomial
automorphism F=(x+y^2,y+(x+y^2)^2). Put u=x+y^2 and H=F-id. Then

    DH = [[0,2y],[2u,4yu]],
    tr(DH)=4yu,  det(DH)=-4yu.

Thus det(I+DH)=1 although DH is not nilpotent. The inverse is
(r-(s-r^2)^2,s-r^2), verified by substitution. Homogeneous degree separation
cannot be used to set the displayed trace and determinant separately to zero.
Sol low independently checked this transfer obstruction and its scope.
It does not disprove a new cancellation across different homogeneous layers
or a degree-dependent radical certificate rule. No such rule is supplied
by the cited restricted theorem. All formulas here are independently derived;
no external proof prose or code was copied.
