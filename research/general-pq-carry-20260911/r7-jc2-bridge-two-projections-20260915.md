# R7 bridge: universal translated two-projection normal form

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF; independent review pending.**
Companion: `r7-jc2-bridge-constant-polar-endpoint-20260915.md`, abbreviated CP below. U1 means the reviewed `u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md`.

## Working packet and exact scope

**TERMINAL CLAIM:** for every source pair in CP's hypotheses, give a complete two-ended root-projection representation with corner-computable endpoint counts, all source marks, and one global pair; conversely reconstruct the same polynomial source pair. This repairs the opposite-endpoint interface by an explicit translation, not by asserting a false property of the old coordinates.

**HYPOTHESES:** CP's source rectangle, pure highest-y rows, actual starting face and source Jacobian; rho>h>=1, gcd(rho,h)=1; 1<m<n coprime in the JC2 application. Every original mark is imposed by CP(5). No primitivity of the common face polynomial is assumed. kappa!=0 for the Keller application.

**FIRST GAP AFTER THIS THEOREM:** no remaining opposite-endpoint existence or same-pair gluing obligation for this translated interface. Applying a *specialized* H5 support-dependent exclusion remains unjustified without its own hypotheses; the theorem does not supply universal residual emptiness or adapted collapse.

**FALSIFIER:** a missing root character, a rank-zero stratum discarded as generic, a mode with a nonzero homogeneous bracket row, loss of a source mark, or two endpoint projections built from different F's.

**CHECK:** exact root-unit expansions from two independent formulas, direct brackets, deck characters, moment triangularity, and inverse source reconstruction; executable checker supplied with the bridge contract.

## 1. Notation

Use the SAME F=F_m and G=F_n from CP(1):

    F=P(1+u*t^rho,t^-h),  G=Q(1+u*t^rho,t^-h),
    J(F,G)=-h*kappa*t^e, e=rho-h-1>=0,
    S=mW, T=nW, a=h*mV, b=h*nV,
    F_top=a_m*M^m*t^S, G_top=a_n*M^n*t^T,
    F_bottom=tau_m*t^-a, G_bottom=tau_n*t^-b.

All four face scalars are nonzero. Set

    gamma=gcd(W,r0,e_1,...,e_l),
    chi=gcd(r0,s0,e_1,...,e_l).

Then chi=gcd(gamma,s0), because W=rho*r0-h*s0. In particular chi divides gamma, but they need not agree. The raw rational-coefficient high index is m*gamma, whereas the plane-face power index is chi. The cover degree h and the source top-vertex gcd d=gcd(U,V) are different quantities.

All fractional series below are expanded from F itself, not from an independently specified germ. Choose a leading scalar root at each end once. The two choices need not agree; their scalar effects are absorbed in the separately fixed endpoint coefficients.

## 2. Two projections before imposing deck invariance

Define

    T_k=[F^(k/(m*gamma))]_(t>=0,infinity), 0<=k<=n*gamma,
    N_k=[F^(k/a)]_(t<0,zero),             1<=k<=b.       (8)

Both projections are finite Laurent expressions over C(u); in fact every N_k has coefficients in C[u], since its leading angular coefficient is constant and its unit has coefficients in C[u]. Then

    G_+=sum c_k T_k,    G_-=sum d_k N_k                 (9)

is equivalent to vanishing of all bracket rows >=S-1 and <-a-1, respectively. The coefficients c_k,d_k are complex constants; all of them are initially retained.

**Proof.** For the high endpoint, the leading-row operator on d(u)t^j is j A_+' d-S A_+ d'. A nonzero rational kernel exists exactly when S divides j ord_xi(A_+) at every place, that is, when W/gamma divides j. Its one-dimensional kernel is the leading term of the corresponding full root series. Subtracting the projected root lowers the remaining nonnegative degree. The omitted negative tail contributes only below S-1. This finite descent includes degree zero and proves both completeness and uniqueness.

At the low endpoint, A_-=tau_m is constant and the leading-row operator on d(u)t^j is a*tau_m*d'. Its rational kernel consists of constants for every negative integer j. The series F^(k/a) has lowest degree -k and nonzero constant leading coefficient. Subtracting N_k therefore raises the lowest degree one step at a time. Its omitted nonnegative tail contributes only at degrees >=-a-1. Finite ascent proves completeness and uniqueness. The leading degrees of the T_k's are distinct, as are the lowest degrees of the N_k's. QED.

The source row e lies between -a-1 and S-2: CP gives a>0, while H6 has W>=rho, so e<=S-2. Hence all rows eliminated in (9) really are homogeneous, without a low-source compatibility exception.

## 3. Exact deck-character selection, with no primitivity assumption

For zeta^h=1 the source cover has deck action

    sigma_zeta(u,t)=(zeta^-rho*u,zeta*t).               (10)

The translation by 1 does not change it: 1+u t^rho and t^-h are invariant. Therefore the actual F,G, and separately G_+,G_-, are invariant.

**Theorem (character selection).** In (9), source deck invariance is equivalent to

    c_k=0 unless (gamma/chi) divides k,
    d_k=0 unless h divides k.                          (11)

This is ONLY the deck condition; the inequalities and all other source marks are still imposed by CP(4)--(5).

**Proof.** Write F=A_+ t^S U_+(t^-1), U_+(0)=1. Both F and A_+t^S are invariant. The unique unit power U_+^(1/(m gamma)) is consequently invariant. A chosen leading root has angular factor

    a_m^(1/(m*gamma)) * u^(r0/gamma)
       * product_i(u^h-lambda_i)^(e_i/gamma)

and t degree W/gamma. Its deck character is zeta^(-h*s0/gamma). This exponent is an integer because gamma divides W and r0. Thus T_k has character zeta^(-k*h*s0/gamma). It is invariant for every h-th root zeta precisely when gamma divides k*s0, or (gamma/chi) divides k.

Similarly write F=tau_m t^-a U_-(t), U_-(0)=1. Since a=h*mV, U_- is invariant. A chosen a-th root of F has character zeta^-1, hence N_k has character zeta^-k. The cutoffs t>=0 and t<0 commute with (10), because (10) preserves every t degree; this is a proved property of this diagonal action, not a claim that arbitrary toric substitutions commute with projection.

Finally, the T_k are C-linearly independent by their distinct highest degrees, and the N_k by their distinct lowest degrees. Decompose an invariant sum into the characters of the finite cyclic group, then use that independence on every nontrivial character. Each forbidden coefficient is zero individually. Conversely a sum of the allowed characters is invariant. QED.

For example rho=3,h=2,r0=2,s0=1,e_1=2 gives W=4,gamma=2,chi=1. The raw high root F^(1/(2m)) is anti-invariant under (u,t)->(-u,-t). Exactly the even raw high indices descend. This example checks the distinction between the rational-coefficient index and the marked plane index; it is not asserted to be a realized GGV counterexample corner.

## 4. The universal repaired normal form

Reindex the allowed modes in (11). Then every translated marked Keller pair has the UNIQUE representation

    G = sum_{j=0}^{n*chi} C_j [F^(j/(m*chi))]_(t>=0,infinity)
      + sum_{j=1}^{n*V} D_j [F^(j/(m*V))]_(t<0,zero).   (12)

Its top and bottom constants are fixed by

    C_(n*chi) * lc_infinity(F^(n/m)) = a_n*M^n,
    D_(n*V) * lc_zero(F^(n/m)) = tau_n.                 (13)

Equivalently they are a_n/a_m^(n/m) and tau_n/tau_m^(n/m), with the relevant separately chosen branches. They are nonzero. Formula (12) has n*chi+n*V-1 *unfixed complex endpoint coefficients before the remaining source marks*, not a claim about the dimension of the solution set. Additional marks can impose more equations or make the system empty.

Every lower fractional mode in this formula remains. In particular coprimality of m,n has NOT been used to set chi=1 or V=1. Formula (11), not a primitivity assumption, explains exactly which modes were removed from the larger raw representation.

## 5. Complete finite residual equation

For a finite F obeying CP's translated marks and endpoints, build G by (12), impose its full CP(4)--(6) marks, and put

    Qres=J(F,G)+h*kappa*t^e.

By sections 2--3, Qres is supported in

    -a-1 <= t-degree <= S-2.                            (14)

Thus the entire remaining source condition is the finite list of rational-function identities [t^k]Qres=0 for every k in (14). All negative, zero and positive rows are retained. After clearing only explicit nonzero denominators from the top-root calculation, these are finite polynomial coefficient equations; face scalars and kappa may be kept nonzero by inverse variables. No coefficient stratum is removed by a generic minor.

Equivalently, over the coefficient-root field define

    I_j=[t^-1](G*F_t*F^(-j/S)),       j=-a,...,S-1.

Then (14) vanishes if and only if

    I_j'=h*kappa*[t^-1](t^e*F^(-j/S)) for EVERY j.      (15)

Indeed, the identity

    d_u(G F_t F^q)-d_t(G F_u F^q)=-F^q J(F,G)

and the vanishing of the residue of a Laurent derivative give necessity. Write F^(-j/S)=A_+^(-j/S)t^-j(1+lower t powers). Pairing this with the basis t^-a-1,...,t^S-2 gives an upper-triangular matrix, with nonzero diagonal A_+^(-j/S). This proves sufficiency, not merely a selection of necessary moments. All expansions use the SAME F as (12).

## 6. Full equivalence and universal coverage statement

Combine (12), (13), (14) or (15), and ALL translated inverse-image marks CP(4)--(6). These data are equivalent to a polynomial source pair with the original rectangle, original prescribed starting face, pure highest-y rows, all other original marks, and J(P,Q)=kappa. The forward implication was proved above. Conversely CP(4)--(5) reconstructs the unique original P,Q; the exact residual equation supplies their constant Jacobian by CP(3).

For a hypothetical JC2 counterexample, first choose a B-attaining one and the standard representative supplied by GGV Corollary 5.21, with the tracked preparation described in H6 section 1. For each of its actual starting corners, H6 supplies CP's source data, and CP section 3 proves the pure highest-y premise. Hence this construction applies to EVERY such corner. It is an existential minimal-counterexample reduction, not a claim that an arbitrary initial nonminimal counterexample becomes B-attaining by coordinate changes. Every subsequent operation is specified on one chosen global pair.

This gives a proved replacement for the formerly conditional *corner-only two-projection interface*. It changes the coordinate prescription and transports the marks, so it is not a proof that U1's original unshifted endpoint is fixed by the starting face. It supplies both actual endpoint faces from one global pair without any assumed opposite-endpoint classification.

The general H9 source-face/cone statements and H10 raw moment/primitive statements require the common-power top, actual polynomial angular coefficients, the nonzero monomial source and the full marks. These hold here. Any support-dependent specialized H5/H9/H10 estimate must use the inverse-translated marks, or be applied back in the original chart. Its old numerical polygon bounds are not invariant under the translation.
