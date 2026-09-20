# E-GENERIC continuation: two orbits, polarization, and projective branch motion

20 September 2026. This is a frozen-results and integration handoff, NOT a replacement for PLAN.md or docs/proof-graph.yaml. It records actual author proofs, actual independent review files, and the first remaining universal implication. It does not declare lane E or JC2 complete.

Authoring route for notes 04--07: GPT-6 Astra Pro. Initial continuation main: `c16e44d862fbf2d54bee601b6f2a908aceb0b5dc`. This handoff's pre-write main, refreshed twice, is `d21ac8cf2bc855ded5a157d1d9a4e1740b0c7c91`.

No CAS, repository gate, Lean verification, local-model referee, or background worker was run by this continuation. The independent reviews listed below arrived on main from the concurrent review lane; they were read, not authored or invented here.

## 1. Actual result, not an unrestricted completion

On the legally reduced original polynomial Keller source, the projective generic P-fiber C/k has k=C(t), the original total field C(x,y), constant affine units k*, and a nowhere-zero affine differential dq, q=Q. The g>=2 survivor is the scope of the following results.

1. A regular semilinear lift on the entire C cannot preserve two distinct CLOSED boundary orbits. This is note 04's same-source Picard/unit contradiction.
2. A regular semilinear lift on C cannot admit a regular horizontal connection on the pole line bundle O(E_q). In particular no such lift can preserve the support of the COMPLETE ramification divisor R_q=div(dq)+2E_q. Unramified finite omissions and simple q-poles may move in this second sufficient condition. This is note 05.
3. The ramification-preserving lifting condition is equivalent to one common projective/Riccati velocity on all branch values. At most three PROJECTIVE branch values always supply the velocity by explicit interpolation, including the correct infinity condition. Hence this entire specified sector is excluded, and an arbitrary high-genus survivor must have at least four geometric branch values with a nonconstant cross-ratio. This is note 07.

The third item includes an actual construction of a lift on its sector, not only a consumer assuming the lift. For arbitrary branch configurations that construction is still missing. The nonconstant-cross-ratio sector is NOT excluded by these results.

## 2. Frozen research files, commits, blobs, and actual parents

All four files are under this directory. Creation used the exposed GitHub create-file action on main. Each file was remotely read back at its returned commit; each actual parent was subsequently verified through the Git commit API. These are Git hashes, not mathematical-verification hashes.

| File | Creation commit | Git blob |
|---|---|---|
| `04-two-orbit-picard-obstruction.md` | `1301534c0c05c21ef4069a14b618a2baed319dfa` | `c3a9532cd62911192fdb225d78e9eeebf82353af` |
| `05-polarization-and-ramification-obstruction.md` | `a33366bfbadf4702cc4ad25a535e3544552613f8` | `6e5b3ff9a81a3b838c13aecf838bcc5a354ea7b9` |
| `06-isotrivial-polynomial-control-and-polar-motion.md` | `9539a1dd04f00502edefbff430c40e3f8311f8b9` | `0a03a286f1b83c74d64d0b92b407e805d20ba01d` |
| `07-projective-branch-motion-and-three-value-exclusion.md` | `517da937dc8d01d7c9ff56f1ec6d71f6ed88c48d` | `f7551095ed22ce219d043eb0138e6c4a3578ecea` |

Actual parents, in the same order:

    c3a00cbe69812885261dc0cad823444318edc627
    8b8469c6ea34e242b35cfdb50b3ed495c4c489ea
    8270d686bcaae8d32ddaaf26bac929b2f02743df
    b88f912899d862616bd492dee3956b947859a9d1

Notes 05--07 retain their historical pre-write snapshots. The contents API preserved newer concurrent commits while creating these NEW files, so the actual parent can differ from that snapshot. Each difference was compared afterwards; no branch reset, force push, replacement tree or existing-file overwrite was used.

Note 04 consolidates the previous session's locally delivered two-orbit packet. That previous session did not push its attachment. Notes 01--03 already on main were read and preserved; their authorship and earlier commits are not claimed by this continuation. Concurrent notes 08--09 on integral directions and transverse generators are also preserved and are not dependencies of notes 04--07.

## 3. Actual independent reviews and their precise scope

| Review file in this directory | Git blob | Recorded scope |
|---|---|---|
| `05-luna-review-two-orbit-picard.md` | `057cd919762da0542d69b2eb4286dc1a80fb64c4` | INDEPENDENT-PASS-WITH-SCOPE for the two-orbit consumer and partial jets. The dual-completeness claims of note 04 were expressly NOT independently established. |
| `06-luna-review-polarization.md` | `d7a50f8f19a99f89fda52e78aa37d8cdfe762c98` | INDEPENDENT-PASS-WITH-SCOPE for the balanced Picard class, quotient/norm argument, connection formulas, complete principal-parts pairing and tau_R=2 tau_E. The source producer is open. |
| `07-luna-review-isotrivial-polynomial-control.md` | `298d3b6a4c9ca5bedce175c6da66ea33421a3a3f` | PASS WITH SCOPE for the actual-plane control, finite isotrivialization, unpointed lift, holomorphic basis and nonzero pairing. The control is non-Keller. |
| `08-luna-review-projective-branch-motion.md` | `91e312fec408a3293472c2926c67e4f4d26bf5b6` | PASS WITH SCOPE for the projective-motion equivalence, three-value interpolation/descent, finite Wronski argument and controls, conditional on the stated reviewed source/flow inputs. Arbitrary varying branch configurations remain open. |

The frozen author-file headers remain AUTHOR-PROOF as chronological provenance. These external review files record the subsequent scoped passes. Neither the headers nor this table assert a full gate or formal verification. Publication-level transitive dependency closure and the repository's cross-model review policy remain separate.

An exact clarification for integrations: rationality of the constant descent quotient C0/H does NOT alone contradict g(C0)>=2. The contradiction is that a SAME-SOURCE degree-zero boundary Picard class is both infinite-order by the original unit group and torsion by quotient pullback/norm. This is the argument actually proved in notes 04--05.

## 4. The constructive three-value proof can be reviewed independently of the long converse

Let q:C->P1 have degree mu and g>=2. Each branch fiber contributes at most mu-1 to Riemann--Hurwitz; hence there are at least three projective branch values. If there are at most three, there are exactly three.

After finite separable splitting, with the EXTENDED delta=d/dt:

* If infinity is branched, the two finite values alpha_1,alpha_2 determine

      h(T)=a1 T+a0,
      a1=(delta(alpha_1)-delta(alpha_2))/(alpha_1-alpha_2),
      a0=delta(alpha_1)-a1 alpha_1.

* If infinity is unbranched, all three values are finite and determine

      h(T)=sum_i delta(alpha_i)
                    product_(j!=i)(T-alpha_j)/(alpha_i-alpha_j).

The second polynomial has degree at most two. Uniqueness of a projective vector field with its prescribed values at three distinct points makes both constructions Galois invariant, so their coefficients lie in k. This descent retains every ramification point above every value, not just one chosen point per value.

Set V=D0+h(q)Dq. At a finite ramification point q=alpha+unit*z^e, the value equation gives the FULL e-jet h(q)=delta(alpha) mod z^e. Thus V(z) is divisible by z. At every unramified finite point h is regular, so V is regular, including unramified omissions. A multiple q-pole requires h affine and is preserved. A simple q-pole permits the quadratic term and may move while V stays regular.

These local checks construct a regular lift preserving Supp(R_q). The scoped-reviewed note-05 consumer then gives the original-source contradiction. Sections 2--3 of note 07 together with that consumer already prove the at-most-three-value exclusion. They do not require the converse's Wronski-map argument.

The Wronski argument proves the broader completeness statement: for an ACTUAL semilinear family over C(t), ramification-preserving regular lifting is equivalent to projective branch motion. It must not be replaced by a false assertion of infinitesimal injectivity at every Wronski point. The map is finite onto its image and may ramify; the proof uses an actual field-valued point in a constant finite fiber.

## 5. Exact remaining branch-motion equation

Let Delta_br(t,T) in k[T] be the monic squarefree polynomial of DISTINCT finite BRANCH values of the actual q-map, including every conjugate. Write

    Delta_br=T^d+c1(t)T^(d-1)+... .

This is NOT the old polynomial of every finite omitted value. Extra omitted points with e=1 are still in the complete source and regularity record, but not in this branch-value polynomial.

The exact projective-motion equation is

    (Delta_br)_t+(a2 T^2+a1 T+a0)(Delta_br)_T
       =(d a2 T+d a1-a2 c1) Delta_br.                  (5.1)

The additional infinity condition is

    a2=0 if any ORIGINAL q-pole has order m>=2.          (5.2)

For actual missing components with generic ramification e_j>=2, let

    p_j(w)=P|E_j, q_j(w)=Q|E_j.

The original-source adapter is

    q_j'(w)=p_j'(w)[a2(p_j(w))q_j(w)^2
                  +a1(p_j(w))q_j(w)+a0(p_j(w))]         (5.3)

for ALL those components and every conjugate point of p_j(w)=t. Here
[ kappa(b):k ]=deg p_j is a residue degree, not a ramification factor to insert again in a residue. The poles of q are obtained independently from the full normalization/compactification record. A guessed order discriminant cannot replace that data.

Within this branch-motion replacement, the unproved universal implication is that an arbitrary reduced high-genus polynomial Keller source satisfies (5.1)--(5.3), or cannot realize their failure. These results do NOT force the equations when four or more branch values have a nonconstant cross-ratio. Calling that source configuration impossible on the basis of the equations would assume the desired implication.

Other sufficient targets remain available but unproved: some regular two-closed-orbit lift from note 04; or an unpointed regular lift with vanishing polar-line-bundle connection class from note 05. These are not all asserted equivalent. The ramification-preserving lift used in (5.1) is one explicit sufficient condition, not a claim that all of lane E reduces to this one choice.

## 6. The balanced Picard class and the exact connection obstruction

Use notation that does not confuse a positive-degree line bundle with a degree-zero class:

    E=the complete q-pole divisor, deg E=mu,
    K_q=div(dq),
    D=(2g-2)E-mu K_q,
    T=O(E)^(2g-2) tensor omega_C^(-mu).                  (6.1)

It is D, equivalently T, whose infinite order contradicts torsion. O(E) itself has positive degree mu and cannot be torsion; constant polarized behavior does not make that positive-degree bundle torsion. The live PLAN sentence about the "pole-line-bundle class" should be made precise with (6.1) on coordinator integration. This handoff does not edit PLAN.

Conditional on the unique unpointed regular lift V=D0+hDq, the obstruction to a regular horizontal connection on O(E) is

    <tau_E(V),omega>
       =sum_(a q-pole) Tr Res_a(m_a V(z_a)omega/z_a)
       =-sum_(a q-pole) Tr Res_a(h omega/q).             (6.2)

It is evaluated on a COMPLETE basis of H0(C,omega_C), not a guessed subspace. On the original Keller source omega=f dq with f in the base localization of C[x,y]; the exact bounds are v_b(f)>=1-e_b at finite omitted b and v_a(f)>=m_a+1 at poles. Clearing only a nonzero polynomial in P produces original-polynomial representatives without altering generic-fiber valuations. It does not remove a special-value pole of the actual field V.

If V preserves Supp(R_q), the explicit coefficient a=-(1/2)Dq h gives a regular connection on O(E), and tau_R(V)=2 tau_E(V). This is the source connection used by note 07, not an assertion that commuting affine fields extend to C.

## 7. Mandatory controls and failure boundaries

The full control calculations are in the frozen proof files, not new receipts.

* For y^2=q^n+q+t, odd n>=5, infinity is branched. The quadratic coefficient is prohibited and the affine velocity equations fail. This rejects the NEW ramification-only criterion as well as the old full-boundary criterion.
* For y^2=q^n+t, h=q/(nt) succeeds generically and the actual t=0 pole remains. The localized source has the nonconstant unit y. Its unit divisor b-n infinity, with deg(b)=n, invalidates the original-unit premise exactly where required; it is not a Keller plane.
* E-SPECIAL/05's literal-Jacobian-one localized cusp has Delta_br=(T^k-t)^3+(9/4)T^2, k>=3. The projective equation first forces a0=0 and then a2=0, including the even-k unramified-infinity cases. The remaining two coefficients force both a1=1/(kt) and a1=0. Thus literal J=1, rational missing curves, irreducible smooth fibers and retained sheets on a Laurent cylinder do not provide (5.3).
* Note 06's whole-polynomial-plane family has every P-c irreducible, rational total field, constant generic units and a regular UNPOINTED compact lift, but

      <tau_E(V),x^l dx/y>=-2(-1)^l/[n(t^2+1)],
      0<=l<=(n-3)/2,

  for every odd n>=5. The two affine critical points are retained, and 2n-2 units of q-ramification lie on the retained generic affine source. It is not Keller and explicitly refutes automatic polarization from those weaker source properties.
* On the constant genus-two curve y^2=x^5-1 with q=1/(x-t), h=q^2 gives a ramification-preserving lift while its simple poles move. This tests the genuine weakening from full boundary tangency. Its total field is not the original rational plane field of the source consumer.

No point with e=1 is dropped from the actual source. No two points sharing a value are identified as source points. No derivation d/dt is replaced by a ramified-parameter derivative. No special-value extension, finite numerical rank, or basis completeness is inferred from these examples.

## 8. Concurrent work read without importing its open hypotheses

The successive main comparisons preserved the following relevant parallel work.

* E-SPECIAL's finite-geometric-monodromy consumer and its scoped review bypass literal special-value extension once a FULL generic logarithmic lift exists. Notes 04--07 here use the independent Picard/polarization route instead; they do not claim that concurrent result as their own.
* E-SPECIAL/09's geometric POINTED-symmetry descent concerns automorphisms preserving the ENTIRE original boundary. Its statement and source adapter were read. It is not used to turn a ramification-only lift or an arbitrary unpointed automorphism into a full pointed symmetry.
* C0's same-source Euler and trace-lattice calculations retain their stated conditional source-image hypotheses. They do not force a velocity pairing to vanish automatically.
* C0/e-residue-transport-20260920/01 supplies a finite stopping criterion and source-polynomial representatives for a GIVEN finite bounded correction chain. Its first sections were read at `d21ac8cf...`. Existence of the chain remains an assumption, so it is not a source producer for (5.1).
* E-GENERIC/08 and /09, authored by the concurrent Sol lane, develop integral-direction and transverse-generator restrictions at a missing divisor. Their statements were read and the files preserved. They do not supply a regular affine-linear source direction for every missing prime or the common branch velocity required here. They are not unacknowledged premises in notes 04--07.
* The clean-room external-candidate record was read at its CANDIDATE/UNREVIEWED scope. In particular a normal divisorial residue is not the tangential derivative q_j'/p_j'; that distinction remains binding.

## 9. Integration proposals, not dashboard edits

The current canonical PLAN already records the scoped polarization, control and projective-motion reviews. Reconcile wording and dependencies there without raising the universal E status:

1. Name the balanced DEGREE-ZERO class (6.1), not O(E), in the torsion contradiction.
2. Separate the proved at-most-three-projective-BRANCH-value sector, where interpolation constructs the lift, from the broader consumer for a hypothetical supplied lift.
3. Preserve the distinction between the full finite omitted-value polynomial of notes 01--03 and Delta_br in (5.1). The former includes all e=1 omissions; the latter is licensed only for the explicitly weaker ramification problem.
4. Do not mark the literal special-value extension theorem proved. The new route reaches a contradiction generically and does not repair the selected field on every compactified special fiber.
5. Keep R30_E_GENERIC_KELLER_COMPATIBILITY and the unrestricted inverse target OPEN. The remaining high-genus case has genuinely varying branch configuration. No characteristic-zero polynomial Keller counterexample was constructed here.

Publication/verification obligations still separate mathematical review, transitive imported hypotheses, actual gate execution and formalization. A proof of the three-value sector is not evidence that every source has three values. A scoped PASS is not a universal producer.

## 10. Literature provenance and one current-status correction proposal

The precise primary locators and read depths for the proofs are in notes 04--07: Stacks 0DSP and 0DST for curve Isom/automorphism schemes; 054H for constructibility; 07VJ for proper flat cohomology; 0BCX for norms; 0B5B for curve Riemann--Roch/duality. Gatto--Scherbak, On Generalized Wronskians, the primary author PDF, Sections 3.8--3.10, provides the Wronskian/ramification construction; printed pp.14--15 and the title page were visually inspected. The arbitrary-curve finite-ONTO-IMAGE lemma is proved in note 07 rather than attributed to a stronger uninspected statement.

Serre GAGA was checked only through the primary archive abstract/metadata in this continuation; the direct full PDF fetch failed. That limited read depth is explicit in note 05. The original source reduction and generic unit/coframe inputs are the previously reviewed Kaliman/186/187 records. Their exact coordinate transport and low-genus scopes remain dependencies. No priority claim follows from failing to find an identical formulation in a web search.

A NON-LOAD-BEARING correction is proposed for the shared literature/PLAN record, not silently used as a theorem here. The live PLAN still contains an assertion that complex JC3 is not known false. Terence Tao's primary exposition dated 21 July 2026, "A digestion of the Jacobian conjecture counterexample", explicitly presents a three-variable polynomial map, states its constant Jacobian -2 and three colliding preimages, and says the two-dimensional case remains open. The primary article's displayed formulas and geometric derivation were read during this continuation:

    https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/

This contradicts that unqualified CURRENT-status sentence in PLAN. The coordinator should reconcile its bibliography and time-sensitive wording against the primary record. No three-dimensional result is imported into an E proof here, no CAS replay of that example is claimed, and restriction to a surface is NOT a plane Keller counterexample without its own polynomial-A2 and Jacobian adapter. The existing warning against an unsupported dimension-three-to-two inference remains valid.

## 11. Synchronization and execution limits

Actual operations were live ref, directory, file, comparison and Git-commit reads; creation of the four new UTF-8 proof files on main; remote file/blob and parent verification; and primary-source web/PDF reading. The continuation refreshed at substantive proof/control checkpoints and before writes, compared newer heads, and reread altered instruction/PLAN material. In particular the final instruction reread at `b7fa714...` has AGENTS blob `ea708814186d891da2807b05ac5caf080701a50f` and workflow blob `f186ff3fa3055682a252fa4c2a9b25f30e444f4f`.

The comparisons of note 06's actual parent against its earlier snapshot showed instruction and parallel review changes, which were read; they did not replace the control's polynomial equations. Note 07's actual parent comparison added the control review and other lanes' files without altering its source consumer. Subsequent heads `3de7743...`, `b7fa714...`, and `d21ac8cf...` were compared, with new E-related statements read and unrelated work left untouched.

No local repository checkout or git pull was used. No CAS script, frozen registry, gate or Lean run was performed. Accordingly this handoff supplies no invented execution certificate and makes no claim about whole-repository gate coverage. All mathematical calculations are the written all-degree proofs at their stated hypotheses. The final delivery should report this handoff's returned commit and its subsequent remote readback/final main ref; its own future hash is intentionally not guessed.
