# B0 — The special cancellation polynomial is primitive

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.** B0 remains OPEN.

Let

    T=Q^r-beta^r P^s

for a polynomial Keller pair. Packet 26 proves that the critical locus of T is
the finite fibre P=Q=0. This packet shows that the generic fibre of T is
connected.

## 1. General theorem

**Theorem 24.** Let f in C[x,y] be nonconstant. If the affine critical locus

    V(f_x,f_y)

is finite, then f is primitive: its generic fibre is connected.

Equivalently C(f) is algebraically closed in C(x,y).

### Proof

Let K0 be the relative algebraic closure of C(f) in C(x,y). It has
transcendence degree one over C. The corresponding curve is dominated by A2,
hence unirational; over C every unirational curve is rational. Thus

    K0=C(R)

for some rational function R.

Let B be the integral closure of C[f] in K0, intersected with the polynomial
source:

    B=K0 intersect C[x,y].

It is a normal finitely generated C-domain of dimension one, and f gives a
finite morphism Spec B -> A1 after the usual normalization in the finite
field extension.

The unit group of B is C*: any unit of B is a unit of C[x,y]. A normal rational
affine curve has coordinate ring C[z,1/g(z)] after choosing a coordinate on
its smooth projective completion P1. If more than one point is removed, this
ring has a nonconstant unit (a ratio of linear factors supported on removed
points). Since B has only constant units, exactly one point is removed.
Therefore

    B=C[R0]

for a polynomial R0 in C[x,y] after a Mobius change of the rational generator.

Because f belongs to B,

    f=h(R0)

for some h in C[t]. If deg h>1, choose a root c of h'. The nonconstant
polynomial R0-c has a nonempty affine zero curve over C. Along that entire
curve,

    df=h'(R0)dR0=0,

so f_x=f_y=0. This contradicts finiteness of the critical locus. Hence h is
linear, K0=C(f), and f is primitive. QED.

### Algebraic boundary

The only geometric input above is the standard one-dimensional normalization/
Luroth fact that a normal rational affine curve with no nonconstant units is
A1. A reviewer may replace the paragraph by an exact cited theorem if
preferred. No Jacobian-conjecture statement is used.

## 2. Application to the RNS cancellation

For

    T=Q^r-beta^r P^s,

packet 26 gives

    (T_x,T_y)=(P^(s-1),Q^(r-1)).

Since J(P,Q)=1, P=Q=0 is a finite set. Therefore the critical locus of T is
finite, and Theorem 24 gives

    BOXED: T is primitive.                               (1)

This holds before choosing the generic-centred fibre and does not use B0/01's
central-corner theorem.

## 3. Consequences for fibre topology

The generic smooth affine fibre of T is connected. All affine critical points
lie in the single critical value T=0, and in a generic-centred RNS frame their
total Milnor number is exactly

    mu(r-1)(s-1).

Any additional bifurcation values of T must therefore come from infinity.
Suzuki-type Euler formulas may be applied in the primitive form without an
extra generic-component factor.

The zero fibre may still be reducible even though T is primitive. No
irreducibility of T itself or of T=0 is asserted.

## 4. Exact next interface

Let B_T be the finite bifurcation set of T. The affine critical contribution
is concentrated at zero. Thus a closing topology-at-infinity argument may aim
to prove that the RNS support forces no irregular value other than zero.
If that were proved, the standard one-critical-value classification/Suzuki
formula would apply directly to this primitive T.

This packet does NOT prove that absence of additional irregular values. The
reviewed negative-face rational times explicitly show that infinity can carry
nontrivial structure, so it must be analyzed rather than ignored.

## 5. Review obligations

1. Verify the relative algebraic-closure/normalization construction without
   assuming f proper.
2. Check that B units are constant because B is a subring of C[x,y].
3. Rebuild the normal rational affine curve => C[R0] step, including the
   one-puncture argument.
4. Verify that every nonconstant R0-c has a nonempty affine curve and hence
   deg h>1 creates a positive-dimensional critical locus.
5. Apply packet 26's gradient ideal without importing its unreviewed toric
   defect claims.

No CAS/gate/Lean or independent review is claimed.