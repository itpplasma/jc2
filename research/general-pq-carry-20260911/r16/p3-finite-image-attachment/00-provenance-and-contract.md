# R16-P3: finite-image contracted attachments

Date: 2026-09-16. Independent discovery worker. Terminal status: OPEN.
All new mathematical claims are AUTHOR-PROOF until independently reviewed.

## Live provenance

The assigned branch was absent and has been created from the fetched main
9da00616268507be84b6c548bdf1ef222c43dde5. Fetched live R15 references:

- P2: 2fd3e4eb3de015eceb3ce58624512eb6134c6e3a
- P1: b91484183ef88ad999f395a528b1a02dda18b2c6
- U2: 041f533d5d13027f2395a35e04ce250125de9e8d
- C0: 51e93e7afc81f0ff425fe56f6544ddeacbfe24f7

Repository reads/writes use the authorized GitHub connector. Shell git failed
because github.com did not resolve. No full local checkout, repository-wide
checks, formal verification, or independent review is claimed.

## Exact contract

Exclude the positive contracted exits adjacent to a genuinely finite-image
component of the ACTUAL polynomial source, or supply a fully audited local
model and state exactly which global realization condition it lacks.
Neither an abstract decorated tree nor an etale map on a localization is a
counterexample to JC2. The four-inverse consumer is unusable until original
field degree one is established.

P2's equation is

    sum_B (a_B-m_B) = c_E + val_D(E) - 2,

for m_E=a_E on a finite-image component. Its positive-exit argument assumes
c_E>=2. The exit can be contracted to a finite point OR to a point at infinity.
Minimality and the index sum alone were already falsified by P2's note 04.

## First exact construction checkpoint

In coordinates u,w set

    P=u+w^3-3w,
    Q=u*w+3*w^4/4-3*w^2/2.

Then J_(u,w)(P,Q)=u. With the birational original-source chart

    x=u, y=u^(-1)+u*w,

one has dx wedge dy=u du wedge dw and J_(x,y)(P,Q)=1 as a
RATIONAL identity. These functions are regular on D(x), not on A2.
The curve E:u=0 maps nonconstantly to the finite curve parametrized by
(w^3-3w,3*w^4/4-3*w^2/2). Its reduced implicit equation is

    d(p,q)=-27*p^4-216*p^2*q+54*p^2+64*q^3-288*q^2+324*q.

Direct symbolic substitution gives

    d(P,Q)=-u^2*(27*u^2+44*u*w^3-108*u*w
                  +18*w^6-90*w^4+126*w^2-54).

The coefficient after removing u^2 restricts on E to

    -18*(w-1)^2*(w+1)^2*(w^2-3).

Thus the two simple roots w=+/-sqrt(3) are candidate transverse affine
attachments; the roots +/-1 require an embedded-resolution calculation.
This checkpoint does not yet assert a completed boundary audit.

The original-coordinate denominator obstruction is explicit: after substituting
w=(xy-1)/x^2, P has pole order 6 and Q pole order 8 along the affine line x=0.
Consequently this is NOT a polynomial Keller pair and NOT a JC2 counterexample.
The purpose is to test the surviving finite-image geometry, unlike P2's
identity-map control whose selected E was contracted to target infinity.

The next calculation is the full forced boundary cluster and its principal-part
and escaping-branch dictionaries, followed by a precise source-realization test.
