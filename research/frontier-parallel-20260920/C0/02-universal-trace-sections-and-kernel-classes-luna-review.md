# Independent Luna review: C0 universal trace sections and kernel classes

20 September 2026. **PASS WITH SCOPE.** This review is independent of the
author label in the packet, but it is not a promotion of C0 or JC2. No
checker is supplied by the packet; the review is a proof audit of the written
identities and their stated boundary.

Frozen source base: `1a4ffd40ace66207a3e1270682de88ce8773422e`.

Source note SHA256:

    research/frontier-parallel-20260920/C0/02-universal-trace-sections-and-kernel-classes.md
      143ad9b68d0b13aadb41c14d35822cd2fd8246b5f20aae807912b8e5685a022b

Relevant source-record hashes:

    docs/proof.md
      fcf5feab4357cb00b28821aafbe53afd58478c5a0772f464b361b65b2bcc9534
    docs/normalization-boundary-budget.md
      c6d4358394230a4d23f9919827508f2a47bb49ba2f956743865994fd8a965b74

## Audit result

Under the packet's explicit hypotheses—one actual finite normalization,
the original open immersion, characteristic zero, and the named
Brylinski--Kashiwara/Torrelli minimal-intersection-homology input—the proof
architecture for Theorems U, Q and K is coherent. The exact scope is:

* `T=Tr_(L/K)(S)` is an additive `D_R`-submodule of `R[1/d]`, not a ring;
* generic saturation at every actual missing height-one component, plus the
  minimal intersection-homology inclusion, gives
  `T=R+D_R(d_U/d)+D_R(d_V/d)`;
* the finite point quotient is the branch-value defect
  `direct_sum_p delta_p^(r_p-1)`;
* the polynomial source de Rham sequence produces the trace-zero classes in
  `K0/(D_U K0+D_V K0)`.

The packet correctly keeps e=1 missing branches, residue degrees, singular
finite points, and all infinity terms. Its localized cusp and two-section
examples do not satisfy the whole-plane source hypotheses and are used only
as controls.

## Proof checks

1. The inverse-Jacobian frame is polynomial because the Jacobian is a
   nonzero constant. Polynomial exactness of the source two-form gives
   `S=D_U S+D_V S`; tracing gives `T=partial_U T+partial_V T`. This applies
   to the whole `A^2` source and is not valid after an arbitrary principal
   deletion.

2. A finite-support holonomic `D_R`-module has a nonzero quotient by the two
   coordinate derivatives. The packet's nilpotence argument is the standard
   delta-module decomposition: after translating to a support point, the
   module is generated over the two derivative operators by the joint kernel
   of the coordinate functions. Thus a quotient of `T` supported at finitely
   many points cannot be nonzero, because every quotient of `T` has zero such
   quotient by the traced exactness.

3. At an actual missing height-one factor, base-changing the original open
   source to the completed target DVR inverts the transverse parameter on the
   missing factor. Its field trace is onto after division by the nonzero local
   degree `e*f`; retained factors are not treated as missing. This proves
   generic saturation of the actual trace image, including unramified missing
   factors. With the named Torrelli minimality input, the quotient by the
   minimal module is supported only at finite singular points; the punctual
   argument then proves Theorem U.

4. The normalization sheaf sequence has branch-value cokernel of dimension
   `r_p-1` at a point with `r_p` analytic branches. A unibranch cusp therefore
   contributes no branch-value summand, without being called smooth. Under
   the packet's stated covariant de Rham convention, this gives Q. The
   ordinary-node completion agrees with the separate mixed-principal-part
   calculation: the trace image is the sum of the two one-axis localizations,
   and the mixed pole lies in the cokernel.

5. The logarithmic component forms are closed and have independent residues
   on the normalization branches. Their coefficient functions lie in `T`
   through Theorem U, so polynomial preimages `a_i,b_i` exist. The connecting
   class `c_i=D_U(b_i)-D_V(a_i)` lies in `K0` and is choice-independent modulo
   derivative images. The long exact sequence of the two-term source/target
   de Rham complexes, with `H^1_dR(S)=H^2_dR(S)=0`, identifies these classes
   with `H^1_dR(T)` and gives the stated `C^r` basis.

These checks are conditional on the packet's algebraic/analytic adapter for
the Torrelli theorem and its de Rham shifts; they do not certify that adapter
from a local citation alone.

## First unsupported bridge and scope

The first unsupported implication after the packet's proved/conditional
identities is exactly:

    a nonzero combination of the trace-zero classes [c_i]
      -> a trace-zero polynomial primitive / closed polynomial lift.

Ordinary polynomial de Rham exactness of `S` does not provide this: it
forgets the restriction to `K0`. Likewise, forcing `T` to be a ring by
multiplying separate trace sections is invalid; the node cokernel is an
explicit obstruction. The packet itself correctly leaves this implication
open. No repair is required for the stated result, but Theorem U/Q/K should
remain AUTHOR-PROOF/conditional on the named Torrelli and analytic-algebraic
inputs until those are independently certified.

No JC2 closure, Keller adapter, universal closed-lift theorem, or graph/PLAN/
route-ledger change is claimed by this review.
