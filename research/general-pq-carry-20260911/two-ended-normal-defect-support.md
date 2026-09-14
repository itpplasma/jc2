# Exact two-ended Laurent support of the square normal defect

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This records the independent t-polynomial square-core support calculation.
It combines two already established structures:

1. original signed-strip polynomial descent at the zero endpoint;
2. strict proper-power loss at the opposite infinity endpoint.

The result is an explicit finite support count for every coefficient of the
global normal defect `N`. It does not prove `N=0`, but replaces an unspecified
two-ended coupling by a finite Newton-support polytope. It makes no claim about
the naive canonical-digit square-convolution defects; their endpoint image is
carry-corrected (see `canonical-carry-square-defect-countercontrol.md`).

## 1. Coefficient indexing

Keep a 2:3 square-core branch

    p=2d, q=3d,
    g=beta*d,
    A=H^2+N,
    deg_t N<g.

Index the t-coefficients of N by their deficit from the A degree `2g`:

    **N(z,t)=sum_(k=g+1)^(2g) n_k(z) t^(2g-k).**          (1)

Some leading coefficients may vanish; the indexing is fixed independently of that.

Put

    Delta=beta-alpha,
    x=z^beta,
    w=z^Delta t,
    Nhat=x^(2dDelta)N(z,w/z^Delta).                      (2)

Assume

    rho_0=ord_x Nhat.                                    (3)

## 2. Zero-end lower exponent bound

A monomial `z^e t^(2g-k)` in (1) becomes

    z^(e+Delta*k) w^(2g-k)                               (4)

inside Nhat, because `2g*Delta` from the hatted prefactor cancels the t-scaling except for the deficit k.

Source-root invariance gives

    e == alpha*k  (mod beta),                            (5)

so write uniquely

    **e=alpha*k+beta*m.**                                (6)

Then

    e+Delta*k=beta(k+m).                                 (7)

The divisibility `x^rho_0 | Nhat` therefore says

    k+m>=rho_0,

or

    **m>=rho_0-k.**                                      (8)

This is the exact zero-end lower Laurent bound.

## 3. Opposite-end upper exponent bound

Let sigma>0 be the coefficient slope of the opposite infinity endpoint, with weighted degree

    W_sigma(z^e t^j)=e+sigma*j.

The proper-power endpoint theorem gives the same square locus for the leading associated graded:

    A_*=G_*^2,
    H_*=G_*.

Hence the leading associated-graded part of `N=A-H^2` vanishes and

    **W_sigma(N)<2g*sigma.**                             (9)

For the monomial in (1), (9) gives

    e+sigma(2g-k)<2g*sigma,

hence

    **e<sigma*k.**                                       (10)

Substitute (6) and put

    theta=(alpha-sigma)/beta.                            (11)

Then (10) is exactly

    **m<-theta*k.**                                      (12)

Thus the two proper-power endpoints bound the same integer m from opposite sides.

## 4. Exact support count

The allowed exponents in n_k are therefore

    e=alpha*k+beta*m

with

    rho_0-k <= m < -theta*k.                             (13)

The largest allowed integer m is

    ceil(-theta*k)-1=-floor(theta*k)-1.

Therefore the number of possible Laurent monomials in the coefficient n_k is at most

    **M_k=max(0, k-rho_0-floor(theta*k)).**               (14)

No genericity or resultant is used.

In particular, if

    rho_0+floor(theta*k)>=k,                              (15)

then

    **n_k=0.**                                           (16)

Thus sufficiently strong combined endpoint loss deletes individual normal-defect coefficients identically.

## 5. Infinity slope is arithmetically quantized

Deck symmetry at the infinity endpoint supplies more than an arbitrary real theta. For every coefficient attaining the infinity slope,

    (sigma-alpha)j in beta*Z.

Let

    theta=(alpha-sigma)/beta=a/h

in lowest terms. The proper-power monic-root symmetry gives

    G_*(q t)=q^g G_*(t),
    q=exp(2 pi i theta).

If the infinity common root is not the pure monomial `t^g`, the existing deck argument gives

    **h<=g.**                                             (17)

Also `0<sigma<=alpha` gives

    0<=theta<alpha/beta.                                 (18)

Therefore, outside the separate monomial-infinity branch, theta belongs to the finite set

    **{a/h in Q : 0<=a/h<alpha/beta, gcd(a,h)=1, h<=g}.** (19)

For a fixed residual tuple and zero-end order rho_0, equations (14),(19) make the two-ended support of every n_k completely finite and explicit.

## 6. Relation to digit defects (withdrawn)

The former identification with canonical square-convolution digit defects is
refuted. The support count in (14) applies to the actual t-polynomial
decomposition `A=H^2+N` only. A carry-corrected endpoint-image ideal and its
support consequences remain open.

## 7. Live beta5 consequence

For

    (alpha,beta,d,g,s)=(4,5,4,20,14),

one has `Delta=1` and the top N coefficient has

    k_0=2g-s=26.                                        (20)

For any zero-end normal order rho_0,

    M_26=max(0, 26-rho_0-floor(26 theta)).               (21)

In particular the concentrated beta5 resonance/constant-tail frontier has `rho_0>=6`; its top coefficient vanishes whenever

    floor(26 theta)>=20.                                 (22)

Thus the steepest admissible infinity slopes are already incompatible with that frontier. The remaining slopes are a finite set (19), not a continuum.

For the low saturated balances `rho_0=1,2,3,4`, (21) quantifies exactly how much global coefficient freedom remains after both endpoint losses. It does not by itself kill those branches.

## 8. Attained-slope reduction of the monomial exception

The prescribed pure-monomial infinity face can be replaced by the first
actually attained lower coefficient slope. In the square-core notation, write

    A=t^(2g)+sum_k u_k(z)t^(2g-k),
    B=(A^(3/2))_+,
    sigma_c=max_(u_k!=0) deg_z(u_k)/k.

Under the source character and the normalized scalar row
`[A,B](z,0)=c*z^(Delta-1)`, the constant/linear t-coefficient bracket forces
one paired z-exponent to have magnitude at least `beta`. The coefficientwise
positive-part expansion gives `deg_z(v_l)<=sigma_c*l`, hence

    sigma_c>=beta/(3g)>Delta/(5g-1).                       (23)

At weight `wt(z^e*t^j)=e+sigma_c*j`, the scalar row is below the leading
bracket. Retaining the square-core leading relation `B_*^2=A_*^3` therefore
gives a nonmonomial `A_*=G_*^2`, `B_*=G_*^3` at the attained face. The ordinary
deck argument returns

    theta_c=(alpha-sigma_c)/beta=a/h,  1<=h<=g,

and, because the prescribed alpha-face was pure monomial, `theta_c>=1/g`.
Consequently the actual normal defect obeys the stricter finite support bound

    rho_0-k<=m<-theta_c*k,
    M_k<=max(0,k-rho_0-floor(k/g)).                         (24)

This is an AUTHOR-PROOF repair, not a support-emptiness theorem. Full
hypotheses and the coefficient argument are recorded in
`attained-infinity-slope-reduction.md`; intermediate transport and scalar
equations inside the remaining intervals stay open.

## 9. Scope and next target

The monomial infinity root `G_*=t^g` is a separate exact branch because the deck denominator bound `h<=g` does not constrain it. It must not be silently included in (19).

The infinite pure-monomial balance control in
`pure-monomial-infinity-balance-countercontrol.md` shows that this separate
stratum is not deleted by endpoint support, endpoint trichotomy or spectral
Kummer parity alone. Its first intermediate bracket row is the load-bearing
test that rejects the displayed one-step square lift.

The support theorem does not yet impose the scalar-bracket equations inside the finite polytope. The next universal target is:

> combine the finite support (14) with the canonical tail/scalar equations to show that no nonzero N can occupy the two-ended polytope, or isolate the first finite support pattern which survives both ends.

This is a finite Newton-support problem for each arithmetic endpoint type, rather than an unbounded coefficient recursion.
