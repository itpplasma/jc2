# Luna review/addendum: cusp contact versus finite ramification

20 September 2026. **PASS-WITH-SCOPE / REPAIRED-STATEMENT.**

This audits B0/29 at current main `c2ac0a3c2250e34dd53cc272a7982527761b2fe0`.
No B0 or JC2 conclusion follows.

## Component normalization and valid budget

For an irreducible component C_i of `T=Q^r-beta^r P^s=0`, choose a,b with
`ar+bs=1`, put `q=Q/beta`, and set `z=P^a q^b`. Then `z^r=P` and
`z^s=q`. The monic equation `z^r-P=0` puts z in the affine normalization,
and the projective normalization has a finite map `z:Cbar_i -> P1` of degree
f_i.

The centered origin is in the finite-etale open, so all affine points are
unramified for this map, including the cusp normalization point z=0. If there
is no boundary point over a finite z-value, the restriction to A1_z is a
connected finite-etale cover of A1_C, hence f_i=1.

Writing n_inf,i for the number of points above infinity and
`R_fin,i=sum_(p finite boundary)(e_p-1)`, Riemann--Hurwitz gives

    R_fin,i = 2*g_i - 2 + f_i + n_inf,i >= f_i - 1.

Since `sum_i f_i=mu`,

    R_fin,total >= mu - number_of_components(T=0).

This part of B0/29 passes, with the explicit origin-outside-A_F and
finite-normalization hypotheses.

## Exact local contact identity

Let lambda != 0 be finite, let `gamma(z)=(z^r,beta*z^s)`, and let
`y=gamma(lambda)`. The cusp is smooth at y. For a local branch D_alpha of the
reduced actual nonproper curve A_F, with equation h_alpha, define

    m_alpha = I_y(D_alpha,C_beta)
              = ord_(z=lambda) h_alpha(gamma(z)).

At p in Cbar_i above lambda, write

    z-lambda = t^(e_p) * u(t),  u(0) != 0.

Puiseux substitution gives the exact identity

    ord_t h_alpha(P,Q) = e_p * m_alpha.

For a reduced local equation `h=product_alpha h_alpha`, this becomes

    ord_t h(P,Q) = e_p * I_y(A_F,C_beta).                 (1)

With residue degree f(p/y), the componentwise sum is

    I_y(A_F,C_beta) * sum_(p|y) f(p/y)e_p
      = f_i * I_y(A_F,C_beta),                            (2)

because `sum_(p|y) f(p/y)e_p=f_i`. Over C, the residue factors equal one.
Multiple branches at a node or collision add their m_alpha; they do not
disappear from (1).

## Repair and countercontrol

The stronger proposed inequalities

    e_p - 1 <= I_y(A_F,C_beta),
    R_fin <= I(A_F,C_beta)

are false without extra source-boundary hypotheses. Take local target
coordinates (z,w) with `C_beta={w=0}` and `A_F={z=0}`, and the finite local
model

    pi(s,t)=(s^e,t),   C_i={t=0},   E={s=0}.

The restriction off E is etale, `z|C_i=s^e` has arbitrary e, but
`I_0(A_F,C_beta)=1`. This is a local finite-normalizer control, not an
original polynomial Keller map. Adding node/branch-collision components only
adds their intersection multiplicities and does not bound the selected e.

Thus (1)--(2), together with the B0/29 Hurwitz lower bound, are the strongest
source-independent statements currently justified.

## Remaining gap

The first open consumer is an upper finite A_F-versus-C_beta contact budget
after subtracting common infinity contact, with every residue degree, multiple
branch, and retained/missing contribution retained. Separately, the all-f_i=1
branch remains open; B0/29 does not imply an f_i>1 component. The cusp origin
is excluded from A_F; if that hypothesis is dropped, singular z=0 contact
needs a separate normalization calculation.
