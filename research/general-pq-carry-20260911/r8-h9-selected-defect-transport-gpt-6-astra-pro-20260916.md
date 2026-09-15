# R8-5: selected defect transport from a terminal contact to the whole marked pair

**Status.** AUTHOR PROOF, unreviewed. Work over an algebraically closed characteristic-zero field. This note closes one precise gap in the R8-5 H9 lane: a terminal R7 contact is only an initial form of the complete pair, but the exact contact ramification of the binomial defect nevertheless survives in the COMPLETE pair. It does **not** by itself exclude the marked completion.

## Packet

TERMINAL CLAIM: exclude every actual marked completion of the terminal contacts left by R7.

ESTABLISHED:
- `r8-h9-contact-discriminant-jet-gpt-6-astra-pro-20260916.md`, D1--D2: for a normalized exact contact the first binomial defect and its primitive escape valuation are explicit;
- R7 termination transports the SAME pair through injective ramified/recentred adapters and ends at a contact face;
- every adapter preserves the complete Laurent/formal series, not only a finite jet.

FIRST GAP AFTER THIS NOTE: use the opposite translated endpoint and the transported original marks to show that the rank-two defect datum below is impossible for a descended polynomial pair.

FALSIFIER: a completion having the stated contact faces but whose complete binomial defect has a different first contact weight, escape order, or leading residue.

FORBIDDEN: replace the scalar-adjusted defect by `G^m-F^n` when the two contact top coefficients differ; identify a rank-two valuation with a whole rational contact factorization; infer emptiness from finite examples.

CHECK: `check_r8_h9_selected_defect_transport_gpt_6_astra_pro.py`; all objects are rebuilt from exact contacts plus arbitrary higher-weight perturbations. No Groebner basis.

## 1. Scalar-adjusted binomial defect

Let the complete pair in the terminal R7 chart be `F,G`. Let `w` be its terminal contact weight,
    
    w(z)=-a,   w(T)=b,

and suppose

    in_w(F)=H,       in_w(G)=K,
    w(H)=mD,         w(K)=nD,

with `1<m<n`, `gcd(m,n)=1`, and the exact sourced contact

    J(H,K)=C T^p,     C!=0.

Write the unique highest-z monomials as

    H = h z^(mE) T^(mW) + lower z terms,
    K = k z^(nE) T^(nW) + lower z terms,                 (1)

where `h,k!=0`, `D=bW-aE>0`. Put

    lambda = k^m / h^n,
    Delta = G^m - lambda F^n.                            (2)

The scalar `lambda` is essential. With it the top contact monomials cancel even when the two faces were not individually normalized.

Let

    Z=(p+1)E-W,      g0=gcd(E,W),
    A=E/g0,          B=W/g0.                             (3)

The established contact theorem gives `Z>E>=g0`, hence `e=Z/g0>1`.

## 2. Initial form of the COMPLETE defect

**Theorem T1 (whole-pair contact transport).** Under the hypotheses above,

    in_w(Delta) = K^m-lambda H^n != 0,                   (4)

and its unique largest-z monomial is

    (C k^(m-1)/(h Z))
      z^((mn-m-n)E+1) T^((mn-m-n)W+p+1).                (5)

In particular

    w(Delta)=mnD.                                        (6)

**Proof.** Since every term of `F-H` has weight strictly greater than `mD`,
every term of `F^n-H^n` has weight strictly greater than `mnD`; similarly
`G^m-K^m` has weight strictly greater than `mnD`. Therefore the weight-`mnD`
part of (2) is exactly (4).

Normalize `H0=H/h`, `K0=K/k`. Their source is
`C0=C/(hk) T^p`. D1 applied to `H0,K0` says that
`K0^m-H0^n` has unique largest-z monomial

    (C/(h k Z))
      z^((mn-m-n)E+1) T^((mn-m-n)W+p+1).

Multiplying by `k^m` gives (5). Its coefficient is nonzero, so (4) cannot
vanish. QED.

This proof uses the complete pair only through the defining filtration.
No whole factorization `F=H(U,V), G=K(U,V)` is asserted.

## 3. The selected rank-two valuation

On a nonzero `w`-homogeneous polynomial define the primitive escape valuation

    v0(z)=-B,       v0(T)=A.                             (7)

For a general nonzero series `R`, let `in_w(R)` denote its first `w`-piece and define

    nu(R) = ( w(R), v0(in_w(R)) )                        (8)

with lexicographic order. This is the standard composite valuation of the
`w`-valuation with the valuation of its residue field; multiplicativity follows from

    in_w(RS)=in_w(R) in_w(S)

and additivity of `v0`. The same construction applies after each injective R7
adapter, and composition with that adapter pulls `nu` back to the preceding
function field. Recentring does not identify two distinct complete series, and
ramification merely rescales the first component before the primitive
normalisation. Thus the final `nu` is a valuation of the ORIGINAL marked pair's
function field, selected by the actual R7 Newton chain.

**Theorem T2 (exact selected defect datum).** For the complete defect (2),

    nu(Delta) = ( mnD, Z/g0 ).                           (9)

More precisely choose integers `r,s` with

    A*s-B*r=1

and write the primitive toric residue coordinates

    z=q^s tau^(-B),      T=q^(-r) tau^A.                 (10)

After taking the first `w`-piece, the first `tau`-term is

    (C k^(m-1)/(h Z))
    q^(g0*(mn-m-n)+s-(p+1)*r) tau^(Z/g0).               (11)

**Proof.** The first component and first residue polynomial are T1. Divide the
faces by `h,k`; D2 gives escape order `Z/g0` and the corresponding q-power for
the normalized defect. Multiplication by `k^m` changes only the nonzero scalar,
giving exactly (11). Higher `w`-terms of the complete pair cannot interfere,
because `nu` is lexicographic: their first component is already larger than
`mnD`. QED.

This is the useful point: the terminal contact need not be a whole
factorization. Its exact defect ramification is already a property of the same
complete marked pair.

## 4. Why a one-dimensional valuation is insufficient

If one replaces `nu` by a single real weight
`v0 + epsilon*w`, a sufficiently large off-face monomial may cross the
contact term unless `epsilon` is chosen after knowing the complete finite
support. R7's formal adapters can also have negative tails. The lexicographic
valuation avoids this false step exactly: all off-face terms are larger in the
first component, independent of their escape coordinate. No compactness or
finite-row extrapolation is used.

Likewise, omitting `lambda` is wrong. Several exact R7 contact controls have
`k!=h`; then raw `K^m-H^n` has escape order zero. Equation (2) is the unique
scalar binomial combination cancelling the common highest monomial.

## 5. Controls and scope

The checker tests:
- `b=1` unit-normal contacts, including `a>b`;
- both `b>=2` order-zero orientations through exact contact families;
- the literal `(m,n,E,W,p)=(3,10,2,1,2)` d=4 calibration;
- nonprimitive `(E,W)` data;
- arbitrary independent higher-weight terms in BOTH complete components;
- the raw unscaled defect as a negative control when `k^m/h^n != 1`.

For every fixture it computes the full defect from definitions, finds its
minimum contact weight, then independently minimizes the primitive escape
valuation on that exact first face. The universal theorem is the filtration
argument above, not the finite replay.

## First gap

The earlier "contact initial form versus complete pair" objection is now removed
for the scalar-adjusted defect `Delta`: the COMPLETE marked pair carries the
exact selected rank-two datum (9)--(11).

What remains is genuinely global. One must transport the translated opposite
endpoint and all original H6 mark equations to this SAME `Delta` and prove that
no descended polynomial can simultaneously carry that polar endpoint and the
selected rank-two contact datum. Constant Jacobian alone cannot do this, and
the algebraic contact inverse is irrelevant. The independent R7 subcritical and
slope-<=1 entry gaps are also not altered by T1--T2.
