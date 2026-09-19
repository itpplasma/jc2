# Y1 source-faithful van-Kampen and based-meridian adapter control

20 September 2026. **EXACT SOURCE-FAITHFUL CONTROL; bounded class only.**
This packet gives one complete adapter for an explicitly supplied polynomial
divisor and finite cover. It is not a hypothetical Keller source and does not
fill the unrestricted Y1 common record.

## 1. Literal source, target divisor, and finite cover

Use source coordinates (x,y) and target coordinates (P,Q) with the explicit
polynomial map

    F_3(x,y)=(P,Q)=(x^3,y).

Use the target divisor

    D=V(PQ)=V(P) union V(Q)

and its affine complement

    U=A2_(P,Q)\D=Spec C[P,Q,1/(P Q)].

The preimage complement is

    X_U=Spec C[x,y,1/(x y)],

and the map X_U -> U is represented by the exact finite algebra

    A=C[P,Q,1/(P Q)][x,y]/(x^3-P,y-Q)
      =C[x,x^(-1),y,y^(-1)].

It is finite free of rank three with basis 1,x,x^2. The derivative
3*x^2 is a unit on X_U, and the y-Q factor is etale, so this is a genuine
finite etale cover of the specified target open. The source boundary labels
are explicit:

    E_P: x=0 over P=0, transverse index 3;
    E_Q: y=0 over Q=0, transverse index 1.

These are labels for this supplied cover only. They are not asserted to be
missing divisors of a Keller normalization.

The Jacobian of the full polynomial pair is 3*x^2, so the control is
deliberately non-Keller. Its purpose is to test the source-to-group adapter,
not to provide a JC2 example.

## 2. Exact van-Kampen presentation

Take basepoint b=(1,1) in U. Let a and b be the positive meridian loops

    a(t)=(exp(2*pi*i*t),1),
    b(t)=(1,exp(2*pi*i*t)).

The complement is literally (C*)^2, so its fundamental group has the
presentation

    Gamma=<a,b | a b a^(-1) b^(-1)=1> = Z^2.

For the projective compactification, add the line at infinity and let c be
its oriented meridian. The standard line-arrangement relation is

    a b c=1,

so c=(a b)^(-1). This is the complete affine infinity relation for this
coordinate-divisor control; no target-only permutation record is being
used.

## 3. Based cover action and subgroup

At the basepoint the three sheets are x=1, omega, omega^2. The monodromy
representation is the exact map

    rho(a)=(0 1 2),    rho(b)=1,    rho(c)=(0 2 1).

It is transitive. The source subgroup is

    H=pi_1(X_U)
     =<alpha,beta | [alpha,beta]=1>
     =<a^3,b> inside Gamma,

with index three. The three coset representatives are 1,a,a^2. The lift
of a from sheet 0 ends on the next sheet, so only a^3 is a based closed
lift; the lift of b is closed on every sheet.

The source-labelled based meridian words are therefore

    E_P: alpha = a^3,   ramification index 3;
    E_Q: beta  = b,     ramification index 1.

The target projective relation is a*b*c=1, with c=(a*b)^(-1). But c has
the nontrivial three-cycle monodromy (0 2 1), so it has no based closed lift
to this degree-three cover. Independently, the source subgroup has the formal
lattice relation

    gamma=(alpha beta)^(-1) = a^(-3) b^(-1).

This gamma is not the lift of c. Calling it a source infinity meridian
requires a separate projective compactification and preimage-boundary
calculation. The finite-boundary words above are obtained from the explicit
loops and exact covering equations, not selected from an anonymous
permutation action.

## 4. What the certificate demonstrates

This is a complete source-faithful record for the bounded coordinate-divisor
class:

    polynomial source map + explicit D
      -> exact finite etale algebra
      -> explicit basepoint and meridians
      -> van-Kampen presentation and infinity relation
      -> monodromy action
      -> actual subgroup H
      -> based finite-boundary words and local indices.

The checker verifies the polynomial pullback, finite rank, etale units,
presentation relation, transitive monodromy, coset action, subgroup index,
based finite-boundary meridians, and the distinction between the non-closed
target infinity meridian c and the formal source-lattice word gamma. It also
checks that the source pair is non-Keller and records this as a mandatory
scope boundary.

The construction is intentionally simple: it proves that a source-faithful
adapter is executable once the divisor equation and finite cover are
actually supplied. It does not claim a general algorithm for an arbitrary
singular polynomial divisor.

## 5. Exact missing input for the unrestricted Y1 record

For an actual hypothetical Keller source, the unresolved adapter is the
construction of the same data from its actual nonproper divisor:

    (P,Q), D, and the open embedding X -> Y
      -> a certified plane-curve van-Kampen presentation of A2-D,
         including infinity relations,
      -> actual finite-cover monodromy and sheet/basepoint choice,
      -> factorization of F^(-1)(D) with retained/missing labels,
      -> paths from the common basepoint to each generic boundary meridian,
      -> the resulting words in H.

The current control does not show that the nonproper divisor of a Keller map
is a normal-crossings coordinate divisor, nor that its finite normalization
cover has a Kummer form. Those are precisely the additional source inputs
needed before this bounded adapter can be generalized. The literal Y1
non-Keller S3 control is not substituted for them.

## 6. Nonclaims

No Keller pair, JC2 counterexample, hypothetical Keller common record,
universal H_fill quotient, or source-uniform van-Kampen theorem is claimed.
The source boundary labels here are not Y1 missing-divisor labels. The result
is an exact source-faithful adapter/control and a precise blocker for
generalization.

## Replay

    PYTHONDONTWRITEBYTECODE=1 python3 \
      research/r30-general-polar-rules/165-y1-source-record-adapter/check_coordinate_kummer_vankampen_adapter.py

Expected status:

    PASS_EXACT_SOURCE_FAITHFUL_COORDINATE_KUMMER_ADAPTER_WITH_SCOPE
