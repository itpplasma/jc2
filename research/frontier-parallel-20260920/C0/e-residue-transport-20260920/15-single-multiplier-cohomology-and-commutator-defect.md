# E continuation: one polynomial multiplier reaches arbitrary relative classes

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**. No CAS, repository gate, Lean run or independent review is claimed.

New input: packet 14, commit `f0d66072fb9e25cec5b60aee3960bdd3e1b0e200`, remotely fetched blob `1df09728706315eb4da84610fa9b1be16413bd26`. Pre-write main: `57cf3c86e325104c0a1deb1d0a435e90f69dfcaf`, after comparisons through `cb5e752504a8a2a6bf7bdc4a1fa451d6d8856541`. Intervening changes added strategy/graph/literature integration and a separate nonproper-set pilot, not changes to this packet's source modules. No shared file is overwritten.

## 0. The changed mechanism and its outcome

Packet 14 realizes arbitrary maps on finite saturated polynomial source modules by relative differential operators. Here integration by parts converts ALL those operators, in relative cohomology, into ONE polynomial multiplier. This proves an actual-source access theorem for the NONFLAT residue directions as well as the flat ones.

The multiplier does not automatically preserve the bounded connection. We compute the exact defect of that attempted extension: its moment is -h*Lambda(g), independently of the chosen multiplier or polynomial interpolation. Thus algebraic access to a nonflat class is now constructed, but access is not bounded transport of that class.

## 1. Source, quotient, and theorem

Use packet 14's P-only hypotheses:

    S=C[x,y], P nonconstant and without affine critical points,
    every closed P-fibre irreducible,
    A0=C[P], D=-P_y*partial_x+P_x*partial_y.

Let M be a finite free, base-saturated A0-submodule of S, with basis f_1,...,f_r. Put

    H_pol=S/D(S).                                                (1.1)

This is an A0-module, NOT an S-module: the additive derivative image D(S) need not be an ideal. Brackets [g] below denote its classes.

For a normalized Keller pair, D=D_q and multiplication by dq identifies (1.1) with relative polynomial de Rham cohomology. Its base localization is the actual H1_dR(U/k). For the P-only statement one can choose polynomial A,B with A*P_x+B*P_y=1; the relative form eta=-B*dx+A*dy satisfies eta(D)=1 and generates Omega_(S/A0). Then dg=D(g)*eta in relative differentials. Thus the same interpretation holds without assuming a mate.

**Theorem MD (single-multiplier density).** The A0-linear map

    nu_M:S -> Hom_(A0)(M,H_pol),
    nu_M(b)(f)=[b*f],                                            (1.2)

is surjective. More explicitly, for ANY polynomials g_1,...,g_r there exist ONE b in S and polynomials z_1,...,z_r in S such that

    b*f_i-g_i=D(z_i),  i=1,...,r.                                (MD)

All equations hold on the whole original plane, without clearing an additional base denominator. Consequently they hold after specialization to EVERY finite P=c. They do not impose the E pole bounds on b or z_i.

## 2. Polynomial Green identity, with the full product rule

Let D_rel=S<D> be the Ore algebra, with

    D*a=a*D+D(a).

For H=sum_(j=0)^n a_j D^j, a_j in S, define its formal adjoint by

    H^*=sum_(j=0)^n (-D)^j o multiplication(a_j),
    b_H=H^*(1)=sum_(j=0)^n (-1)^j D^j(a_j).                     (2.1)

This is the algebraic anti-involution fixing S and sending D to -D. It respects the displayed Ore relation. No analytic inner product, integration measure, or boundary condition is being imposed.

For every f in S there is the exact polynomial identity

    H(f)-b_H*f=D(B_H(f)),                                        (2.2)

where

    B_H(f)=sum_(j=1)^n sum_(l=0)^(j-1)
                  (-1)^l D^l(a_j)*D^(j-1-l)(f).                 (2.3)

For each j, differentiating its inner sum cancels adjacent terms and leaves a_j*D^j(f)-(-1)^j*D^j(a_j)*f. Summing proves (2.2), including the zeroth-order term. For j=1 this is a*D(f)+D(a)*f=D(a*f); for j=2 it is a*D^2(f)-D^2(a)*f=D(a*D(f)-D(a)*f).

In particular

    [H(f)]=[b_H*f] in H_pol.                                    (2.4)

Equation (2.4) is an identity for the indicated f and H. It does NOT define an action of S on H_pol or claim that H descends to that quotient.

## 3. Proof and all-fibre nature of the density theorem

By packet 14 there are polynomial relative operators L_i of order at most

    N=deg(P)*max_i deg(f_i)

with L_i(f_j)=delta_ij. Form the operator

    H=sum_i multiplication(g_i) o L_i.

It satisfies H(f_j)=g_j, with polynomial coefficients and order at most N. Set

    b=H^*(1), z_j=-B_H(f_j).

Equation (2.2) gives exactly (MD). This proves surjectivity, because M is free and every tuple of classes in H_pol has polynomial representatives g_i.

The construction uses no localization: all differentiations, sums and products stay in S. Reducing (MD) modulo P-c gives the same identities with the induced derivation D_c. In fact

    H_pol tensor_(A0) C_(t=c)
       = S/(D(S)+(P-c)S)
       = S_c/D_c(S_c),                                        (3.1)

by right exactness of the quotient and D(P)=0. The fibre is smooth, and D_c is nowhere zero; its dual eta_c identifies (3.1) with H1_dR(P=c). No constancy of the dimensions of these groups is inferred.

A useful equivalent identity is

    [f_j*L_i^*(g)]=delta_ij*[g]                                (3.2)

for every g in S. This follows by applying (2.2) to H=m_g o L_i. It supplies cohomological coordinate functionals even when H_pol is not known finite over A0.

## 4. Exact kernel and the failure of automatic left divisibility

Let

    Ann(M)={K in D_rel : K(f_i)=0 for every i},
    E_M={K^*(1): K in Ann(M)}.                                  (4.1)

Ann(M) is a LEFT ideal in D_rel. E_M is an additive A0-submodule of S; no claim that it is an ideal is made.

**Theorem AK.**

    ker(nu_M)=E_M,
    S/E_M ~= H_pol^r as A0-modules.                             (4.2)

One inclusion follows from (2.4): if K kills every f_i then [K^*(1) f_i]=0. Conversely suppose b*f_i=D(z_i) for polynomials z_i. Interpolate an operator B with B(f_i)=z_i by packet 14. Then

    K= multiplication(b)-D o B

annihilates M, and K^*(1)=b because (D o B)^*(1)=B^*(-D)(1)=0. This proves the other inclusion. Surjectivity in (4.2) is Theorem MD.

There is also exact operator division:

    H=D o B_H + multiplication(H^*(1)).                         (4.3)

Here B_H is the operator in (2.3). Thus

    H in D*D_rel  iff H^*(1)=0.                                 (4.4)

The set D*D_rel is a RIGHT ideal (the image of left multiplication by D); it must not be called the annihilator left ideal in (4.1).

For an interpolating H with H(f_i)=g_i, one can change H by an operator annihilating M so that the new operator belongs to D*D_rel if and only if

    H^*(1) in E_M  iff [g_i]=0 in H_pol for ALL i.                (4.5)

So increasing operator order or changing the interpolation cannot manufacture relative primitives. It only changes the representative of the SAME tuple of cohomology classes. This is a complete evaluation of the proposed operator-divisibility mechanism, not an assertion that those classes vanish.

## 5. Rank one: any fibre-primitive polynomial reaches every relative class

Call u in S nonzero fibre-primitive if no polynomial P-c divides u. Under the irreducible-fibre hypothesis, A0*u is base-saturated. Indeed, if a(P)u/b(P) is polynomial with coprime a,b, every factor P-c of b(P) must divide u in the UFD S, a contradiction unless b is constant.

Theorem MD with M=A0*u gives

    S=u*S+D(S) as additive A0-modules.                           (5.1)

Thus every relative cohomology class has a representative divisible by this one prescribed u. This is not the false assertion that D(S) is an ideal.

Any nonzero polynomial has only finitely many vertical factors P-c; removing their full product gives a fibre-primitive polynomial. If the polynomial originally belongs to an exact saturated bounded source lattice, that division keeps it in the lattice. No P-c factor is being inverted on the whole source: its polynomial quotient is explicitly taken in S.

## 6. Actual construction reaching a nonflat E class

Now impose the actual normalized polynomial Keller source and the complete generic genus-at-least-two data of packets 01, 11 and 12. Keep the FULL boundaries, the coefficient field k=C(P), the E spaces Fcal,Acal and the separately defined value algebra V. All residue-field traces remain part of Lambda and ell_q.

Let

    Fstar=rho^(-1)(K_flat), Mstar=S intersect Fstar.

Choose a nonzero u in Mstar and remove its vertical factors to make it fibre-primitive. Such elements exist, for example by the complete bounded representatives of compact cohomology followed by base-denominator clearing. Saturation keeps the resulting u in Mstar.

Let g be ANY original polynomial in M_F=S intersect Fcal. Theorem MD constructs b,z in the ORIGINAL S with

    b*u=g+D_q(z).                                               (6.1)

In particular (6.1) holds for a chosen nonflat witness with Lambda(g)!=0. Existence of that witness is a separately scoped E input: rho(Fcal)=W, and vanishing of Lambda on ALL Fcal would give affine value motion and the prohibited complete generic logarithmic lift on the hypothetical high-genus source. One may alternatively retain Lambda(g)!=0 as an explicit hypothesis of the following calculation.

Equation (6.1) is stronger than abstract value-space access. It gives one literal polynomial multiplier and one literal polynomial relative primitive on the SAME source. It does not say that b*u is itself in Fcal, or that z satisfies the Acal bound. Their cohomology class is represented by the prescribed bounded g.

## 7. The exact obstruction to transporting that multiplication

Let packet 12's fixed bounded connection be

    h(P)D0(u)=v+D_q(a),
    v=T_h(u) in Mstar, a=Amap(u) in M_A.                         (7.1)

Differentiate (6.1), use [D0,D_q]=0 and D_q(h)=0, and retain ALL product-rule terms. The result is

    h D0(g)=C_(b,u)+D_q(R_(b,u)),                                (7.2)

where

    C_(b,u)=h*D0(b)*u + b*v - D_q(b)*a,
    R_(b,u)=b*a-h*D0(z).                                        (7.3)

Every entry is an original polynomial. Dropping -D_q(b)*a would be incorrect even though (6.1) holds modulo D_q(S).

The class [C_(b,u)*dq] has a canonical preimage in H1_dR(W_C), where W_C fills all q-poles and omits precisely the finite missing points: by (7.2) it equals [h D0(g)*dq], and D0(g) is regular to the required order at q-poles. The representative C_(b,u) itself need not satisfy those orders; the equality is a cohomology statement.

The complete moment functional of packet 11 evaluates this class exactly:

    ell_q([C_(b,u)*dq]) = -h(P)*Lambda(g).                       (7.4)

Proof. Relative exact differentials have zero residue at EVERY closed point. For the original D0, the completed local identity in packet 01 gives

    Res_b(D0(g)*dq)=delta(Res_b(g*dq)),

with separable residue-field traces commuting with delta. Since g in Fcal has

    sum_b Tr(alpha_b Res_b(g*dq))=0,

differentiating gives sum_b Tr(alpha_b delta Res_b(g*dq))=-Lambda(g). Multiplication by the base scalar h proves (7.4).

The right side does not depend on the interpolating b,z or on the choices in (7.1). If Lambda(g)!=0, Theorem BR therefore implies

    [C_(b,u)*dq] has NO representative f*dq with f in Fcal.       (7.5)

This is exactly where the multiplication attempt fails: it produces the requested nonflat class algebraically, but its transported commutator carries the nonzero moment. It cannot be absorbed into the already-solvable bounded kernel by a different polynomial interpolation.

This is NOT a second independent source evaluation forcing a contradiction. Equation (7.4) identifies the obstruction which an independent source identity would still have to eliminate.

## 8. Controls and distinctions

For P=x,Q=y, H_pol=0 by ordinary integration in y. The theorem remains true; it does not invent nonzero relative classes on an automorphism. Packet 14's order-d coefficient-extraction control still shows that a polynomial differential realization need not have order one or be a derivation.

The nonsaturated module C[x]*1+C[x]*(xy) fails interpolation, exactly as recorded in packet 14. It cannot be inserted into the density proof. Likewise the reducible-fibre submersion P=x+x^2*y fails the required full jet rank, even though its source ring is a polynomial plane.

The localized E controls can have nonzero moment and satisfy analogues of (7.2); they do not satisfy this theorem's whole-plane hypotheses. They are neither used to infer (MD) nor claimed to refute a genuinely bounded plane-specific theorem.

Whole-source regularity in (MD), bounded generic-fibre regularity in Fcal, and exactness in the filtered quotient are DIFFERENT assertions. The proof establishes the first, and (7.4) explains why it does not establish the latter two.

## 9. Review, dependencies, and remaining source task

New algebraic dependency: packet 14's all-fibre interpolation, author-proof. The Green identity, the adjoint kernel calculation and the source multiplier construction are proved here with no external theorem import. Only Section 6 onward uses the reviewed E bounded-step, BR and maximal-connection inputs at their exact scopes. No Gauss--Manin semisimplicity, compactification extension, local-to-global selector, or assumed multiplicative trace closure is used.

Finite Luna obligations: independently verify the telescoping identity and signs; distinguish the left annihilator ideal from D*D_rel; verify all-fibre specialization (3.1); check rank-one saturation; derive (7.2) from the original equations without discarding product terms; retain all individual residues before their field traces; and check that the nonflat moment, not source access, is the final failed implication.

Proposed integration: the module-to-differential extension and single-multiplier access to arbitrary relative classes are now explicit source constructions. They do not remove R30_E_GENERIC_KELLER_COMPATIBILITY. The remaining decisive task is an independent whole-plane constraint on the nonzero class (7.4), or a materially different source obstruction. Shared PLAN, graph and ledgers are unchanged.