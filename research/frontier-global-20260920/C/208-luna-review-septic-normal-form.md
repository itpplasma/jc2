# Independent proof audit — the (3,7) two-A4 normal form

## VERDICT

PASS (scoped to the stated affine curve). The finite normalization, critical
parameter normalization, derivative quotient, two local A4 conditions, and
quadratic target shear are all correct. The displayed septic is one
polynomial-triangular target orbit for every irreducible affine
degree-(3,7) parametrized curve with two distinct finite A4 branches. This
does not audit the marked-source exclusion.

## REVIEWED SCOPE

Frozen packet:
codex-septic-two-a4-normal-form.md
SHA-256 5e15f0c0dfdb42eb460fac2d30340f036877292042ce71abaef35f2a2109d432.

No repository files were changed or promoted. The packet explicitly concerns
an affine curve; projective infinity is not used. The exact source transport
and the model's local A4 checks were audited independently, not by analogy
with the quintic packet.

## FIRST BAD BRIDGE

None remains in the stated affine scope. The only necessary scope reading is
that both A4 points are finite affine points, as the packet says. The
projective closure has a separate one-place infinity branch of local
exponents (4,7), but the proof never treats it as one of the two A4 points.

## EVIDENCE — BIRATIONAL FINITE NORMALIZATION

For polynomial degrees 3 and 7,
[C(t):C(p)] = 3 and [C(t):C(q)] = 7. Therefore the degree of
C(t)/C(p,q) divides gcd(3,7)=1. The parametrization is birational onto its
irreducible affine image. Since t satisfies a monic cubic after normalizing
the leading coefficient of p, C[t] is finite over C[p,q]; A1_t is the
finite affine normalization.

Each finite unibranch A4 point has one normalization preimage. At such a
point the parametrization differential vanishes, so p'=q'=0. The two
distinct preimages exhaust the two roots of p', which are simple. An affine
parameter change sends them to 0 and 1, and target scaling/translation makes

    p=t^3/3-t^2/2,       p'=t(t-1).

After scaling the second target coordinate, q has leading coefficient one.
Exact division at the two simple roots gives

    q'=p' B,              deg B=4,       leading coefficient B=7.

## EVIDENCE — THE A4 CONDITIONS

At a simple critical point c, write h=t-c. After subtracting the tangent
term B(c)(p-p(c)), the first possible non-tangent term is

    p''(c) B'(c) h^3 / 3.

A nonzero cubic term gives characteristic exponents (2,3), hence A2. Thus
an A4 branch forces B'(c)=0. Conversely, the explicit normalized model below
has nonzero order-five transverse term at both points, so the forced
conditions do not hide a higher singularity.

Because B' has degree three and leading coefficient 28, vanishing at 0 and 1
gives, for one constant beta,

    B' = t(t-1)(28t+beta).

Integration gives

    B = 7t^4 + (beta-28)t^3/3 - beta*t^2/2 + c.

This is the complete freedom: no coefficient is omitted.

## EVIDENCE — EXACT QUADRATIC SHEAR AND MODEL CHECK

Replace q by q - (beta/2)p^2 - c p. Its derivative quotient is

    B - beta*p - c = 7t^4 - 28t^3/3.

Integrating and removing an additive constant gives exactly

    q0=t^7 - 49t^6/18 + 28t^5/15.

The target map (u,v) ↦ (u, v-(beta/2)u^2-cu-e) is triangular, has constant
Jacobian one, and has a polynomial inverse. Since p^2 has degree six, it does
not alter the degree-seven leading term.

At t=0, p has order two and q0 starts with (28/15)t^5, so the branch is A4.
At t=1+h, put u=p(1+h)-p(1). Direct expansion gives

    q0(1+h)-q0(1) + (7/3)u - 14u^2
       = (28/15)h^5 + O(h^6).

Thus both branches have multiplicity two and first odd characteristic
exponent five: they are A4, not higher cusps. The coefficient is nonzero.

The relation to the supplied explicit member is also exact:

    qF = q0 + (57/2)p^2 - 2p - 2,

with qF as stated in the packet. This is the inverse lawful triangular shear,
not a numerical or finite-enumeration identification.

## EXACT SOURCE TRANSPORT

Postcomposing a Keller map by this target polynomial automorphism preserves
the nonzero constant Jacobian up to its determinant, the function-field
degree, and properness/nonproperness of each source point. Hence it transports
the complete nonproper set exactly. Affine reparametrization only relabels
the normalization. The packet correctly leaves the single-component,
marked-source, local-group, and Euler interfaces to separate arguments.

## CONDITIONAL SUFFIX THAT SURVIVES

The full geometric adapter survives: every curve in the stated affine
degree-(3,7), two-finite-A4 scope is in the orbit of the displayed septic.
The result is algebraic and does not need enumeration or a universal
fixed-stratum group theorem.

## UNNECESSARY DEPENDENCIES

No SIROCCO group, marked meridian, Euler calculation, or finite rigidity table
is needed for this normal-form classification.

## NON-CLAIMS

This report does not prove source-Euler exclusion, completeness of a
nonproper component, absence of other singularities, or any statement about
the projective infinity branch beyond its exclusion from the hypotheses.

## REOPENING CONDITION

Reopen only if the intended claim includes an A4 at infinity, non-affine
singularities, or a target map outside the polynomial triangular
automorphism class; those require a separate adapter.
