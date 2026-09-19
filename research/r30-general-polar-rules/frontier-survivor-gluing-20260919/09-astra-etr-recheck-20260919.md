# Astra ETR recheck handoff

19 September 2026. Astra Max rechecked the native trace-regularity target
against `origin/main@0ca03b08843e412bdc70a41ecd61c859d347e06f`, notes 138--139,
and the reviewed SG04--SG07 controls. This is an AUTHOR-DERIVATION only:
fresh Luna review and exact replay are required. No graph promotion, evidence
promotion, JC2 proof, or counterexample is claimed.

## Target and status

For a polynomial Keller map `F=(P,Q): A^2 -> A^2`, let `A=C[P,Q]`,
`B=C[x,y]`, `K=Frac(A)`, and `N=[Frac(B):K]`. The native red bridge is

    I_P=(1) and N>1  =>  Tr(x^j), Tr(y^j) are regular at every missing
                         height-one divisor for 1 <= j <= N-1.

Newton identities would then force `N=1`. Astra did not prove this TR-Keller
statement. It found a different candidate obstruction which may supply a
source-global bridge, but its vanishing/forcing step is open.

## Three clean-room mechanisms

1. **Diagonal kernel/resolvent.** In `R=B tensor_A B`, divided differences can
   produce an idempotent `e` with `e|Delta=1`, `e(x-xi)=e(y-eta)=0`, and a
   reconstruction formula `b=sum a_r Tr(b_r b)`. This couples traces and power
   sums, but no checked argument makes the trace contractions integral at a
   missing divisor. The separate-cyclic model and smooth pure-pole control
   therefore survive. **Verdict: killed at integral trace control.**

2. **Symplectic action at finite and infinite ends.** With
   `lambda=(x dy-y dx)/2`, `Lambda=(U dV-V dU)/2`, and
   `dS=lambda-F^*Lambda`, pair-action identities give exact relations on
   ordered sheets. Pure poles at a smooth divisor, action-zero loci, and the
   Laurent Keller survivor have zero required residue. **Verdict: killed as a
   universal obstruction; infinity vanishing is not forced.**

3. **Trace-zero source Euler residue (ETR).** Put

       D_U=Q_y partial_x-Q_x partial_y,
       D_V=-P_y partial_x+P_x partial_y,
       T=Tr(B) subset K,       Z=ker(Tr:B->K),

   and use the commuting two-derivation complex
   `C(M): M -> M^2 -> M` for `D_U,D_V`. For missing divisors `h_i`, set
   `D=product h_i` and `S=A[D^{-1}]`. Under the literal height-one fullness
   hypotheses `T_(h_i)=K`, a point-supported quotient `S/T`, and a valid
   finite projector on its derivative-stable pieces, Astra proposes

       H^1(C(T)) ~= H^1(C(S)) ~= Z/(D_U Z+D_V Z).                 (ETR-1)

   The classes `dlog(h_i)` are independent in `H^1(C(S))`; an Euler primitive
   gives a source charge for each missing divisor. This is a candidate
   all-divisor source obstruction, not a proved TR-Keller theorem.
   **Verdict: strongest surviving mechanism, pending the listed audits.**

## Conditional derivation and exact gap

The sequence `0 -> Z -> B -> T -> 0` is tautological, and the source de Rham
complex of `B=C[x,y]` has `H^0=C` and `H^1=H^2=0`. The proposed passage from
`T` to `S` uses that `S/T` is supported in finitely many codimension-two
points and that a finite projector kills degree-zero and degree-one
cohomology there. This support assertion, the projector for non-finitely
generated trace modules, intersections/infinity, and the connecting maps in
(ETR-1) all require fresh review.

If `Tr(b)=1/h`, the proposed local-to-global class is

       c_h = h_V D_U(b) - h_U D_V(b) in Z,

whose Euler residue is nonzero modulo `D_U Z+D_V Z`. More generally an Euler
primitive supplies charges `R_h` on `Z` which vanish on both derivative images.
The first unsupported implication is exactly

       J(P,Q)=1 and B=C[x,y]
       => (P D_U + Q D_V + 2)(Z)=Z.                         (ETR-gap)

The displayed radial identity (after the chosen `kappa` normalization)
`d[z(P dQ-Q dP)]=(P D_U+Q D_V+2)z dx wedge dy` would kill all charges if
(ETR-gap) held. No source-polynomial argument proving this surjectivity was
found; a rational trace projector is not such an argument.

## Mandatory controls and falsifier

The cyclic node `(U,V)=(s^e,t)` with one missing/ramified branch and one
retained transverse branch passes the local identities. The separate-cyclic
multibranch semilocal model passes the trace/codifferent constraints. The
cubic cusp near-model has genuine sheet switching but source `A^1 x G_m`, not
`A^2`; a unibranch cusp has no ordinary local two-cycle. A finite-target
missing divisor cannot be the sole proper boundary while the original
polynomial source functions stay regular. Triangular and other valid
automorphisms have `N=1` and zero ETR charge. The bounded `F_m` and `G_N`
non-Keller controls, SG04 cycle/stabilizer, SG05 filling, SG06 discriminant,
and SG07 Kulikov source controls do not contradict ETR; they also do not prove
its forcing step.

An exact diagnostic falsifier for any claim that the formal projector/radial
identity already characterizes a polynomial plane is

       B_* = C[t,s,(1-t^2)^(-1),(1+t^2)^(-1)],
       u=t/(1+t^2),
       v=s(1+t^2)^2/(1-t^2),
       J(u,v)=1,  degree=2,
       Tr(t)=1/u,  Tr(s)=v(1-4u^2).

This is a localized rational source, not a JC2 counterexample. Its exceptional
strata are `u=0`, collisions `u=+/-1/2`, action-zero `v=0` with a trace pole,
and the ends `t=+/-i`. Any proposed theorem must account for all of them and
must not silently replace `B_*` by `C[x,y]`.

## Finite Luna handoff

* **ETR-1:** fresh review at frozen base `0ca03b08`; audit the point-supported
  projector, both `H^1` identifications, Euler-residue surjectivity, and
  (ETR-gap), including non-finite-generation, intersections and infinity.
* **ETR-2:** exact replay of `B_*`: Jacobian, degree, conjugate traces,
  action-square, exceptional strata and retained radial pole. Record commands
  and preserve its non-`A^2` status.
* **ETR-3:** if (ETR-1) fails, retain the exact surviving cohomology/valuation
  relation and route it to SG05/SG06/SG07; do not enlarge degree boxes or search
  for a named theorem.

Strategic verdict: **NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.**

