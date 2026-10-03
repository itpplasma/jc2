# Pivot: degree-filtered source Jacobian syzygies and marked infinity conductor

Proposed research direction, not an obtained inequality, dispatched campaign,
or newly accepted theorem. Same read base and review boundary as `result.md`.

## Why pivot here

The residual-cover construction loses neither the trace discriminant nor the
positive marked finite defect. Its smaller rank does not preserve the plane
source; the ordered source configuration can acquire nonconstant units.
Do not repeat scalar trace, generic flatness, or degree-drop assertions there.
The repository already rules out merely adding peripheral monodromy and retained
fillings on the localized cubic control. That is not a new pivot either.

The missing source-cross comparison is explicitly:

    sum_(p in B_fin) c_p >= (d-3) sum_(p in B_fin) ell_p.       (P)

Here d is the ACTUAL degree of the complete reduced cusp pullback T, c_p its
TOTAL plane conductor exponent (including every cross-factor contact), ell_p
the pullback order of the infinity line, and B_fin precisely the source-boundary
points with finite NONZERO cusp parameter at the SAME clean centre. The old
source-cross packet proves that (P) is equivalent to R_fin<=0. Restating (P)
is not progress; neither its pointwise version nor its truth is assumed.

## A concrete source-dependent object, not a generic-field connection

Write p=deg P, q=deg Q, and P_h,Q_h for their homogeneous forms in C[X,Y,Z].
The actual gradient matrix gives the morphism of sheaves on the ORIGINAL P2:

    M_F : O(1-p) direct-sum O(1-q) -> O^2,
    M_F = [[P_h,X, Q_h,X], [P_h,Y, Q_h,Y]].

It satisfies

    det M_F = kappa Z^(p+q-2).                              (J)

Its cokernel G_F is supported on the thickened infinity line and has an exact
two-generator presentation. Keep the matrix, its two labelled columns, and
its gradient-integrability equations, not just its determinant/Fitting divisor.
The cokernel is pure of dimension one when nonzero: the injective map of
vector bundles has a two-term resolution and the depth lemma gives depth one
at closed support points. This is NOT a finite-length module.

For the same centred source put P0=P-a, Q0=Q-b and T=Q0^r-beta^r P0^s.
The following full affine identities are exact:

    T_x Q_y-T_y Q_x = -beta^r s kappa P0^(s-1),
    P_x T_y-P_y T_x = r kappa Q0^(r-1).                    (S)

They imply (T_x,T_y)=(P0^(s-1),Q0^(r-1)) in S. This equality is already
compatible with the Keller premise; it does not establish (P).

To homogenize without inventing degree, take D=max(rq,sp) and nu=D-deg T.
The padded cusp form is

    T_pad = Q0_h^r Z^(D-rq)-beta^r P0_h^s Z^(D-sp)
          = Z^nu T_h.

Retain nu. Treating T_pad as the reduced projective cusp curve would add a
spurious infinity component. The homogenized version of (S) is

    Z^nu(T_h,X Q_h,Y-T_h,Y Q_h,X)
       = -beta^r s kappa Z^(p+q-2+D-sp) P0_h^(s-1),
    Z^nu(P_h,X T_h,Y-P_h,Y T_h,X)
       = r kappa Z^(p+q-2+D-rq) Q0_h^(r-1).               (HS)

The powers, two output columns, complete gradient, and source coordinate
line are explicit. They survive for all degrees without choosing a new source.

## The genuinely missing step to test

Pull this PRESENTATION, not just det(M_F), to a common resolution containing
all branches of the actual T_h. Keep derived restriction/Tor corrections and
the distinguished gradient vector in (HS). Ask whether whole-plane gradient
integrability gives a DEGREE-CONTROLLED lift of the marked conductor conditions
at B_fin, strong enough for (P), without discarding the B_infinity conditions.

A useful result must construct the precise lifting/restriction map and prove
its bound. It must say exactly which unsaturated information is lost in the
old scalar conductor, different and Riemann-Hurwitz ledgers. A saturated ideal
equality alone is expressly insufficient: (X) and (Z^n X) have the same
Z-saturation for every n, but arbitrarily different infinity torsion.

The first cheap falsifiers are:

- actual triangular polynomial automorphisms of unbounded degree (no false sign);
- the two whole-source/non-Keller and localized/full-J controls in result.md;
- matrices with constant determinant but NONINTEGRABLE columns. For example
  [[1+xy,-x^2],[y^2,1-xy]] has determinant one, but its columns are not both
  gradients. An argument using only determinant one cannot exploit the two
  actual polynomial outputs;
- formal matrices or truncated source jets that satisfy the proposed lifting
  claim but not the full polynomial source equations.

Stop if the result is only (J), (S), saturation equality, total conductor length,
or the already known marked equivalence (P). No high-degree/fixed-N enumeration
is authorized by this design. No independently verified new lifting map or
conductor inequality exists yet. The pivot is a specific next design test, not
a claim that the entire problem has been reduced to a routine calculation.
