# The exact remaining descent implication and its Sol corollary

Date: 2026-09-16. Status: AUTHOR PROOF for the equivalence and conditional
corollary; **the implication from the complete marked system is OPEN**.
Use the notation and embedded fields of note 02.

## 1. Necessary and sufficient rational descent criterion

Let L=C(x,y) be the ORIGINAL source field, with its specified embedding in the
terminal completion, and let L^V denote its constant field. Write H/D=H0/D0
in lowest terms. Then the following conditions are equivalent:

(A) The normalized formal eigenfunction Yhat belongs to L.

(B) There is phi in L^V whose terminal residue is R0^H0, and

    phi/r^H0 is a D0-th power in L.                  (1)

The constant phi must have terminal order zero; this also follows automatically
for every nonzero V-constant by the leading radial derivation.

Proof. From (A), let phi=Yhat^D0 r^H0. This is V-invariant and its residue is
R0^H0. Conversely, the residue map on V-constants in the completed field is
injective by note 02. Thus a phi as in (B) must equal R0(Z)^H0 in that field.
Take a root Y in L of (1). Valuation gives ord_tau(Y)=H. Its leading coefficient
has D0-th power 1, hence is a scalar root of unity; rescale Y to leading
coefficient 1. Differentiating (1) gives VY=-(H/D)Y. Formal uniqueness identifies
it with Yhat. QED.

This identifies two separate issues: the finite angular invariant must descend
to L, and the remaining Kummer root must descend there. For D0=1 only the first
issue remains. No fraction-field span, extension of L, or changed deck field
is admitted in (B).

Equivalently, the actual embedding of the finite field K(Yhat) in the terminal
completion must factor through the actual embedded field L. An abstract
isomorphism of finite extensions or completed fields is not sufficient.

## 2. Explicit conditional Sol corollary

Retain the exact hypotheses and review status of Sol note 08. After generic
target translations, use the corresponding translated P,Q,V and mapped source
marks; do not claim that every individual coefficient-zero mark is unchanged.
Its invariant-field input states

    L^V=C(zeta),                                      (2)

and its mixed-passport theorem states

    R0^q notin C(psi),       every integer q>0.        (3)

If the complete marked terminal system implied (A), the invariant

    phi=Yhat^D0 r^H0

would be in C(zeta) by (2). Taking its terminal residue would put R0^H0 in
C(psi), contradicting (3).

**Conditional corollary.** Under the reviewed/quoted radial routing and Sol
inputs, a proof that every actual complete marked terminal state satisfies
(A), or equivalently (B), excludes every routed terminal nonautomorphism.
Combined with the corresponding all-corner assembly, it excludes the original
Keller nonautomorphism. This is the requested composition, but its globalization
premise has NOT been discharged by this packet.

The author proofs of finite algebraization do not discharge (A): the exact
controls give counterexamples when original source polynomiality is omitted.
Do not close H9, H10, the inverse theorem, or the Lean theorem on the strength
of this conditional corollary.

## 3. Stronger sufficient repairs that were examined

### Finite normalization and an everywhere unramified lattice

Let B be the normalization of C[x,y] in L(Yhat). In characteristic zero this
is a finite integral algebra. A sufficient genuinely global extra hypothesis
is that Spec B -> A^2_C is etale everywhere. Being connected and a finite etale
cover of the simply connected complex affine plane, it then has degree one.
Thus Yhat belongs to L.

The unramified condition is NOT proved by polynomiality of the Keller frame.
The normalized extension is an additional cover, not the original Keller map.
Regularity of d_P,d_Q on C[x,y] does not automatically extend them regularly to
B. Ramification can produce poles in their extensions. This is precisely the
extra stable-integral-lattice assertion that would have to be supplied, at all
actual finite and infinity places with the correct different bookkeeping.

### Finite-dimensional jet approximation

A valid sufficient criterion is the following. Choose a finite-dimensional
C-vector space W of rational source functions in L with a common bounded pole
divisor. Suppose that for every N there is w_N in W with

    w_N-Yhat in tau^N C(z)[[tau]].                  (4)

The solution sets in W of these increasingly many affine linear jet conditions
are nonempty nested affine subspaces. Their dimensions eventually stabilize,
so the subspaces eventually coincide. Their intersection is nonempty. An
element of that intersection has exactly the expansion Yhat and gives (A).

This proves the criterion without assuming termination of V-iterates. What is
missing is a uniform finite-dimensional W actually supplied by all source
marks. Fixed-V degree growth explicitly prevents using termination as a
substitute for such a bound.

## 4. Exact handoff, not a hidden axiom

The universal implication still requiring proof is:

    all literal original polynomial-source and endpoint/moment marks
        => the embedded finite field K(Yhat) factors through L.

A weaker intermediate target sufficient to combine with Sol is:

    all those marks => a phi in L^V with residue R0^H0.

This alone contradicts (2)-(3), so it could exclude the terminal state without
proving the Kummer-root part of (B). It is not established here. The algebraic
angular lift of note 02 is a concrete, finite object on which to formulate a
stable-lattice, different, or source-marked descent proof; merely observing that
it exists is not the missing proof.
