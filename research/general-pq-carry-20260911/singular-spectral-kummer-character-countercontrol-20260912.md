# Conductor gluing does not kill an endpoint Kummer character

12 September 2026. EXACT HOSTILE CONTROL; independent review pending. Original
unrestricted plane JC2 remains OPEN.

This strengthens the singular spectral obstruction. Conductor membership,
endpoint-supported divisor data, and a separate source action still do not
force descent from a normalized singular spectral curve to its base field.

## Exact cusp family

Use the cuspidal spectral curve

    C: v^2 = x^3,
    normalization: x=s^2, v=s^3,
    A=C[s^2,s^3] subset C[s].

The conductor is s^2 C[s]. For every odd m >= 3, put W_m=s^m. Then

    W_m^2=x^m,
    W_m in s^2 C[s] subset A,
    div(W_m)=m[0]-m[infinity].

Thus the class is glued into the singular spectral ring and its divisor is
supported only at the two endpoint places. Nevertheless the Kummer involution

    sigma(s)=-s

has nontrivial projector

    Pi_1(W_m)=(W_m-sigma(W_m))/2=W_m.

So conductor gluing plus endpoint divisor support does not imply membership in
C(x), even when the element is already regular in the singular spectral ring.

## Separate source action

For any odd source degree beta, take

    x=z^beta,  z=t^2,  s=t^beta.

The source action t -> zeta*t with zeta^beta=1 fixes s, x, and W_m. The
independent involution t -> -t sends s and W_m to their negatives. Hence the
source character can be trivial while the Kummer character remains nontrivial.
The two actions are distinct because beta is odd.

## Scope and non-claims

This is an exact singular-curve control, not a Keller pair or a JC2
counterexample. It falsifies only the proposed replacement

    endpoint-supported divisor + conductor gluing + source invariance
    => trivial Kummer character.

A valid two-ended spectral theorem needs an additional pole budget, degree
inequality, affine-plane membership condition, or character-coupling equation.
The existing smooth-Picard shortcut remains invalid on singular curves.

Replay: `check_singular_spectral_kummer_character_countercontrol.py`.
