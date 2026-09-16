# Actual generic fibre: the placewise module missed by derivative saturation

R14-P2, 2026-09-16. **AUTHOR-PROOF; independent review pending.**
This is an explicit source/normalization attachment calculation. It does not prove that the missing-point set is empty, nor supply a stable lattice. It is not a replacement of the original source by a homogeneous contact curve.

## 1. Exact dependencies and the object changed at this pivot

Main pin: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
The preceding checkpoint is `d5e954034f8b80d7ea14e88ea962428ab876e804`.

Read at their source pins, with paths relative to `research/general-pq-carry-20260911/`:

- R12-01 `39e33fe4faa96de370ff17f57253df5a8c3da988`, `r12/01-unified-stable-lattice/02-exact-different-growth.md`. Its completed derivative-lattice formula is used, not assumed to imply a marked-source bound.
- R12-11 `20d499d0a1655e2452a81d5213d5244e279df5b6`, `r12/11-place-fibre-cancellation/01-global-correction-and-effective-different.md`. Its actual-place convention and subtraction of chart ramification are retained. Its scalar effective-different formula is not claimed again as a new result.
- Same-pair Keller component-field lemma from R12-05 `5145e27f1709dce3d523189c653d9203278d06d1`, already audited in note 01.

Let A=C[x,y], J(P,Q)=kappa in C*, L=Frac(A), K=C(P), q=Q, and

    S=K tensor_(C[P]) A = K[x,y] inside L,
    N=integral closure of K[q] in L,
    delta=D_Q=J(P,-)/kappa,
    Gamma_r=sum_(j=0)^r K[q] delta^j N,
    Gamma=union_(r>=0) Gamma_r.

This N is in the ORIGINAL L, not in L(Yhat), and not in C(z,t). Gamma is a module, not an asserted algebra. The polynomial Keller identities give delta(S) subset S and Omega_(S/K)=S dq.

Since K is relatively algebraically closed in L, the curves below are geometrically integral. Let k be an algebraic closure of K. Subscript k denotes this one specified faithfully flat field base change, not a reduction of a coefficient scheme or a claim about nilpotents. Delta in the preceding note is unrelated to this note's delta derivation.

## 2. The actual source is an open subset of the correct normalization

**Lemma P2.2.** There is a canonical open immersion

    U=Spec(S) --> C=Spec(N)

over A1_K, and its complement T is a finite set of closed points. Every finite-q ramified point of C belongs to T; T can also contain unramified points.

**Proof.** N is finite over K[q] by normalization finiteness for finite separable curve fields (or the trace-dual proof over this PID). Every n in N is integral over S because K[q] is a subring of S. Since S is normal in L, n belongs to S. The resulting morphism is birational. The map q:U->A1_K is etale by the Keller identity, hence quasi-finite and separated. Zariski's Main Theorem identifies U with an open in the normalization of the base in its field, namely C. The complement is closed and avoids the generic point of a Noetherian curve, so is finite. Etaleness on U excludes ramification there. No assertion excludes the loss of an unramified point. QED.

Primary input checked: Stacks Project 37.43.2, https://stacks.math.columbia.edu/tag/02LQ . In particular quasi-finite has NOT been replaced by finite.

For each geometric point v in T_k, put q_v=q(v), t_v=q-q_v. Its completed field has the form

    k((s_v)), with t_v=s_v^(e_v),
    delta=(e_v s_v^(e_v-1))^-1 d/ds_v.

A unit can be absorbed into the local parameter in characteristic zero over k. The number e_v is ramification of the ORIGINAL map q on its completed generic fibre. No source-chart covering index is inserted here.

## 3. Exact placewise principal-parts quotient

For a formal variable t write PP(t)=k((t))/k[[t]]. Its elements are finite principal parts, not arbitrary bilateral series. Let

    tr_v=(1/e_v) Tr_(k((s_v))/k((t_v))).

**Theorem P2.3 (missing integral-character module).** There is a natural exact sequence of k[q]-modules with delta connection

    0 -> Gamma_k -> S_k --R--> direct-sum_(v in T_k) PP(t_v) -> 0,     (1)

where R(f) is the tuple of the principal parts of tr_v(f) at the INDIVIDUAL places. In particular Gamma_k=S_k if and only if T_k is empty. If even one point is missing, S_k/Gamma_k is not a finite k[q]-module.

This is not a trace-based rational-descent claim. The full tuple, including several points over one q-value and all unramified deleted points, is retained. Summing the entries loses information.

**Proof, including global attachment.** First the usual principal-parts sequence on the affine normal curve C_k gives

    S_k/N_k = direct-sum_(v in T_k) PP(s_v).                         (2)

Here is why its surjectivity is legitimate. For j:U_k->C_k, the quotient of j_*O_U by O_C is the direct sum of the skyscraper modules L_k/O_(C,v) at the deleted points. These equal the completed principal-parts modules: a finite principal part is determined by a finite jet in a DVR and can be represented by an element of the function field. Taking global sections is surjective because H^1(C_k,O_C)=0 on this AFFINE curve. There is no projective Mittag-Leffler obstruction being suppressed; the q-poles have already been removed in C_k. Standard affine vanishing: Stacks 30.2.2, https://stacks.math.columbia.edu/tag/01XB .

The R12-01 completed formula at any finite place is

    (Gamma_r)^ = k[[t]]*1 direct-sum
                 sum_(a=1)^(e-1) k[[t]]*s^a*t^-r.                 (3)

Modulo N, its union consists of exactly the negative s-powers whose exponents are NOT divisible by e. Multiplication by s^j on the basis 1,s,...,s^(e-1) has zero trace unless e divides j; in the divisible case its normalized trace is t^(j/e). Thus the quotient in (3) is exactly the kernel of the normalized trace on principal parts. For e=1 that kernel is zero: derivative saturation adds no poles at an unramified missing point.

The local formula really tests global membership. For an element of S_k/N_k only finitely many negative exponents occur. Choose one r large enough for all its trace-zero components. Gamma_r/N_k is a finite torsion k[q]-module; localization and completion at its finite support detect membership faithfully, and the completion of N splits into the individual original places. Thus a tuple of trace-zero principal parts comes from Gamma_r/N_k, not merely from an unrelated formal solution. Since tr_v maps PP(s_v) onto PP(t_v), (2) now proves (1). Trace commutes with the uniquely extended derivation, so (1) respects delta. QED.

A finite q-module has a fixed pole bound at each place. PP(t_v) contains all t_v^-j, so it has no such bound. This proves the finite-generation assertion without counting only a chosen jet depth.

### The exact omitted modes

The effective different counts e_v-1 fractional-character ladders. At each deleted point one further ladder is present in the actual source:

    t_v^-1, t_v^-2, t_v^-3, ... .

That integral-character ladder is absent from Gamma even when e_v>1. An unramified missing point has only this ladder. Hence the derivative-growth slope does not encode the entire source/normalization difference. This is a refinement of attachment information, not an improved upper bound on the known slope.

The local control N=k[s], q=s^e, S=k[s,s^-1] makes this distinction literal. S is a finitely generated k[q]-ALGEBRA, stable under delta, while its derivative-saturation quotient in (1) is PP(q). For e=1 its different and derivative growth are zero, yet its source still omits a finite point. This curve control is not an original-plane polynomial Keller counterexample.

## 4. The generic relative Brieskorn residue sequence

There is a concrete bridge to the requested next pivot, rather than a second independent finiteness slogan.

**Theorem P2.4.** Under the same original-source hypotheses,

    0 -> H^1_dR(C_k) -> S_k/delta S_k
      --(Res_v(f dq))_v--> direct-sum_(v in T_k) k -> 0.           (4)

Moreover H^1_dR(C_k) identifies with Gamma_k/delta Gamma_k. The last map in (4) remembers the separate deleted points, not just their number or the total residue.

**Proof.** On PP(t), delta is injective and its cokernel is k, detected by the coefficient of t^-1: delta(t^-j)=-j t^(-j-1). The long exact sequence of the two-term delta complexes in (1) gives an injection

    Gamma_k/delta Gamma_k -> S_k/delta S_k

and a surjection to k^(T_k), since both Gamma_k and S_k have delta-kernel k and PP has zero kernel. The coefficient of t_v^-1 in tr_v(f) is (1/e_v) Res_v(f dq); these nonzero scalar factors do not change exactness. Rescaling gives exactly (4).

To identify the left term, put H=(dq)^-1 Omega_(N_k/k), viewed as a module in L_k. It embeds in Gamma_k: after completion, its exponents lie from 1-e through 0, all allowed in (3). Compare the complexes

    [N_k --delta--> H]  -->  [Gamma_k --delta--> Gamma_k].

Their quotient is acyclic. In the character a, 1<=a<e, its differential sends s^a t^-j (j>=1) to (a/e-j) s^a t^(-j-1), with a/e-j nonzero; the target quotient starts at j+1>=2 because H already contains s^a t^-1. This is a bijection of those two principal-parts spaces. The integral character contributes zero to both quotients. Localization at every finite place detects this acyclicity. On the affine smooth curve C_k, [N_k->H] is its de Rham complex written after division by dq, so its degree-one cohomology is H^1_dR(C_k). Finally Omega_(S_k/k)=S_k dq identifies the middle term with the actual generic-fibre de Rham module. QED.

A useful consequence is literal existence of localized native representatives: every prescribed tuple of finite-point residues is represented by some element of S_k. Before geometric scalar extension this statement descends as the usual finite residue-field module. It gives no uniform degree bound on the numerator in K[x,y] and no control at finite P-values. Those are precisely the issues for a C[P]-coherent Brieskorn lattice.

## 5. What the original plane supplies, and what it still does not

The specifically two-dimensional source input is that the actual generic P-fibre is a CURVE and dq trivializes its differential line. Normalizing over K[q] then adds isolated points, and (2) has a one-place-at-a-time DVR description. The verified higher-dimensional counterexample in note 01 has a higher-dimensional generic fibre; this curve attachment argument is not a dimension-free frame-to-invertibility proof.

The actual polynomial marks supply S=K[x,y] and delta S subset S. They do not supply Gamma=S, a finite delta-stable K[q]-order, or zero different. Finite algebra generation of S has no bearing on a uniform q-pole bound for its module generators under repeated multiplication and differentiation. The local control above isolates that failed inference exactly.

For actual plane Keller pairs, zero finite different would still imply degree one by the reviewed constant-field and Riemann-Hurwitz consumer, followed by all four inverse identities. We have not proved zero different. The stronger quotient (1) is retained because it explicitly tracks information lost by a scalar slope or aggregated trace, not because it has been shown to vanish.

## 6. Evidence and next calculation

`python check_punctures.py > puncture-results.json` ran with exit 0 on Python 3.13.5 / SymPy 1.14.0. Its 2495 exact assertions compare differentiated monomial spans with an independent multiplication-matrix trace oracle, test the quotient-complex coefficients, preserve a pair of cancelling-but-distinct same-value places, and check all four inverse identities for a genuine composed-shear automorphism. The exponent tests cover e=1..9, r=0..8; the proofs above are unbounded and do not rely on those finite ranges. The script/output digests are recorded by the checker.

No repository gate, full checkout, external review, Lean or Isabelle build is claimed. AUTHOR-PROOF is not controller promotion.

FIRST GAP after this pivot: extend the separate residue/pole data as P varies through its finite exceptional values, with the exact native polynomial representatives. No finite-generation/coherence result over C[P] has been established. The next calculation is the finite-P puncture action on M=A/D_Q A, not a new scalar different budget and not a claim that D-module holonomicity implies O-module coherence.
