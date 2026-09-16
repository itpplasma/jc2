# Full-source scalar certificates for the centre ideal

Date: 2026-09-16. Evidence: AUTHOR PROOF; independent review pending.
Base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
**Universal H9 is not asserted. Exact excluded strata are specified below.**

## 1. Support-complete ambient ring

Let A be any commutative Q-algebra. Fix H>=1, R, and two finite original
polynomial support windows. Retain every original coefficient of

    P=sum p_ij*x^i*y^j, Q=sum q_ij*x^i*y^j.

Coefficients missing from a support are explicitly zero. Let

    x=Acentre(t)+L*z*t^R, y=C_y*t^-H,

where Acentre is a finite Laurent polynomial and L,C_y are actual marked
units. The reviewed standard radial chart has L=C_y=1 and Acentre a
polynomial. The slightly larger category used in this theorem is only an
algebraic generalization; it is not an assertion that every such chart is
reached by H9 routing.

Introduce COMPLETE finite Laurent arrays f_ak,g_ak in windows containing
all substituted source monomials, including zero rows, and their graphs

    GammaP_ak=f_ak-[z^a*t^k]P(Acentre+L*z*t^R,C_y*t^-H),
    GammaQ_ak=g_ak-[z^a*t^k]Q(Acentre+L*z*t^R,C_y*t^-H).

Let I contain these graphs, all actual marks, both same-pair endpoint
graphs, the actual contact relations, all upper-row vanishing equations,
and ALL coefficients of J_xy(P,Q)-kappa. In particular I contains

    E00=p10*q01-p01*q10-kappa.                          (1)

Additional actual equations only enlarge I and never weaken the identities
below. No projected marked image is used.

## 2. A complete original-plane coefficient decoder

For a>=1 define

    d_ak=a*L^(-a)*[t^(R*a-k)](-Acentre)^(a-1);            (2)

put d_0k=0. Define sums over the entire finite chart window, not over a
selected prefix. Then the following are exact polynomial identities:

    p10=sum d_ak*(f_ak-GammaP_ak),
    q10=sum d_ak*(g_ak-GammaQ_ak).                       (3)

Proof. Substitute z=L^-1*(x-Acentre(t))*t^-R into the actual pullback.
It becomes P(x,C_y*t^-H). Extract [x^1*t^0]; because H>0, the result is
exactly p10. The x coefficient of (x-Acentre)^a is a*(-Acentre)^(a-1),
which gives (2). The Q calculation is identical. This is the full
coefficient left inverse, over A itself, including arbitrary nilpotents.

## 3. Subcritical-centre saturation, exponent one

**Theorem 3.** Suppose every exponent of Acentre is <=R. Suppose all chart
rows of F above s vanish, and all chart rows of G above q vanish, where
s<R and q<R. Then kappa belongs to I. Consequently I:kappa^infinity=(1).

For the positive H9 contact take s=mD,q=nD and R-H=(m+n)D. Both required
strict inequalities follow from H,D>0. There is no restriction to a fixed
(m,n), to generic coefficients, or to reduced rings.

Proof. If k<R and a>=1, then R*a-k>R*(a-1), whereas every exponent of
(-Acentre)^(a-1) is <=R*(a-1). Hence

    d_ak=0 whenever k<R.                               (4)

Thus each nonzero multiplier in (3) multiplies a chart row k>=R, which
is an upper-row equation in I. Combining (1),(3) gives the explicit
source-scalar certificate

    kappa = q01*sum_(k>=R) d_ak*(f_ak-GammaP_ak)
            -p01*sum_(k>=R) d_ak*(g_ak-GammaQ_ak)-E00.  (5)

Every summand is an explicit incidence generator times a coefficient in
the literal ring. Only powers of the prescribed unit L occur in the
coefficients; no matrix pivot, centre coefficient, root, or kappa was
inverted. Thus kappa in I, with saturation exponent 1. QED.

To display a certificate for 1 after adjoining v*kappa-1, multiply (5)
by v and subtract v*kappa-1. This uses the complete lifted incidence,
although only some of its generators need nonzero cofactors in this
particular contradiction.

Theorem 3 extends the ambient regular-centre calculation of R10-02/005
from nonpositive centre exponents to exponents at most R. In the canonical
routed chart, all present nonconstant centre exponents are already >R.
Therefore the theorem does NOT eliminate an additional genuine nonzero
pole-centre branch merely by allowing the wider ambient statement.

## 4. Unrestricted centre: exact lift to its higher-coefficient ideal

Write, with finite support,

    Acentre=Alo+sum_(ell>R) a_ell*t^ell,
    deg_t(Alo)<=R,     c=(a_ell:ell>R).

For k<R and a>=2 put

    d_ak^(ell)=-a*L^(-a)*[t^(R*a-k-ell)]
                sum_(i=0)^(a-2)(-Acentre)^(a-2-i)*(-Alo)^i.   (6)

For a=0,1 set these cofactors to zero. The difference-of-powers identity
and (4) applied to Alo prove the EXACT identity

    d_ak=sum_(ell>R) a_ell*d_ak^(ell),   k<R.            (7)

Put bP_ak=f_ak-GammaP_ak and bQ_ak=g_ak-GammaQ_ak and set

    U=q01*sum_(k>=R)d_ak*bP_ak
      -p01*sum_(k>=R)d_ak*bQ_ak-E00,
    Psi_ell=q01*sum_(k<R)d_ak^(ell)*bP_ak
            -p01*sum_(k<R)d_ak^(ell)*bQ_ak.

Equations (1),(3),(7) give the universal all-centre identity

    kappa=U+sum_(ell>R) a_ell*Psi_ell,       U in I.      (8)

**Theorem 4.** For arbitrary centres and arbitrary coefficient-ring base
changes satisfying the stated upper bounds,

    kappa in I+c.                                     (9)

This is (8), not a reduced-set implication. Importantly, (9) is NOT
kappa in I when some higher centre coefficient is nonzero. A genuine
remaining source solution would make c generate the unit ideal after
kappa inversion. Thus (8) supplies a finite principal-open cover of that
localized incidence by the D(a_ell), not a proof that those opens are empty.

## 5. All nilpotent centre thickenings

**Theorem 5.** Let J be additional stratum equations. If c^N is contained
in I+J for some N>=1, then

    kappa^N in I+J,
    (I+J):kappa^infinity=(1).                           (10)

Proof with an explicit lift. From (8), put V=kappa-U in c. The elementary
identity

    kappa^N = U*sum_(j=0)^(N-1) kappa^(N-1-j)*V^j + V^N  (11)

has first term in I and second in I+J. Given cofactors proving c^N
contained in I+J, substitute the multinomial expansion of
V^N=(sum a_ell*Psi_ell)^N in (11). This yields a literal certificate with
all graph and original-source remainders retained. QED.

For example, if the stratum includes a_ell^(N_ell)=0 for every higher
centre coefficient, one may use

    N=1+sum_(ell>R)(N_ell-1).

Every monomial of total degree N then has an exponent >=N_ell. This covers
arbitrary finite nilpotent thickenings, not only tangent directions or the
reduced centre-zero locus. It does not assert that an arbitrary surviving
higher centre ideal is nilpotent. When an actual mark makes one of its
generators a unit, the nilpotence condition is itself incompatible with
that mark and cannot be imported as a new hypothesis.

## 6. Exact falsifiers and completeness checks

The R9-02 descended non-Keller control has Acentre=1+t^16,R=11,H=4.
It is OUTSIDE Theorem 3. Its complete native residual is
kappa*(x*y^4-1), and neither (8) nor contact regularity falsely certifies
it as Keller. Both quadratic contact roots must be tested.

A very small decoder control shows why (3) cannot be truncated when
Acentre has higher exponents. Let R=7,H=2,Acentre=t^12 and P=x^2*y^6.
Its complete pullback is

    t^12+2*z*t^7+z^2*t^2.

The k>=R terms in (3) contribute 2 to the alleged coefficient p10, while
the low term z^2*t^2 contributes -2. The true p10 is 0. Thus omitting the
low rows changes the exact source image even for one source monomial.
Identity (8), rather than a truncated version of (5), is indispensable.

The R10-01 source-completion ideal (lambda^2) is not removed or declared
reduced by any argument here. These theorems work in its literal quotient
if used as a calibration; they do not identify that calibration with an
actual polynomial-source H9 state.

## 7. Unresolved full-source open cover

No proof is given here that

    (I localized at kappa*a_ell)=(1)

for every possible nonzero higher centre coefficient and every actual
radial word. That is the remaining genuine pole-centre problem. Finiteness
of the list of coefficients for a fixed word does not supply the missing
certificates, and the integer/support labels are not uniformly bounded.
Theorems 3 and 5 close precisely the subcritical-centre and nilpotent
higher-centre strata, not H9_FULL_SOURCE.
