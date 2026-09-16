# Terminal Belyi residue degree times radial ramification is bounded by geometric degree

2026-09-16. Evidence: AUTHOR PROOF, independent review pending.
Decision: FOLLOW THROUGH as a quantitative global control; no contradiction is claimed here.

This note carefully keeps the final H-fold radial chart cover. It does not repeat the root-counting error repaired in R9-02 `008-cover-corrected-terminal-divisor-count.md`.

## 1. Generic translated target torus coordinates

Use a generic constant target translation

    P0=P-alpha,
    Q0=Q-beta,                                           (1)

which does not alter the positive terminal leading rows. Fix coprime `1<m<n` and choose integers a,b with

    a*m+b*n=1.                                           (2)

Put

    zeta=Q0^m/P0^n,
    r=P0^a Q0^b.                                        (3)

The exponent matrix is unimodular, so

    C(P0,Q0)=C(zeta,r)=C(P,Q).                           (4)

Let

    delta_geo=[C(x,y):C(P,Q)].                           (5)

## 2. Full terminal auxiliary cover

At the supplied terminal radial chart

    x=A(t)+z*t^R,
    y=t^-H,                                              (6)

R9-02 proves exactly

    [C(z,t):C(x,y)]=H.                                  (7)

Let

    Ltilde=C(z,t),
    K=C(zeta,r).                                         (8)

Then

    [Ltilde:K]=H*delta_geo.                              (9)

The terminal top rows are

    P0=h(z)t^(mD)+lower,
    Q0=k(z)t^(nD)+lower,                                (10)

so

    r=R0(z)t^D+lower,
    R0=h^a k^b,                                          (11)

and

    zeta=psi(z)+terms of negative t-degree,
    psi=k^m/h^n.                                        (12)

R9-02's exact passport has

    [C(z):C(psi)]=m*n*E=:N.                             (13)

## 3. The t-infinity valuation over the target radial place

Normalize the t-infinity valuation w on Ltilde by

    w(t)=-1.                                             (14)

Then

    w(r)=-D,
    w(zeta)=0,                                           (15)

and the residue of zeta is the transcendental element psi in C(z).

Consider the restriction v=w|K. Every nonzero element of K=C(zeta,r) can be expanded as a rational function in r with coefficients in C(zeta). Since the residue psi is transcendental over C, the first nonzero coefficient in C(zeta) has nonzero residue in C(psi); it cannot vanish accidentally at this generic residue. Consequently

    w(K^*)=D*Z.                                         (16)

Thus the ramification index of w/v is exactly

    e(w/v)=D.                                           (17)

The residue field of v is

    kappa(v)=C(psi),                                    (18)

while

    kappa(w)=C(z),                                      (19)

hence the residue degree is exactly

    f(w/v)=N=m*n*E.                                     (20)

These are the full angular residue degree and radial ramification at ONE valuation; no counting of distinct B-roots downstairs is used.

## 4. Fundamental inequality

For a finite function-field extension, each extension valuation satisfies

    e(w/v)*f(w/v) <= [Ltilde:K].                        (21)

Using (9),(17),(20):

    D*m*n*E <= H*delta_geo.                             (22)

Equivalently, with `c=H/D`,

    delta_geo >= m*n*E/c.                               (23)

**Theorem 4.1.** Every supplied terminal positive contact gives the exact cover-corrected geometric-degree lower bound (22).

## 5. Relation to the earlier defect-root count

R9-02 `008-cover-corrected-terminal-divisor-count.md` follows the I simple roots of the defect polynomial

    B=k^m-Lambda h^n,
    I=(mn-m-n)E+1,                                      (24)

and proves a divisor bound after possible coalescence under the H-fold source cover.

The present theorem is different: it keeps one generic t-infinity valuation and uses its ENTIRE residue field C(z)/C(psi), whose degree is N=mnE, together with the radial ramification D. Deck correction appears globally through the factor H in (9). Thus there is no assumption that N angular sheets are distinct original source places.

## 6. What would make this route terminal

A sufficiently sharp independent upper bound on the geometric degree in terms of the same source/corner data could contradict (22). For example, any proved bound

    delta_geo < D*m*n*E/H                               (25)

would exclude the contact.

No such universal upper bound is supplied here. The classical general geometric-degree bounds in terms of total degrees are too coarse without an additional comparison between E,D,H and the original source rectangle.

The inequality should therefore be retained as a regression/bridge for any future degree-descent theorem, not advertised as H9 closure.