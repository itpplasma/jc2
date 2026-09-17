# R24 hostile review of the pinned R23 inputs

17 September 2026. Base: `23017138b9b7b71a880e78a8e00c6c78bdd06359`.
Terminal verdict: **OPEN**. This is a fresh reconstruction of the three specified R23 arguments, not a claim that a checker proves them. The derivations are independent of the producer calculations, but this conversation does not supply a distinct outside reviewer. Accordingly the repository evidence status remains **AUTHOR-PROOF**; the PASS verdicts below are scoped in-session reconstruction verdicts, not author-versus-reviewer promotion. New R24 consequences also remain **AUTHOR-PROOF**.

## A. Simple-cluster divisibility: scoped reconstruction PASS

Work over K=C(p). The reviewed finite-limit/Chau input says that at a simple nonzero face root there are r distinct target conjugates, all source indices one. Write the source roots z_i=alpha+a_i t+O(t^2). Direct differentiation in the actual toric chart gives

    x dy=-2t^-2 dt-t^-1 dz/z,
    Res_i(x dy)=-a_i/alpha.

The polynomial one-form Q dP+kappa x dy is closed: dQ wedge dP=-kappa dx wedge dy. Its polynomial primitive exists by termwise integration, so its restriction to each P-fibre is exact. Every individual residue, not merely their sum, is zero. Thus a_i=0.

Apply Weierstrass preparation to **F-p t^(r delta)**, not silently to F. The parameter changes no coefficient used below because r delta>=3r>2r. In the product of r factors (z-alpha-O(t^2)), replacing k factors costs at least t^(2k). Multiplication by a regular Weierstrass unit cannot lower the z-alpha order. Hence ord_alpha p_j>=max(0,r-floor(j/2)), j<2r.

For even u=2d and a maximal-span squarefree face, C=z^(d-v)f(z), deg f=d, f(0)!=0. Native row 1 is z^(r(d-v)+1) times a polynomial of degree at most rd-1. It is divisible by f^r, of degree rd. It is therefore zero. This also checks the support endpoint independently of the R23 deficit notation.

No repeated-root extension or later-row vanishing is promoted.

## B. Pre-parameter nonsplitting: scoped reconstruction PASS

Use the complete discretely valued field K((t)), with K=C(p). A branch in a degree-k factor generates an extension of degree at most k. Its residue field has degree at most k over K (the valuation degree inequality suffices). The finite value of polynomial Q lies in that residue field. This is the missing explicit justification for the coefficient/residue-field sentence in the R23 proof; one need not assume that a whole Puiseux series has a preassigned constant coefficient field.

Assume inductively that all roots have the same complex prefix up to the next order n<delta. In the translated equation the initial root multiplicity remains r. The next characteristic polynomial is obtained at weight rn<r delta, before -p t^(r delta) can appear. Its coefficients are complex constants. If it has two distinct roots, Hensel lifting yields a proper factor of degree k<r over K((t)). The target residue then has degree at most k, contradicting the reviewed degree-r target orbit. Otherwise the single characteristic root is a complex constant and extends the common prefix. Index-one branches ensure the orders are integers. The induction gives the claimed prefix through delta-1.

This argument uses the already reviewed target-degree conclusion; it does not prove that conclusion from local geometry. It does not identify source ramification with target degree, and it makes no assertion about repeated face roots.

## C. Low rows: scoped reconstruction PASS

With p1=0 and delta>=3, the row-1 equation has a nonzero regular solution only if s-1/delta is an integer, which it is not. Thus q1=0. With D2=r q2-s beta C^(s-r)p2, row 2 is

    C^(r-1)[delta C D2'-(s delta-2)C'D2]=0.

The same root-valuation argument gives D2=0. The full row-4 forcing, after p2=C^(r-1)h, is cancelled by

    D4_part=beta*s*(s-r)/(2r)*C^(s-2)h^2.

Direct symbolic differentiation verifies the sign and coefficient. Homogeneous resonances at delta dividing 3 or 4 remain allowed. This proves that the displayed row-4 term is not an obstruction; it does not prove that all later rows are harmless.

## Provenance and checks

Read the complete current PLAN, R23 graph, R23 notes 00/01/02, current route ledger, and `research/r17-rns-terminal-solver-20260917/00-working-packet.md`. All five worker heads were unchanged from the already reconciled state; no new ingestion was needed.

The supplied R23 checker was rerun from its actual uploaded source: **251/251 PASS**, including identity/shears, Briancon, rational Kummer and corrected-pole controls, repeated-root and D-adic carry, composite-root, (2,5), and r=1. This was a replay of the supplied R23 audit, not of every historical producer. R24 adds a separate symbolic checker with a Fraction-based root oracle.

Shell `git ls-remote` failed with `Could not resolve host: github.com`. GitHub connector reads and writes are used instead. Full repository gate and Lean build were not run; no frozen full-gate PASS is asserted. This limitation is distinct from the scoped checks actually executed.

## Literature boundary

Chau, arXiv:0710.5212, Sections 2-4, defines the associated Newton-Puiseux prefix sequence and tracks characteristic polynomials, root multiplicities and the degree ratio. The primary PDF was read; page 3 was also checked visually. The two requested later screenshots failed, while their parsed mathematical text was available. Nothing here is advertised as a new Newton-Puiseux principle. The additional R24 task is global Laurent divisibility plus the literal native-rectangle pullback, proved separately below. The checked corpus is these repository packets and that primary paper, not an exhaustive novelty search.
