# Sol cross-review: localized B0 adjunction-sign control

20 September 2026. **PASS WITH EXACT SCOPE.**

Sol independently replayed the control in B0/49. In

    R=C[x,y,x^(-1),(x^2+1)^(-1)],
    z=x^2+1, h=xy-1,
    P=z^2, Q=z^3+h/(4*x^2*z),

one has `P_x=4xz`, `Q_y=1/(4xz)`, and therefore `J(P,Q)=1`. Writing
`T=Q^2-P^3`, exact factorization gives

    T=h*(z^2/(2*x^2) + h/(16*x^4*z^2)).

On `h=0`, use `x=t`, `y=t^(-1)`. Then
`eta=dx/(partial_y h)=dt/t`, while
`H|_{h=0}=(t^2+1)^2/(2t^2)`. At `t=0`,

    ord(eta)=-1, ord(H)=-2,
    ord(eta)-ord(H)=1.

The point is a clean finite point with `z=1` and ramification index two. The
control therefore exactly defeats the proposed adjunction sign while
preserving `J=1`.

The denominators in `Q` and the Laurent source are essential. This is not a
polynomial `A^2` Keller counterexample and does not test literal RNS support;
it only rules out a boundary/divisor-only proof of the sign.
