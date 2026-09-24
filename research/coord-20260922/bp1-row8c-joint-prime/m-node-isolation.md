# Does the split source force M's node to be isolated?

Status: **OPEN for an actual original-plane Keller source.** The local curve
and normalizer data do not force isolation. An exact source-local finite-cover
model below realizes a second index-three component through M's node while
preserving the two “(2,3)” prime vectors and a full local Jacobian identity.
It is not a global polynomial map from A2, so it does not refute a further
argument using global original-plane polynomiality.

## Target theorem and closest control

The reviewed `C_20260923_ROW8C_NODAL_E3_PERIPHERAL_ACTION`
(`INDEPENDENT-PASS-WITH-SCOPE`) assumes M's global degree-(2,3) image curve
has an ordinary node isolated from every other component of the complete
nonproper divisor. Under that hypothesis, residue degree one and e=3, and the
component's exact positive knot-peripheral weighted-fibre marking, it proves
`rho(h)|S_M = rho(m)^4|S_M = rho(m)|S_M`. Its proof and review explicitly do
not cover a second component through the node.

The closest hostile control is `R25_TARGET_ONLY_NODE_MEETING_CONTROL`
(`REFUTED-TARGET-ONLY`; exact-control note
`research/r25-terminal-algebraization/12-chau-bezout-node-meeting-control.md`).
It gives distinct rational nodal cubics of projection degrees (2,3), the same
point at infinity, and a second component through both normalization branches
of the selected node. The exact budgets close: affine intersection 5, infinity
intersection 4, total 9=3*3; the selected conductor degree is
`2*delta+I_aff=7`. This kills curve-only Bezout/conductor isolation. Its graph
boundary is explicit: it is not an original Keller map, and the same-map
consequence remains open.

## Same-normalizer local cover control

Use M's exact image curve

    W0: f0(P,Q)=Q^2-P(P+1)^2=0,
    (P,Q)=(w^2,-w^3-w).

For any c not in `{0,2,-2}`, transform the R25 second curve to these same
target coordinates:

    W1: f1(P,Q)=(i Q-c(P+1))^2+P(P+1)^2=0,
    (P,Q)=(w^2,-w^3-w-i c(w^2+1)).

Both are distinct irreducible nodal cubics with projection degrees (2,3);
W1 passes through M's node `(-1,0)` at its two normalization parameters
`w=+i,-i`. Its restrictions have exactly the coefficient form allowed for
N by the split application: P is monic quadratic, Q has leading coefficient
-1 and arbitrary lower terms. Thus the split theorem's known restriction and
same-coordinate degree data do not exclude node incidence.

Now take the connected cubic extension

    K = C(P,Q)(z),             z^3 = f0(P,Q) f1(P,Q),

and let `pi:Y -> A2_(P,Q)` be the normalization. The extension is irreducible
because the valuation of `f0*f1` at W0 is one. At the generic point of W0,
`z^3 = (local parameter)*(unit)`, so there is one prime M over W0 with
`(e,f)=(3,1)`; likewise there is a distinct prime N over W1 with `(e,f)=(3,1)`.
Both are in the same connected finite normalizer Y, and W1 contains the node
of W0. The projection vectors are `(n_P,n_Q)=(2,3)` on both primes. Thus the
model matches the split result's per-prime `(e,f,n_P,n_Q)` data; with `a=1`
their root contributions are exactly `(2,3)` each. Their image curves are not
isolated from one another.

On `X=pi^{-1}(A2 \ (W0 union W1))`, pi is finite etale. Its pulled-back form
`omega=pi^*(dP wedge dQ)` is nowhere zero. In local analytic source
coordinates chosen so `dx wedge dy=omega`, one has the exact full local
identity `J_xy(P,Q)=1`. Along the generic ramification divisors the pulled
back form has order `e-1=2`, matching the split first-free index-three
volume order. Thus neither local etaleness/full-J nor the same-normalizer
e/f/projection data alone force node isolation.

This is an exact **source-local** control, not a global Keller pair. It
realizes one connected normalizer, both index-three/residue-one primes, their
exact image parametrizations, and the full Jacobian identity in local
analytic source coordinates. It does not construct global polynomial source
coordinates `(x,y)`, the original E chart with its one common divisor and two
specified centres, or the whole polynomial coefficient tower. Accordingly
it shows that the same-normalizer local ramification and full-J data do not
force isolation, but leaves open whether global polynomiality plus the
literal split E face rules this model out.

## First remaining source-level implication

To invoke the reviewed nodal transport on the actual M, one still needs a
same-source theorem proving that the actual N image (and every other active
component) avoids `(-1,0)`, or a revised nodal transport theorem handling
intersections. The split result's exact D0 allocation says M and N are the
two distinct primes in the same Y and exhaust `(4,6)`; it does not constrain
where `W_N` meets `W_M`. The target control and local cover show why root
vectors, curve degrees, common infinity, conductor totals, and local
meridian cycle types are not enough.

Even if actual-source isolation is proved, the nodal theorem has a separate
marking hypothesis: identify the component's positive knot-peripheral
weighted fibre with the fibre used by the consumer. Neither this local model
nor Q54 supplies that map.

Original carrier: the literal split E face on one original-plane Keller
source. Two-dimensional information: the full Keller form fixes e=3 on both
same-normalizer primes; the nodal theorem's additional geometric premise is
isolation of M's node. Consumer: applying the reviewed nodal peripheral
transport to M. Result: local non-isolation is compatible with all known
prime and meridian data; actual-source isolation and fibre marking remain
open. No global Keller example or JC2 consequence is claimed.
