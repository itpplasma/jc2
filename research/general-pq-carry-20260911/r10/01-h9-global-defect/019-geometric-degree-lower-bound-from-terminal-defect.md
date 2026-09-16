# RETRACTED: naive geometric-degree sum over terminal B-roots

Status: **REFUTED inference**, recorded immediately after adversarial cover audit.
Do NOT use the earlier claimed bound `mu_geo >= D*deg B`.

## False step

The earlier version argued that the `I=deg B` simple roots of the terminal
B-polynomial give I distinct points of the ORIGINAL global defect normalization,
each with cusp-parameter pole order D, and therefore contribute total degree
`I*D`.

That implication is false without a deck/orbit computation. The radial terminal
chart

    x=A(t)+z*t^R, y=t^(-H)

is a finite field cover of the original source plane. Distinct radial roots can
be permuted or identified after restriction to the original function field.
If w is one radial valuation and v its normalized restriction, with chart
ramification index e_chart, then for every original-field element f

    w(f)=e_chart*v(f).

In particular

    v(s)=-D/e_chart,   v(y)=H/e_chart,

not necessarily `-D,H`. Counting every radial root before quotienting by the
actual deck/ramification orbit is exactly the forbidden cover-bookkeeping
mistake identified in the earlier R8 contact-degree-budget work.

## What survives

For any one terminal B-root, its radial valuation restricts to a genuine
original boundary valuation with

    v(s)<0,    v(y)>0.

This is enough for the corrected qualitative theorem in note 018: its defect
normalization component cannot map onto all of A^1_s, hence it omits a finite
cusp value. No sum over roots is needed.

A quantitative degree budget must instead use actual distinct ORIGINAL
valuations, or sum an entire cover fibre and divide by the proved cover degree,
as in `r8-h9-contact-degree-budget-gpt-6-astra-pro-20260916.md`. No replacement
universal numeric inequality is claimed here.

## Route decision

PIVOT away from this naive degree sum. Continue with the finite asymptotic-value
consequence of 018 and with exact nonproper-value/marked-source constraints.
The false bound is retained in history only as a hostile control against future
double counting.
