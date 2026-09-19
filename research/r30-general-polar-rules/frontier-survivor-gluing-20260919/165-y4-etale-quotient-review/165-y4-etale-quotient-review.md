# Y4 literal finite-etale quotient control review

20 September 2026. **PASS WITH SCOPE.** This is a fresh Luna Max audit of
the uncommitted literal Y1 finite-algebra control at current
main@bffde657. It checks the polynomial relation, discriminant/resultant,
localized rank-three algebra, irreducibility, nonsquare discriminant, and
the exact scope of the proposed S3 quotient.

## Frozen inputs and replay

The reviewed files were:

| input | SHA-256 |
|---|---|
| 164-y1-etale-quotient-control.md | fcf4272dcfcf1ce4f09370a114d9def8c67139ccf7f93c1b581a43038bb37789 |
| check_y1_etale_quotient_control.py | 98560f8e90d6156885ac31cbe958a78678c11a863edf661106c8bbffec915e41 |
| y1-etale-quotient-control.json | 86874f7cc31a23435a256bc702a5249baa9d4f5e1e3851fa6fbadfe7835a9509 |

Replay command:

    PYTHONDONTWRITEBYTECODE=1 python3 \
      research/r30-general-polar-rules/frontier-survivor-gluing-20260919/164-y1-etale-quotient-control/check_y1_etale_quotient_control.py

Replay result: PASS_EXACT_LITERAL_Y1_FINITE_ETale_S3_CONTROL_WITH_SCOPE.
The checker reported Python 3.14.6 and checker hash
98560f8e90d6156885ac31cbe958a78678c11a863edf661106c8bbffec915e41.
The checker rewrote the receipt to the recorded hash above. No PLAN,
proof-graph, route-ledger, or frozen/status file was edited.

## Verdict

**PASS WITH SCOPE.** The literal source calculation is correct and supplies
an exact source-linked finite-etale degree-three control. The mathematical
irreducibility and Galois-group arguments in the note are valid, although
the executable checker records their elementary certificate data rather than
formally proving those two field-theoretic implications.

The result is deliberately non-Keller. It cannot be used as a hypothetical
Keller common-record, filling quotient, or JC2 obstruction.

## 1. Source relation and nonproper divisor

With P=x and Q=xy^3+y^2-y, eliminating x gives

    F(P,Q;y)=P y^3+y^2-y-Q.

On P not equal to zero, division by P makes F monic in y, so the map is
finite over the target open P!=0. The displayed path

    x=-T^(-1)+T^(-2)+t T^(-3),  y=T

has P tending to zero and Q identically equal to t. Thus every finite point
of P=0 is a nonproper target value. Together these facts establish the
claimed nonproper divisor P=0 for this control.

The direct Jacobian calculation also passes:

    J(P,Q)=3xy^2+2y-1,

so this source pair is not a Keller pair.

## 2. Critical image and finite-etale algebra

Direct exact elimination gives

    disc_y(F)=-h,
    Res_y(F,F_y)=P h,

where

    h=27P^2Q^2-18PQ-4P-4Q-1.

On U=Spec C[P,Q,1/(P h)], P is a unit, so F/P is monic of degree three.
The quotient algebra is finite locally free of rank three with basis
1,y,y^2. The supplied identity

    (A y^2+B y+C) F_y == h mod F

with the displayed A,B,C makes F_y a unit in the quotient over U. Hence
the algebra is finite etale there. This also correctly separates the
nonproper divisor P=0 from the critical-image divisor h=0.

## 3. Irreducibility

The irreducibility argument passes with the following precise
interpretation. Regard F as a polynomial in Q over C(P)[y]:

    F=(P y^3+y^2-y)-Q.

It has degree one in Q and Q-coefficient -1. Any factorization in
C(P)[Q,y] would have one factor of Q-degree zero; that factor would divide
the Q-coefficient -1 and is therefore a unit. Gauss' lemma then gives
irreducibility over C(P,Q) as a polynomial in y. Thus the generic cubic
field is a degree-three field.

The checker’s degree and coefficient assertions are valid behavioral
controls, but by themselves are not a formal irreducibility proof; the
short Gauss argument in the note supplies the missing logical step.

## 4. Nonsquare discriminant and S3

As a quadratic in Q,

    disc_Q(h)=(-18P-4)^2-4(27P^2)(-4P-1)
             =16(3P+1)^3,

which is nonzero. Since h is a squarefree degree-two polynomial in Q over
C(P), it cannot be a square in C(P,Q): a rational square represented by a
degree-two polynomial would have a repeated linear factor (equivalently,
its Q-discriminant would vanish). Therefore the irreducible cubic has
nonsquare discriminant. Its Galois group over C(P,Q) is S3, not A3.
The Galois closure is unramified after inverting P and h, so it gives a
finite-etale Galois cover of U and an exact quotient

    pi_1(U) ->> S3.

The degree-three algebra itself is the natural transitive S3 action; a
generic smooth meridian of h has transposition inertia. This statement is
about the Galois closure/monodromy of this literal control, not an
assignment of paths in the hypothetical Y1 record.

## First unsupported bridge

No algebraic error was found in the control. The first unsupported global
implication remains exactly the one stated by its author:

    actual hypothetical Keller source
      -> source-labelled finite algebra whose branch divisor is contained
         in its nonproper divisor, together with based Gamma/H paths and
         retained labels.

Here h=0 meets P!=0, and the source Jacobian is nonconstant. Thus the
control cannot be transferred to a Keller common record by identification
of notation. It neither supplies H_fill nor proves independence of
different-value Hurwitz transports.

## Nonclaims

This packet does not certify a Keller pair, a JC2 counterexample, universal
source coverage, a filling quotient, or a source-uniform monodromy theorem.
It is a valid source-faithful finite-algebra control and a useful test that
future Y4 arguments must distinguish branch divisors from the nonproper
divisor.
