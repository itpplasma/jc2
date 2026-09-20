# Astra 16: all-fibre localized survivor (AUTHOR-DERIVATION)

Base: `05274c1a0d025e72f4be21c1df5066841853cd7f`. No review or CAS claim is
made here. This packet is a countercontrol for the E/C0 moment-vanishing
bridge, not a JC2 counterexample.

## Candidate mechanisms tested

1. A degreewise polynomial homotopy need not preserve the complete
   infinity-filtered complex. In the reviewed quartic control, the witness
   `g=x^14 y^4+3 x^24 y^7` has two terms of valuation `4` whose sum has
   valuation `9`, while the required bound is `7`; the source Euler operator
   lowers the cancelled valuation back to `4`.
2. All-fibre smoothness, irreducibility, finite freeness and saturation do not
   force the nonflat moment to vanish in a localized source.
3. The whole-source Euler characteristic is only an unweighted ledger; it can
   equal one while the weighted moment remains nonzero.

## Exact localized control

Let `H(q)=q^5-q`, `t=u^2-H(q)`, `psi=u-q^2+1`, and

    U = Spec C[u,q,u^{-1},psi^{-1}].

The finite normalizer over `C[t,q]` is `C[u,q]`, with
`u^2=t+q^5-q`. Put `x=u^{-1}`, `y=-2u^3q`; then

    Q=q=-x^3 y/2,
    P=t=x^{-2}+x^15 y^5/32-x^3 y/2,
    dP wedge dQ = dx wedge dy.

Thus the localized map has exact Jacobian one, but `P` has a genuine source
pole and the source is not `A^2`.

Every closed `P`-fibre is smooth and irreducible before deleting `u=0` and
`psi=0`; the generic completion has genus two, five `u=0` points, five
`psi=0` points, and one infinity point. The witness

    g=q^2/u^2 = x^8 y^2/4

lies in the complete finite/infinity bounded module. At the `u=0` branches,
the weighted moment is

    Lambda(g) = -2 sum_{H(alpha)+t=0} alpha^2/H'(alpha)^2.

At `a^4=1/5`, `t_a=-H(a)`, the collision residue is

    Res_{t=t_a}(Lambda(g) dt) = 2 a^2/H''(a) = 1/(10a) != 0.

Hence no nonzero base multiplier kills this defect. The deleted source has
units `C^* u^Z psi^Z`, so it is not `C[x,y]`; over `u=0` it has no retained
sheet. Its Euler characteristic is nevertheless one because the two deleted
lines intersect in two points.

## Strongest surviving statement and boundary

The localized example falsifies the adapter

    all-fibre smoothness/irreducibility + finite-free saturation
    + Euler characteristic one  =>  Lambda(g)=0.

The first unsupported whole-plane implication remains:

    absence of nonconstant units plus retained-sheet constraints
    => every complete weighted moment class vanishes.

No equation here connects that polynomial-plane condition to the moment. The
control has not been promoted to an actual `C[x,y]` Keller source and does not
establish any counterexample.

## Finite Luna checks

Verify the Jacobian identity, all-fibre irreducibility/smoothness, all three
boundary sectors and valuations, the collision residue, and the unit group.
Check separately that the missing `u=0` branches are not retained; this is a
scope distinction from the actual-source record.

**Verdict: CENTRAL IDEA FALSIFIED, WITH USEFUL SURVIVOR CLASS.**
