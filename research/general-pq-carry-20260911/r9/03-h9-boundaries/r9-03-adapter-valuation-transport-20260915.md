# R9-03 lemma: exact ramified adapters preserve the original marked valuation problem

Status: **AUTHOR PROOF on this worker branch**, not promoted to `PROVED HERE`.

## 1. Elementary adapter

At a current selected coefficient root use local coordinates `(delta,t)` and an actual positive normal `(-a,b)`, `gcd(a,b)=1`. The angular adapter is

```
delta=tau^(-a),
t=tau^b v.                                      (1)
```

It defines an injective field homomorphism

```
Phi_{a,b}: C(delta,t) -> C(v)((tau^-1)).        (2)
```

For a coefficient `f(delta)` regular at `delta=0`,

```
deg_tau ( f(tau^-a) tau^(bj) )
 = bj-a ord_delta f.                            (3)
```

Thus the leading `tau` degree is exactly the current weighted initial form. Lower Taylor coefficients give strictly smaller `tau` degree and are not discarded.

The coordinate determinant is

```
J_(tau,v)(delta,t)=-a tau^(b-a-1).              (4)
```

Hence for the complete pair

```
J_(tau,v)(F o Phi,G o Phi)
 = -a tau^(b-a-1) (J_(delta,t)(F,G) o Phi).     (5)
```

This is an identity of full formal Laurent series, not an associated-graded approximation.

## 2. Nonzero-root recentering

If the angular face polynomial has a selected nonzero root `gamma`, set

```
v=gamma+z.                                      (6)
```

This is an honest local automorphism of the coefficient field. A retained negative mode `(gamma+z)^(-q)` is a unit in `C[[z]]`; it is kept as its complete rational/formal coefficient and has nonnegative `z`-valuation.

If the old top source is

```
c(delta)t^p,  c(0)!=0,
```

then (4)--(6) give the exact top transformed source

```
-a c(tau^-a) tau^((p+1)b-a-1)(gamma+z)^p.       (7)
```

Thus

```
p_new=(p+1)b-a-1=T-1,
```

and its coefficient has nonzero constant term

```
-a c(0) gamma^p !=0.                            (8)
```

Every old lower source row has smaller transformed `tau` degree, since its old spectral exponent is smaller and all coefficient valuations are nonnegative.

## 3. Composite valuation on the original field

A sequence of slides and adapters (1),(6) gives an exact injective composite

```
Phi: C(x,y) -> K_current,                       (9)
```

where `K_current` is an iterated local Laurent field. Define on every nonzero original rational function for which the pullback is in the current finite-upper Laurent state

```
nu_Phi(f)=-deg_current_spectral(f o Phi).       (10)
```

Because leading coefficients lie in a field and are nonzero,

```
nu_Phi(fg)=nu_Phi(f)+nu_Phi(g),
nu_Phi(f+g)>=min(nu_Phi(f),nu_Phi(g)).          (11)
```

Hence `nu_Phi` is the actual discrete/rational rank-one filtration selected by the adapter chain. Formula (3) shows that one adapter replaces the old spectral filtration by the prescribed weighted refinement; (6) selects a residue place and its coefficient valuation. Induction gives (10)--(11) for every finite chain.

For an original polynomial `P`, the leading spectral row of `P o Phi` is therefore precisely `in_{nu_Phi}(P)` after the explicit monomial/unit identifications of the current chart. A contact or strict common-power face reached by R9-03 is an actual associated-graded face of the original polynomial pair under this composite valuation; it is not a face of an unrelated germ.

## 4. Original polynomial-image marks

No reverse claim "local regularity implies polynomiality" is made. The original polynomial ring remains the domain `C[x,y]`. Every current coefficient or face is labelled by its exact preimage contribution under (9), together with the H6 inverse exponent/rectangle/face conditions.

Thus polynomial descent is preserved as a **mark on the original element**, even when its current expression is rational/formal. Any downstream collapse or exclusion must respect these marks; R9-03 never discards them.

## 5. Deck orbit and source character

The cover (1) has deck group `mu_a`. For `zeta^a=1`, before recentering it acts by

```
tau -> zeta tau,
v   -> zeta^(-b) v,                             (12)
```

which fixes `(delta,t)`. Since `gcd(a,b)=1`, a nonzero selected root `gamma` has a full `a`-element orbit

```
gamma -> zeta^(-b) gamma.                       (13)
```

For a face

```
h(v)=v^l psi(v^a),
```

all orbit roots have the same multiplicity. R9-03 records the whole orbit and chooses one representative only to define the local residue place. It does **not** quotient or average over `mu_a`.

The source factor `v^p` transforms by its explicit character under (12), while the tau monomial and coordinate differential carry the compensating deck factors required by the exact identity (5). Since no averaging/projector is applied, a nontrivial source character cannot be annihilated.

The pre-existing H6 deck action is likewise carried as part of the marked composite cover. New ramification deck groups are added to the fibre ledger; none is identified with an effective common-root content `g`.

## 6. Consequence for the terminal contact

If R9-03 terminates with

```
J(H,K)=C t^p,
D>0,T>0,LD=T,
```

then `H,K` are the exact `nu_Phi` initial forms of the original marked H6 pair, and the source equality is the exact leading component of (5). The terminal object is therefore an **actual marked entered contact at a selected valuation/place of the original pair**, with a complete adapter chain back to H6.

This establishes the transport needed from the boundary lane. It does not assert the separate R9-02 claim that every such contact is excluded or collapses; that lane remains independently OPEN.

## Persistence decision

**FOLLOW THROUGH.** The ramified-cover and source-character gates are now explicit. Complete the final adversarial audit, consolidate the theorem with the two recorded repairs, and publish the delivery/integration packet.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
