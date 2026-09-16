# R9-05 adversarial status, exact assembly interface, and next path

15 September 2026. GPT-5.6 Sol. **OPEN checkpoint. No H10 or JC2 promotion.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. What this lane has established at author-proof scope

The following items are separately checkpointed and must retain their stated evidence status.

1. **Bottom source moment, independently reconstructed.** With `a=rho-h`, `d=hmV`, `q=a/d`,

       M=Res_t(G F_t F^q),
       M'=h*kappa*tau_m^q.

   For `h>1` the registered deck action kills the additive constant; for `h=1` it remains. No global rationality of `F^q` was assumed.

2. **Complete coefficient-ring presentation.** For fixed corner/H9 branch, all source marks and every Jacobian row are one affine linear system

       P g=b

   over the full `F`/face coefficient ring, without a fraction-field passage. Rank-drop, collision and nonreduced strata are retained. On rank `r`, exact incompatibility is the corresponding augmented-minor saturation; a `kappa^N` certificate is an equivalent fixed-corner target.

3. **Bottom moment alone is not an obstruction.** The explicit deck-invariant hostile control

       F=t^(-hmV)+u t^rho,
       G=kappa t^(-h)

   has the exact monomial Jacobian and realizes the affine bottom moment. Thus a nonzero moment slope is not by itself a cokernel class.

4. **Source-lag arithmetic, independently reconstructed.** For `K=mn-m-n`, selected root multiplicity `mu`, total nonzero-root multiplicity `L`,

       L_*=K W+a,
       k_*=K mu+1,
       d0=floor((K s0+1)/rho),
       i_min=K r0+1-h d0,

   and with upper-support slack `Sslack`,

       Lag=A h[1-d0-K(L-mu)]-K B h Sslack.

   Hence positive lag requires `d0=0`, `mu=L` and `A>K B Sslack`. Universal positive lag is false.

5. **Exact exhaustive nonpositive-lag stack.** On the registered translated pair put `S=mW`, `d=hmV`. After the exact endpoint equations, the complete residual support is

       -d-1 <= k <= S-2,

   equivalently U1's complete moment indices

       -d <= j <= S-1.

   Re-reading U1 section 5 confirms its triangular converse on this entire integer range, including negative and zero indices. No shorter universal window is presently licensed.

6. **Single-sheet residue transfer.** On the actual cyclic cover `Z^N=t^d F`, finite Hensel/CRT jet idempotents isolate one unramified bottom sheet to the full pole order. The selected nonzero affine bottom residue transfers exactly to infinity with no finite zero, ramification or multiplicity omitted. The primary residue reference checked is Tate (1968). The projector has potentially large infinity cost, so this is not yet an obstruction.

7. **First-source jet calculation with corrected scope.** If a global polynomial commuting normalization PN exists, the first sourced defect coefficient obeys

       W R C'-(K W+a)R'C=c_* R^(K+1), c_*!=0.

   At a root of multiplicity `mu`, `W=a mu` is polynomially impossible; otherwise the `(Kmu+1)` jet is forced nonzero and invariant modulo polynomial same-row kernels. Universal PN is NOT established; formal/effective-root remainders are not assigned an endpoint.

## 2. Two adversarial repairs made during this run

- The first mandatory working-packet commit was accepted without the repository trailer after a trailer-bearing attempt had been blocked before reaching GitHub. This is recorded rather than rewritten.
- Commit `06c734c615c12867d6a1b3e3f27847f50128fd31` has a mistyped session token in its commit message. Commit `140d1ad2f06bda2cda8653b004cf75946a54ce45` records the exact required trailer. History was not force-edited.
- The first version of note 07 over-scoped formal homogeneous subtraction as a global polynomial operation. Commit `06833a34e9cbefaa7fc7a711591fad4b86712b31` repairs the theorem to explicit PN scope before it is consumed downstream.

These are provenance/process corrections, not hidden assumptions.

## 3. Exact H10 gap after the repairs

The universal theorem required by `docs/jc2-assembly.md` is still OPEN. In the complete matrix notation, after exact endpoint elimination the remaining equation is

    M c=b_stack,                                          (1)

where **every** residual row and actual mark is retained. H10 is exactly the assertion that (1) has no admissible geometric fibre with `kappa!=0`, conditional on the precise universal H9 adapted-collapse alternative.

The first load-bearing gap is:

> **ALL-STRATA SOURCE NONMEMBERSHIP.** Prove `b_stack` is not in `im M` on every admissible H9 fibre, including `Lag<=0`, rank-drop, collision and nonreduced strata, without separately gauging the two endpoints.

Equivalently, for every possible rank stratum prove the augmented-minor saturation is the unit ideal after `kappa` is inverted, or produce a finite `kappa^N` certificate. The exponent `N` may depend on the corner, but a universal proof must either construct it with a terminating rule or give a strictly decreasing marked reduction.

Neither the bottom moment, the source-lag formula, the local source ODE nor the single-sheet residue theorem proves this statement.

## 4. Why the current fallbacks do not yet close it

### Positive lag

The protected local source jet would contradict the opposite filtration if the same **global polynomial** commuting normalization killed all earlier opposite terms. Current effective-root subtraction is only local/formal in general. Promoting it to a marked global remainder would repeat a repository-forbidden inference.

### Nonpositive lag

The whole `S+d` stack is necessary. A single recovered coordinate can meet the direct opposite source at or before its arrival. No reviewed theorem bounds cancellation to a proper subwindow.

### Residue/adjoint

Ordinary trace annihilates a nontrivial root-cover character. Finite jet projectors fix that exactly, but their upper filtration cost can exceed the lag. A lower-cost adjoint has not been constructed.

### Norm/Fitting

The sibling R9-06 abstract norm/adjugate lemma is useful but conditional: norms compress normalized-section exclusions; they do not prove those exclusions. Importing it cannot replace (1).

## 5. Exact connection to the original four inverse identities

The frozen assembly theorem on main states that, relative to the independently reviewed H6/R7/U1 foundations, universal H9 plus universal H10 excludes every polynomial Keller nonautomorphism. The sibling R9-01 foundations lane independently audited the same implication and found no third research arrow; that sibling result is not self-promoted here.

For completeness, the final ring-theoretic step is elementary. If H9+H10 exclude counterexamples, every Keller pair `P,Q` defines an automorphism

    Phi:C[r,s] -> C[x,y],
    Phi(r)=P, Phi(s)=Q.                                   (2)

Let `Psi=Phi^(-1)` and put

    g1=Psi(x), g2=Psi(y) in C[r,s].                       (3)

Then the two compositions give the four target identities separately:

    g1(P,Q)=x,
    g2(P,Q)=y,
    P(g1,g2)=r,
    Q(g1,g2)=s.                                           (4)

Thus no inversion suffix remains after genuine universal H10 closure. This note does **not** assert that closure has been achieved.

## 6. Next executable route: raw bifiltration/Rees source class

**INVENT A NEW PATH.** The next route must avoid formal remainder endpoints entirely.

Work directly with the finite raw module of allowed `G` coefficients and the complete map

    T=(B_marks,L_F): Graw -> Marks + ResidualRows.         (5)

Equip `Graw` and the residual module with two filtrations simultaneously:

1. finite-root Newton order at the selected H9 source face;
2. opposite-support order `A i-B j`.

The source-lag calculation identifies the bidegree at which the finite-root associated graded acquires its forced source class. Instead of choosing a normalized remainder, construct the Rees module of (5) and ask whether this class survives to the opposite associated graded. A differential killing it must correspond to an **actual raw homogeneous column**, not a fractional formal subtraction. This automatically enforces the same-gauge requirement.

Concrete next steps:

- write the finite Rees matrix explicitly from the monomial entry `(p*j-i*q)f_(p,i)`;
- identify the first differential that could kill the `Kmu+1` source class;
- prove positive-lag survival by degree, or exhibit the exact higher column that kills it;
- for `Lag<=0`, retain every class through the full window and compute the resulting finite Fitting/augmented-minor support;
- if a rank stratum survives, feed its defining equalities back to H9 and seek a strictly decreasing marked corner/root reduction rather than a new infinite case list.

This route is finite at each corner, keeps the raw marked pair throughout, and does not require a global fractional-root gauge.

## PERSISTENCE DECISION

**INVENT A NEW PATH: raw bifiltration/Rees module.** Reason: both preferred scalar functionals have now been adversarially shown insufficient in universal scope, while the complete stack and exact lag expose a natural two-filtration obstruction problem on the actual coefficient module. The mission remains OPEN; the next executable object is the raw Rees matrix, not another endpoint-projected remainder.
