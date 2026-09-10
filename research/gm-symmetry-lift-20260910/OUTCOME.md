# G_m symmetry-lifting lane: outcome and handoff

10 September 2026. User assigned this speculative bridge to this lane while
retaining the Magnus/Newton work elsewhere. Original main f58b708; concurrent
main preserved through be2f6125ac924f4457bd27cf665bdddbface7b21. PLAN.md and
the other lane's files are unchanged relative to that main snapshot.
New deductions are AUTHOR PROOFS pending independent review. No universal
local-finiteness theorem, arbitrary-degree radical certificate or JC2 proof.

## What survived the actual attempt

1. **The polynomial infinitesimal lift is automatic and unique.** For a
Keller pair and any fixed weights alpha,beta it is
`delta=alpha P D+beta Q E`. Shaska's actual algebraic G_m-action premise
is stronger. The polynomial lift is established prior art of Regeta,
not a new producer. For positive integer weights, finite orbit spans of
x and y under this delta are equivalent to polynomial inversion. The
proof uses the actual source polynomials and formal weighted support;
it does not infer polynomiality from formal linearization alone.

2. **The literal leading Hamiltonian cannot be lifted as proposed.**
If h(H)=kappa H and the top forms are H^p,H^q, its predicted weights sum
to (p+q)kappa!=0. Every exact lift with those eigenvalues has that nonzero
divergence, whereas h and all lower-order corrections have no constant
divergence. A global nonlinear action is not refuted, but it cannot be
obtained as this Hamiltonian/filtration-preserving correction.

3. **A finite symmetry certificate equals the full residual ideal.**
For normalized F over ANY commutative Q-algebra, including nonreduced
ones, let delta be the scalar Euler lift and

    Phi_d(T)=(T-1)...(T-d),  U_i=Phi_d(delta)X_i.

The ideal of all coefficients of U_1,U_2 is EXACTLY the ideal of all
coefficients of F(G_[d])-Y. Explicit Lagrange spectral projectors construct
a degree-d-in-t candidate Theta(t,X). The coefficients of
`F(Theta(t,X))-tF(X)` generate that very same ideal as well. Thus the
symmetry, Euler-operator and inverse-residual formulations are connected
before taking radicals and without deleting coefficient-ring nilpotents.
The original first-tail coefficient is recovered by

    r_d=-(1/d!) [y^(d+1)] Phi_d(delta)y.

No Wronskian, approximate-root or group-linearization theorem is needed
for this equality. This is the most directly reusable result for the
other lane. It provides another exact representative, NOT its vanishing.

4. **Two tempting repairs fail at their stated scopes.** Off-resonant
weight lifts in the two-factor leading branch have a non-locally-nilpotent
top symbol, incompatible with local finiteness. The resonant cancellation
is genuine but insufficient. A three-shear automorphism family shows that
even the smallest degree among all nonzero weight lifts grows without
bound: `a*(b+1)-1` for shear exponents a,b,c>=2. A bounded-low-degree lift
ansatz therefore misses actual automorphisms. Separately, divergence 2,
a unique radial fixed point and one polynomial eigenfunction coexist
with infinite orbit growth in an explicit vector-field control. That
control is not claimed to have the full Keller eigenfunction coframe.

## What not to infer

Constructing delta, proving delta P=alpha P, and diagonalizing its tangent
action do not establish local finiteness. Arbitrarily many formal action
jets are available for every normalized Keller map already. Higher-degree
corrections must not be discarded, nor declared impossible just because
they are large on explicit automorphisms. On a nonreduced coefficient
ring a cubic automorphism can have a degree-four inverse: our control has
`Phi_3(delta)y=-6epsilon*y^4`, not zero, with epsilon^2=0. The certificate
producer remains radical membership, not ordinary ideal membership.

## First real blocker after the repair

A positive conclusion requires one of the following equivalent kinds of
new input on the ACTUAL source: finite orbit spans for a positive-weight
lift; finite polynomial eigenfunction decomposition; or nilpotence of the
finite Euler-annihilator coefficient ideal in the universal quotient.
This run has not proved any such input for arbitrary plane Keller pairs.
The all-degree consumer is now explicit, but the symmetry route has not
bypassed the original all-degree first-tail nilpotence problem.

The correct handoff to the Magnus/Newton lane is the exact ideal equality
and factorial formula above. No new instruction to replace that lane,
launch more generic searches, or formalize an unproved producer is issued.
Existing main's operator/normalization dictionary, fixed-mate obstruction,
and cofactor audit are preserved with their original review boundaries.

## Files and execution

- lift-and-divergence.md: external theorem scope, unique lift, divergence
  obstruction, positive-weight local-finiteness equivalence.
- euler-annihilator-certificate.md: arbitrary-Q-algebra ideal equality,
  explicit action candidate, first-tail formula and nilpotent calibration.
- degree-tests-and-scope.md: resonant/off-resonant degree calculations,
  all-exponent three-shear controls and the dimension/signature gate.
- check_gm_lift.py and evidence.json: 112 exact assertions in each of two
  fresh processes with identical output. The committed Git blob matches
  the executed bytes. The assertions support identities and examples;
  the general statements depend on their written paper proofs.

Run `python research/gm-symmetry-lift-20260910/check_gm_lift.py` with SymPy.
No independent reviewer, formal kernel, cluster job or background worker
was run for this packet. Source provenance is recorded in each paper.

Checkpoints: a198504 (lift and divergence), 79746ca (exact Euler ideal),
4ccbaf6 (degree and scope tests), 8648606 (executed checker). The final
merge/evidence commit includes this handoff and preserves concurrent main.
