# Luna Max review: affine-line fibre components

Reviewer: Luna Max, 20 September 2026. Frozen base:
9b89b98586f34a1c36e70f5a2b81b1e876633d99.

Reviewed packet hashes:

- P-INV-B-fibres-1:
  ddc68606cb41e079aa0d57d28374c5545fb11c453e347191fa8fb80f00a1ad61
- mathematics verifier:
  5a3913a762b8932d006660ace0e4fbb4390de9b1483f9966dceddaf5c6268ce0
- replication verifier:
  49be4de9b139204211392d4ea092467bd30f463ae59aed8ae5c8812877d8859e
- INV-D-6 companion:
  01b521e1b383ca46d518b332f3ac71308fa8f366484792f9b1459fd5ffa54a52

## Verdict

**PASS WITH SCOPE.** The component theorem is valid for a polynomial Keller
pair, conditional only on the stated characteristic-zero
Abhyankar--Moh--Suzuki rectification theorem:

> If an irreducible component C of a fibre P=c is isomorphic to A1, then
> Q|_C is an affine-linear isomorphism, C has one puncture, that puncture is a
> pole of Q of order one, and E_C=0.

The disjoint-union-of-lines consequences pass with the packet's explicit
Chau/Jelonek hypotheses: every component restriction is an isomorphism, the
escape contribution is zero, and either the generic degree equals the number
of lines or the target line P=c is itself a nonproper component. The
counterexample corollaries remain conditional on the imported theorem-level
literature entries named by the packet. This packet is a passport constraint,
not a JC2 proof.

## Independent proof reconstruction

Since dP is nowhere zero, every fibre is smooth and reduced, and each
irreducible component C is closed in A2. If C is abstractly A1, its
coordinate ring is C[t], so the closed embedding C -> A2 is rectifiable by
Abhyankar--Moh--Suzuki. After a source automorphism and a scalar rescaling of
Q, take C={x=0} and J(P,Q)=1.

Write P-c=x^k G with x not dividing G. If k>=2 then both P_x and P_y
vanish identically on x=0, contradicting the nonvanishing Jacobian. Thus
k=1. Restricting the Jacobian identity to x=0 gives

    1 = G(0,y) Q_y(0,y)

in C[y]. Both factors are units, so Q_y(0,y) is a nonzero constant. Hence
Q|_C is affine-linear and has degree one. Its unique projective puncture is
the pole of order one, so the finite-valued-puncture sum E_C is empty.

The same argument with P and Q exchanged proves the symmetric statement.
For a fibre that is a disjoint union of n affine lines, every component maps
isomorphically by Q, so every target value has n affine preimages. Off a
vertical target component of S_F, the finite-etale generic fibre has mu
points, forcing mu=n. If the full target line P=c is in S_F, finite flatness
of the normalization and the divisorial orders of P-c over its missing
divisors give mu=n+sum_j e_j f_j >= n+1. The packet's imported Chau degree
statement excludes such a vertical nonproper component for a Keller map in
the recorded coordinate frame.

The controls distinguish the load-bearing hypotheses: the nonconstant-Jacobian
map (x,xy^2+y) has the same A1 fibre shape but restriction degree two, while
the Keller controls and the reducible-fibre identity checks pass.

## Exact controls replayed

    python3 research/unblock-round-20260920/packets/P-INV-B-fibres-1-controls.py
    python3 research/unblock-round-20260920/packets/P-INV-B-fibres-1-vertical.py

Both exited zero. The first script checks the Jacobian restriction, randomized
identity rows, affine-line and C-star components, and nonconstant-Jacobian
mutations. The second checks the vertical-line non-Keller control, including
the escaping root and the distinction mu=2 versus the one A1 fibre component.

## Boundary

The review does not independently verify the primary-text statements of
Abhyankar--Moh--Suzuki, Chau 2004, Jelonek, Kaliman, or Suzuki--Ha--Le;
their applicability is exactly the conditional boundary recorded in the
packet. It does not prove that all fibres are affine lines, does not exclude
components with chi(C)<=0, and supplies no unrestricted source-to-fibre
reduction. The first live downstream use is the stated passport filter.

Promotion: INDEPENDENT-PASS-WITH-SCOPE for
UNBLOCK_20260920_LINE_COMPONENTS_CARRY_NO_ESCAPE.
