# Filtered trace-lattice charge: corrected scope and failure boundary

**Status:** `AUTHOR-DERIVATION`; fresh Luna review: **FAIL WITH SCOPE**.

**Provenance.** Astra Max derived the candidate from the A0 packet at
`ff8cc3b43dcd8fab9b9394476048417896d6e7d8`. Integration occurred after
fast-forwards through `540acc02`; no repository proof or gate was claimed by
Astra.

## Target

For `A=C[P,Q]` in `B=C[x,y]`, `J(P,Q)=1`, and an actual missing target DVR
`R=A_(h)`, find a Keller-specific reason that a missing branch cannot occur.
Reviewed M1 says lower coordinate-trace regularity is equivalent to absence of
that branch; it is not an independent shortcut.

## Candidate object

The proposed charge was

\[
 I_h=\sum_{E\mid h} f_E\max(0,-v_E(x),-v_E(y)),
\]

with the sum over normalization branches and residue degrees. It is positive
on a branch where a source coordinate has a pole and vanishes on retained
branches. Astra proposed comparing it with asymptotic trace-discriminant
growth of source-degree lattices and with exponential irregularity of
`d+lambda d(ax+by)`.

The polynomial-plane contraction itself is valid: after choosing linear
coordinates `(ell,z)`, the operator `partial_ell+lambda` has the finite
polynomial inverse

\[
 lambda^{-1}\sum_{j=0}^{\deg_ell f}(-lambda^{-1}\partial_ell)^j f,
\]

so the twisted polynomial de Rham/Koszul complex is contractible. This does
not compare it to a finite normalization at a missing divisor.

## Corrected finite-DVR statement

Let `S/R` be a finite normal DVR algebra in `L/K` and

\[
 S^\vee=\{z\in L:Tr_{L/K}(zS)\subset R\}=\mathfrak D_{S/R}^{-1}.
\]

The trace filtrations satisfy

\[
 M_d^+=\{z:Tr(zS)\subset\pi^dR\}=\pi^dS^\vee,
 \qquad
 M_d^-=\{z:Tr(zS)\subset\pi^{-d}R\}=\pi^{-d}S^\vee.
\]

For branches with ramification `e_i`, residue degree `f_i`, and different
exponent `d_i`,

\[
 N=\sum_i e_if_i,\qquad
 v_R(\operatorname{disc}S/R)=\operatorname{length}_R(S^\vee/S)
 =\sum_i f_i d_i.
\]

When the indicated containment holds,
`length_R(S/pi^d S^vee)=Nd-delta`; the opposite quotient has `Nd+delta`.
The `e_i,f_i` conversion and the sign of the codifferent quotient are
load-bearing.

## Luna audit and first failure

The proposed source-lattice comparison is not established. In particular,
the assertion that the finite normalization is contained in `B=C[x,y]`
because `B` is normal is backwards: `B` is not known finite/integral over
`A`, and missing branches are precisely where `x` or `y` can have poles in
the finite normalization. Thus the claimed eventual inclusion of the
normalization in the polynomial degree lattice is unavailable.

Even after correcting the lattice convention, Keller derivations preserve
`B`, not automatically the finite normalization `S`. For a derivation `D`,

\[
 Tr((Dz)s)=DTr(zs)-Tr(zDs),
\]

and differentiation of an `h`-adic filtration shifts by `D(h)`; it does not
give the claimed strict contraction. If `D` does not preserve `S`, no shift
is justified. The exact first unsupported implication is therefore

\[
 J(P,Q)=1,\ B=C[x,y]
 \Longrightarrow D_U(M_d),D_V(M_d)\subseteq M_{d+1}
 \quad\text{(or the asserted all-direction exponential contraction).}
\]

## Controls and nonclaims

The localized Jacobian-one control
`B*=C[x,x^{-1},(x-2)^{-1},y)` with
`U=(1-x)/x^2`, `V=x^3y/(x-2)`, `Tr(x)=-1/U` defeats any coframe/codifferent
contraction based only on `J=1`; it is not a polynomial-plane counterexample.
The `F_m`, `G_N`, node, cusp, and automorphism controls remain at their
reviewed scopes. No trace regularity, no missing-branch exclusion, and no JC2
conclusion follows.

## Next use

Retain the corrected finite-DVR codifferent formulas as a scoped algebraic
adapter. Do not promote the source-lattice asymptotic equality or exponential
comparison. A new attempt must first construct an actual map from the
polynomial-plane contraction to the finite normalization and account for all
infinity contributions.
