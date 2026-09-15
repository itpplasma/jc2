# Terminal contact in the radial cover and restriction to the original defect normalization

Status: AUTHOR PROOF for the corrected statements below; the earlier version's
root-counting conclusion is **RETRACTED**. Independent review pending.
Decision: PIVOT within normalization fallback D after an adversarial cover audit.

## 1. Compactification lemma (unchanged)

Let `X` be a connected component of the normalized global defect curve from
`016-global-defect-normalization-as-etale-cusp-pullback.md`. Let

    pi:X -> A^1_s

be its étale cusp-parameter map, and extend it to the finite map

    pibar:Xbar -> P^1_s

of degree `d` on the smooth projective completion.

**Lemma 17.1.** If `pi(X)=A^1`, then `d=1`, `Xbar=P^1`, and `X=A^1` with pi
an isomorphism.

Proof. There is no finite ramification. If the points over infinity have
indices `e_1,...,e_r`, then `sum e_i=d` and the total ramification is `d-r`.
Riemann--Hurwitz gives

    2g(Xbar)-2=-2d+(d-r)=-d-r.

Since the left side is at least `-2` and `d,r>=1`, one gets `d=r=1,g=0`.
QED.

## 2. What a terminal B-root really gives

In the ACTUAL radial cover write

    F=h(z)t^(mD)+lower,
    G=k(z)t^(nD)+lower,
    Delta=t^(mnD)(B(z)+lower powers of t^-1),

with `B=k^m-Lambda*h^n`, `(B,B')=(1)`. For any root alpha of B, putting
`tau=t^-1` gives a unique formal branch

    z=alpha+O(tau).

Also `h(alpha),k(alpha)` are nonzero, and for the global cusp parameter s
satisfying `F=s^m,G=mu*s^n` one has in THIS radial-cover valuation w

    w(s)=-D,       w(y)=H>0.

Let v be the restriction of w to the original source function field, normalized
as a discrete valuation, and let `e_chart>=1` be its ramification index in the
radial cover. Since s and y belong to the original function field,

    v(s)=-D/e_chart,       v(y)=H/e_chart.

In particular `e_chart` divides both D and H; the restricted valuation is an
actual boundary point of the original global defect normalization over
`s=infinity`, with positive pole order of s and positive zero order of y.

This conclusion is all that is needed downstream.

## 3. RETRACTED inference from the earlier version

The earlier version incorrectly asserted that the distinct roots of B give
`I=deg B` distinct boundary points of the ORIGINAL defect normalization, each
with ramification index D. This is not justified: the radial chart is a finite
field cover of the original plane. Deck/ramification orbits can identify
several radial B-root valuations after restriction, and the normalized pole
order downstairs is `D/e_chart`, not D.

This is exactly the cover-bookkeeping issue already warned about by the R8
contact-degree-budget note. Therefore the earlier many-sheet dichotomy and any
numerical consequence obtained by summing all B-roots on the original plane
must not be used.

## 4. Correct qualitative consequence

For EACH radial terminal B-root, its restricted original valuation supplies
at least one connected component X and one point p at infinity satisfying

    ord_p(s)<0,       ord_p(y)>0.

If that component had `pi(X)=A^1`, Lemma 17.1 would make X=A^1_s and p its
unique infinity point. The next note uses the positive order of y to exclude
that possibility. This argument needs only one restricted valuation and is
immune to identifications among different B-roots.

No root count, geometric-degree lower bound, irreducibility or distinctness of
original valuations is claimed here.
