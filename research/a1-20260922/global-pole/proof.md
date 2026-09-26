# Incompatible retained-fiber poles exclude every polynomial mate

22 September 2026. AUTHOR-PROOF; not independently reviewed or promoted.
Worker source revision: `f6a32fc40fafbd32a2098e8617a653afc511c728`.
This strengthens Section 7 of `../frontier-max/proof.md` by removing its
composition ansatz for the second polynomial. It does not extend the first
polynomial to arbitrary admitted Keller sources.

## Exact statement

Over `C`, put

    k=s^2 t+1, p(k)=k(3k-2), v(k)=k^2(k-1),
    P=s p(k), Q0=t/(3k-2)^2.

The polynomial `P` has no critical points and has the exact rational mate
`J(P,Q0)=1`. Nevertheless there is no polynomial `Q in C[s,t]` with
`J(P,Q)` a nonzero constant. This conclusion permits arbitrary degree and
arbitrary form of `Q`.

The carrier is the original retained plane `Spec C[s,t]` of the reviewed
joint-control packet. Its selected smooth boundary and regularity of `Q0`
near that boundary are unchanged. The extra information used here is the
rational constant field of `J(P,-)` and incompatible poles on two retained
components of one fiber. The consumer is the proposed global pole-cancellation
mechanism. The owner of this proof file is the global-pole worker; authoritative
integration remains with the controller.

## Proof

Write `L=C(s,t)` and `D=J(P,-)`. Direct differentiation gives

    D(k)=s^2 p(k)=P^2/p(k),
    Q0=v(k)/P^2, v'(k)=p(k), D(Q0)=1.

Moreover

    s=P/p(k), t=(k-1)p(k)^2/P^2,

so `L=C(P,k)`. These are algebraically independent generators: they generate
the transcendence-degree-two field `L`. On this rational function field,

    D=(P^2/p(k)) partial_k,

and consequently its constant field is exactly `C(P)` in characteristic
zero. Every rational solution of `D(Q)=kappa`, for `kappa in C*`, must
therefore have the form

    Q=kappa Q0+h(P), h in C(P).

Consider the retained irreducible line `L0={s=0}`. Along it, `k=1`,
`P/s=1`, and `Q0=t`; thus `P` has order one and `Q0` has no pole.
If `h` has a pole at zero, `h(P)` has a pole along `L0`, and adding the
regular `kappa Q0` cannot cancel it. Polynomiality of `Q` therefore forces
`h` to be regular at zero.

Now consider the retained irreducible curve

    E={3k-2=0}={3s^2t+1=0}.

Here `s` is a unit, `k=2/3`, and `t=-1/(3s^2)` is a unit. Hence `P`
has order one and `Q0` has a pole of order two along `E`. Since `h` is
regular at zero, `h(P)` is regular along `E` and cannot cancel this pole.
This contradiction excludes every polynomial mate.

For completeness `P` itself has no critical points. Its derivatives are

    P_t=s^3(6k-2), P_s=15k^2-18k+4.

If `s=0`, then `k=1` and `P_s=1`. Otherwise `P_t=0` forces `k=1/3`,
where `P_s=-1/3`. Thus the obstruction is not a critical point of `P`.

## Scope and first missing adapter

A retained pole alone is not an obstruction: `P=s`, `Q0=t+1/s` has
Jacobian one and becomes the polynomial mate `t` after subtracting `1/P`.
The decisive distinction above is the incompatibility of the principal parts
on different retained components of the same `P` fiber.

No argument here produces such an incompatibility for an arbitrary admitted
source. Indeed, for an actual Keller pair its polynomial mate already exists,
so any rational mate differs from that mate by a rational first integral;
an incompatibility must be derived using additional information forced by
the selected missing prime. The W16 boundary chart or the existence of a
rational exact mate alone supplies no such producer.

The monic source-coordinate observation also remains valid but insufficient:
bounded `P` and `x -> 0` imply bounded `y`, by the root bound for a polynomial
monic in `y`. Thus the `u -> infinity` asymptotic locus of the W16 chart
comes from retained points on `x=0`. This identifies a retained locus; it
does not force the same-fiber principal-part mismatch proved above.

No JC2 conclusion, universal A1 exclusion, or new normalizer admission is
claimed. The exact first gap is a source-faithful construction of incompatible
retained-fiber principal parts from an arbitrary selected smooth missing
prime, using the full global Keller identity.

## Arithmetic replay

A direct SymPy differentiation on the original variables `(s,t)` verified
`J(P,Q0)=1`, `D(k)=s^2 p(k)`, `P_s|_(k=1/3)=-1/3`,
`P_s|_(s=0)=1`, `(P/s)|_(s=0)=1`, and `Q0|_(s=0)=t`.
The calculation exited zero on 22 September 2026. The proof of the
all-mate quantifier is the rational constant-field and valuation argument
above, not this replay. No independent review has been obtained.
