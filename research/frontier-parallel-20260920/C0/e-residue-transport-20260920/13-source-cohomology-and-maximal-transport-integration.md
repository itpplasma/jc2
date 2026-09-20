# E continuation: bounded source cohomology, maximal polynomial transport, and exact remaining gap

20 September 2026. **Integration proposal; new results and repairs remain AUTHOR-PROOF pending fresh Luna review.**
Authoring route: GPT-6 Astra Pro. Initial live main: `33ae6c7ea59fa8d4c6e57950b9db39db11aef77e`. Pre-write live main: `a85dd99157739ba6a64d9609db03ebfbc535c6b7`, freshly resolved and unchanged after the last repair. This file is inside the original C0 authorization and does not edit shared dashboards or overwrite concurrent E-GENERIC work.

## 1. Actual remote commits and readbacks

All files below are in this directory. Each write succeeded through the GitHub contents API on main and was fetched remotely at its returned commit. This is not a claim that a local checkout or `git push` was executed.

| File | Commit | Remotely fetched blob |
| --- | --- | --- |
| 10-residue-density-correction.md | 1e02ffa1d648fe0c1688456c7b7827048774b147 | 0bfa0102bcc97297891ccce7294e471507968de6 |
| 11-bounded-representatives-of-source-cohomology.md | 328fb54cf2a361d4e6ecfb767260a6e4ce85c8a7 | d22a4cced1de18a0c0d958b0343d4b2be878935b |
| 12-maximal-polynomial-bounded-connection.md | 9cd4107ca5b6314506b06335a481d2da4a96cce5 | 15c2f2b5d43f4026a42a9985630263b97775f64b |
| 05-filtered-polynomial-de-rham-core.md, repaired | 820852a9afb119ab5baba32f7e6b7549eb5bdacb | fe1e675d28f442aff312c72ffdc648a5678670c4 |
| 06-bezout-infinity-repair-matrix.md, repaired | a2cee18da3a678b86d940bebd960c28ab6016b7b | dd3b712007bbef7afb66668de492c8b0f3a5ffcc |
| 07-bezout-repair-equals-residue-obstruction.md, repaired | a85dd99157739ba6a64d9609db03ebfbc535c6b7 | 24e3596aa9806373140bcbb899131bb82d3d42fc |

Intermediate main comparisons incorporated `f6918bbd85e40898f9f9ea99698d357f39050d78`, `3b0870baad653c58bf3e4672e9723f9f4c75768f`, `6ed5a892850f6a5f0c42d879224617e26c17681d`, and `76ef17b5e6e6271f2b86f740d118bd46f600a4a2`. They added context-helper repair, D0/B0 work, an E Weyl control/review and shared integration, without modifying the new source-cohomology inputs. Concurrent changes were preserved. No reset, force update or shared-file replacement occurred.

## 2. The mathematical gain

Use the actual genus-g>=2 generic P-fibre, complete finite omitted divisor S_f, all q-poles T, weighted counts s_f=deg S_f and s_i=deg T, and the full E spaces Fcal,Acal. Let d count DISTINCT finite omitted values, not source points, and rho be the complete source-residue pushforward into V=k[T]/Delta.

Packet 11 proves the source-level representative statement

    im(Fcal -> H1_dR(C minus S_f))=ker ell_q,
    ell_q([omega])=sum_b Tr(alpha_b*Res_b omega),
    dim im=2g+s_f-2,
    dim ker(Fcal -> H1_dR(U))=g+s_i-1.

Thus ALL compact 2g-dimensional cohomology and all s_f-d same-value residue-cancellation classes have complete pole-bounded representatives. A finite basis can be represented by ORIGINAL source polynomials after recording one common P-denominator multiplier. This is a full-space construction, not a holomorphic-subspace or guessed RR-basis test.

The actual finite-pole complex

    N^vee --Dq--> I_(S_f)^(-1)*(N^vee)^2

computes H1_dR(U). The projectable density connection is the actual
Gauss--Manin connection on this open-curve complex and is independent of the
chosen polynomial representative of the boundary velocity. The vector-space
preimage of the source-trace-zero residue kernel has dimension
`2g+s_f-d` and has complete bounded representatives. The reviewed packet does
not establish that this preimage is a Gauss--Manin differential submodule:
preservation of the filled-pole space and its infinity residue conditions
requires a separate `T`-preserving lift.

The remaining bounded residue quotient is exactly the d-2 dimensional space

    W={r:tau(r)=tau(T*r)=0}.

Its failure of horizontality is not hidden in compact cohomology. High genus alone cannot be used to deny the bounded representatives just constructed.

## 3. The maximal polynomial transport problem is completed at its stated scope

Let Kflat be the reviewed maximal nabla-stable subspace of W. Packet 12 constructs

    Mstar=C[x,y] intersect rho^(-1)(Kflat)

as a finite free C[P]-module, and proves that ONE nonzero h(P) and fixed maps A,T_h give

    h(P)D0 f=T_h f+Dq A(f) for EVERY f in Mstar,
    T_h(p(P)f)=h(P)p'(P)f+p(P)T_h f,
    T_h(Mstar) subset Mstar, A(Mstar) subset M_A.

All iterates stay original polynomials in the same complete pole bounds. No new denominator is chosen at each iteration. The proof corrects a finite polynomial basis once, then extends by the stated semilinear rule.

The same packet proves maximality: any source-polynomial submodule admitting such a bounded corrected connection with a nonzero base multiplier lies in Mstar. Under the separately reviewed cofinite projection,

    dim Kflat = r-rank M_D,
    rank_C[P] Mstar=3g-1+s_f+s_i-d+dim Kflat,
    dim represented cohomology=2g+s_f-d+dim Kflat.

For irreducible D, Mstar is precisely the bounded source-trace-zero module; it is not zero and still contains representatives of all compact classes.

This is an existence theorem on the actual source, not only an obstruction criterion. It does NOT finish E: T_h is a module connection, not a derivation or a complete-curve vector field; hD0 has base speed h, and h need not be constant. No all-special-value extension of the original d/dt lift is inferred.

## 4. Repairs which must propagate to dependent applications

Packet 10 gives a decisive all-odd-degree control against E-GENERIC/15 equation (7.4). For H=Delta_q*D0-Delta_t*Dq, A=Delta_q mod Delta, and c=-Delta_t/Delta_q mod Delta, the correct formulas on the full finite E pole lattice are

    rho(Hf)=nabla(A*rho(f)),
    rho((H-Delta_tq)f)
      =A*nabla(rho(f))+c*Delta_qq*rho(f).

The previous formula omitted the last term. The corrected operator subtracts Delta_tq+c*Delta_qq. The countercontrol t=y^2-q^n, f=1/(2y^2), n odd >=5 has Hf=0 but A*delta(r_b(f))=-(n-1)/(n*t). It satisfies the full E bounds on its localized source. It is not a Keller-plane counterexample.

The newer projectable operator Dc=D0+Dq(c*-) is correct and survives. Stability of the normalization, missing ideals and codifferent is not retracted by this density correction. The issue is the attempted passage from a nonprojectable field to relative differential residues.

The revised packet 05 restores the correct infinity formula

    D0(z)=z*delta_z(u)/(m*u-z*u_z), q=u*z^(-m),

and withdraws the unsupported finite-only Rees identification. Its valuation conclusion and the explicit bounded quotient survive. It also distinguishes an arbitrary polynomial ONE-FORM primitive from a Dq-primitive in M_A.

The revised packet 06 proves finite legality only for C_f,G_f, not for the worse terms D0f,Dq(C_f) separately. Their finite principal parts may cancel.

The revised packet 07 uses P_J=H0(O(Kq+J)/O(Kq)), not L(Kq+J)/L(Kq). Its repaired divisor exact sequence gives the same generic obstruction R_delta*Lambda. It keeps J=0 and generic-versus-polynomial specialization separate. Thus the Bezout repair remains a re-evaluation of the old obstruction, not a new vanishing proof.

Minor reading clarification: packet 11, Section 3, refers to 'Section 10 of the preceding correction packet'; the intended reference is packet 10 itself.

## 5. Exact unfinished source implication

No terminal E, C0 or unrestricted JC2 parent is closed. The maximal bounded connection theorem shows exactly what a new source-forcing argument must add: it must force at least one residue direction OUTSIDE Kflat into a bounded corrected source domain, or furnish a different incompatible source identity. Finite lattice stability, a bounded representative of a compact class, an ambient polynomial primitive, and one stable residue vector do not do that.

In particular, asking only for a simultaneous bounded connection on compact cohomology or bounded trace-zero classes is now a solved subproblem and cannot be treated as the missing contradiction. Asking to make the module connection a scalar first-order derivation is a genuinely additional condition; it is not supplied by the finite-basis construction.

The original full generic logarithmic-lift route and its special-value variants retain their own open hypotheses. The maximal-domain result neither assumes nor proves those hypotheses.

## 6. Finite fresh Luna obligations

Review the new and repaired statements separately; do not promote them from an earlier leaf PASS.

1. Packet 10: reconstruct the moving-base local residue calculation and the monomial hyperelliptic countercontrol, including e=1, residue degrees, and the nonprojectable/projectable distinction.
2. Packet 11: verify the higher-pole de Rham quasi-isomorphism, the proper-curve acyclicity, and the independent-constant jet lifting at EVERY infinity point. Check the dimensions with multiple infinity points and multiple source points sharing one value. Distinguish all 2g compact classes from the g holomorphic forms.
3. Packet 12: reconstruct the source C[P]-basis and finite freeness, verify the simultaneous basis corrections and fixed h, then prove maximality from the actual residue map. Confirm that the construction is not a derivation and does not imply h=1 or an unscaled infinite chain.
4. Repaired 05--07: verify the unit-derivative denominator, complete filtration, finite cancellation bounds, quotient-sheaf exact sequence, and sign of the residue evaluation. The older filtered-core review does not certify these revised arguments.

The mandatory tests are the identity/empty-boundary branch where relevant, the monomial and non-affine hyperelliptic controls, multiple infinity points, e=1 omissions, same-value source multiplicity, and special imprimitive versus legal generic projection. A finite checker must retain the original equations and the specification-to-code map.

## 7. Literature and execution boundary

Primary HTML inspected during this continuation: Stacks 0B5B (curve Riemann--Roch/duality), 0C1B (characteristic-zero ramification/differential orders with residue degrees), and 0FMU (logarithmic differential residue sequence). Packet 11 states the source adapters and reconstructs the higher-pole comparison. These are classical inputs, not claims of priority.

The existing finite transport/flat-core review 08 was read and reused only for its exact unchanged scope. The newer all-strata logarithmic lifting and sharp infinity packets were read at their author status. None of the present files is an independent review of those results.

Actual validation in this turn consists of primary-text reading, written mathematical derivations and controls, successful remote contents commits, and remote file/blob readback. No mathematical CAS, repository gate, Lean build, remote-model consultation or fresh Luna execution was performed. New mathematical statements remain AUTHOR-PROOF and repaired statements AUTHOR-REPAIR. Final live-main verification is reported separately after this commit; this note does not predict its own SHA.
