# R12-08: scope audit and all-degree controls

2026-09-16. Base main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Evidence: AUTHOR PROOF / exact regression control; independent review pending.
Companion proof: `01-all-degree-theorems.md`. Checker: `check_escape_ramification.py`.

## 1. What the Fable and Sol statements actually say

All paths below are under `research/general-pq-carry-20260911/r11/`.

| Source | Exact usable content | Boundary on its use |
|---|---|---|
| Fable `15-escape-divisors-are-deep.md` | On the generic P-fibre, `B_fin=2g-2+mu+r_infty`; a nonautomorphism has a ramified finite-value puncture, hence a primitive deep escape divisor. | The general all-Taylor coefficient assertion is unnecessary. Companion Theorem 2.2 proves the exact first nonzero order for every e directly. |
| Fable `08-dicritical-escape-and-sheet-loss.md` | `sum e_B f_B=lambda_Gamma`; primitive `kap(B)=e_B-1`. | Companion Theorem 1.1 removes the wholly-omitted-curve caveat and gives `lambda_Gamma<=mu-1` unconditionally. |
| Fable `05`, `12`, `15` chart formulas | Covered volume order is `H-R-1`. | Do not identify it with primitive kap(B). The exact escape formula is `H-R=i e_B` if auxiliary inertia is i. |
| Fable `11-explicit-bound-on-the-h9-mark-H.md` | Source coordinate orders weighted by original residue degrees are intersection multiplicities. | `H` is a covered order unless i=1. Correct terminal contributions are `(H/i)(mnE/q)` and `(L_A/i)(mnE/q)`. |
| Fable `16-cross-lane-and-degree-bound.md` | `mu<=2mnUV` for the displayed source bidegrees. | This upper bound is not specifically Keller: bidegree Bezout proves it for any dominant pair of those bidegrees. It does not imply mu<=2. |
| Sol `11-terminal-belyi-residue-times-radial-ramification-bound.md` | For ONE covered terminal place, radial e=D and angular f=mnE in an extension of degree Hmu, hence `DmnE<=Hmu`. | This is a LOWER bound on mu. Replace H by the exact decomposition-group order s, not by 1; do not identify the covered angular field with the primitive source residue field. |
| Sol `06`, `07`, `07a` | Covered Wronskian/passport and explicit deck warning. | The new quotient calculation uses only the cyclic auxiliary deck group. It does not assume that the Belyi cover or the Keller function-field extension is Galois. |
| Sol `10-top-x-key-arithmetic-and-source-rectangle.md` | Highest-x common power H0, root multiplicity gamma, and the key-degree congruence/strict-order inequality. | These are additional necessary source conditions. Neither they nor the new lower bound on gamma supply a universal upper bound on gamma. |

The proof of the bidegree bound is short: closures of generic fibres P=a and
Q=b on `P^1 x P^1` have bidegrees `(mU,mV)` and `(nU,nV)`. Their intersection
number is `2mnUV`. Every generic affine inverse image contributes a positive
intersection multiplicity; infinity contributes nonnegatively. No constant
Jacobian assumption enters this inequality.

## 2. Curve ramification and generic sheet survival allow arbitrary degree

**All-degree control.** For every integer M>=3 put

    f_M(z)=z^M-Mz,
    Z_M={z : z^(M-1)=1},
    C_M=A^1 minus Z_M.

Then `f_M:C_M -> A^1` is an unramified, surjective morphism of geometric degree
M. Its smooth compactification has genus zero and one pole at infinity. Every
finite ramification point removed from the source has index two, a generic
sheet survives over every finite branch value, and

    B_fin=M-1=2*0-2+M+1.

**Proof.** The derivative is `M(z^(M-1)-1)`. Its M-1 roots are distinct and
nonzero, and the second derivative is nonzero at each. Their critical values
are `(1-M)z`, also distinct. Thus each critical fibre consists of one double
point and M-2 simple points; the latter are not other critical points. Removing
all critical points leaves every fibre nonempty because M>=3, and removes
all affine ramification. At infinity the polynomial has one pole of order M.
All the stated degree, ramification and genus assertions follow. QED.

This is an actual family of algebraic covers with ramification and residue
information, not an integer-budget experiment. It shows that Riemann--Hurwitz,
deep finite-value punctures and surviving sheets alone do not imply mu<=2.
It does NOT construct a plane Keller map, nor realize its complete source marks.

## 3. A polynomial-source contact realizing the sharp corrected bound

Define the following GLOBAL polynomials:

    S=x y^3,
    T=S(S y-1)=x^2 y^7-x y^3,
    P=T^2+S,
    Q=T^3+(3/2)S T.                                         (1)

This is deliberately a NON-KELLER control:

    J(P,Q)=(3/2)x^3 y^12.                                   (2)

The source fields nevertheless satisfy

    y=(T+S)/S^2, x=S^7/(T+S)^3,
    C(S,T)=C(x,y),
    T^3-3P T+2Q=0,
    Q=(3/2)P T-(1/2)T^3.                                   (3)

Consequently `[C(x,y):C(P,Q)]=3`: over C(P) the displayed rational function of
T has degree three, while S=P-T^2. This is a field-degree proof, not a numerical
fibre count.

For EVERY integer a>=1 use the chart

    x=t^(8a)+z t^(7a), y=t^(-2a).

Here `S=t^(2a)+z t^a` and `T=z t^a+z^2`, so the leading rows are

    P=(z^2+1)t^(2a)+lower,
    Q=(z^3+(3/2)z)t^(3a)+lower.

They have

    m=2, n=3, E=1,
    h=z^2+1, k=z^3+(3/2)z,
    3h'k-2hk'=-3,
    H=2a, R=7a, D=a, A=t^(8a),
    s=2a, i=a, q=2, o=1, delta=1, rho=4.                    (4)

The leading sourced Wronskian is exactly compatible with kappa=3/2:
`D W=-H*(3/2)`. The full Jacobian is not constant: it has that constant only
as its leading radial coefficient. This distinction is essential.

Theorem 3.2 of the companion note is SHARP for every a:

    DmnE/s=a*6/(2a)=3=mu.                                 (5)

The angular residue downstairs is not C(z) over C(psi). With v=z^2,

    psi=k^2/h^3=psi0(v),
    psi0(v)=v(v+3/2)^2/(v+1)^3,

and psi0 has degree three. The original quotient passport is

    0: 1,2; infinity: 3; 1: 2,1,

whereas the covered degree-six passport is `2^3;3^2;4,1,1`.
Thus neither omitting the residue quotient nor declaring auxiliary inertia
trivial is valid from the terminal leading interface alone.

The source has U=2,V=7,H0=y^7,gamma=7. The control satisfies the common-power
highest-x condition and genuine polynomial descent. However P and Q are both
constant on y=0, and the Jacobian vanishes there. It therefore does NOT satisfy
the Keller input d_y>0 used in the source-intersection theorem. No assertion
that this control realizes the complete Keller/U1 system is made.

## 4. The same control has a genuine discriminant and deep escape pattern

The finite normalization of C[P,Q] in C(x,y) is C[S,T]=C[P,T]. Indeed T is
integral by (3), this ring is a polynomial ring and hence normal, and its
fraction field is the required extension. The discriminant is

    discr_T(T^3-3PT+2Q)=108(P^3-Q^2).

On the normalization,

    P^3-Q^2=S^2(S+(3/4)T^2).                              (6)

Over a generic point `(P,Q)=(u^2,u^3)` of the cusp,

    T^3-3u^2 T+2u^3=(T-u)^2(T+2u).

Thus the branch S=0 has e=2 and residue degree one; a distinct unramified
sheet T=-2u, S=-3u^2 survives generically. Away from the source axes, the
birational map (x,y)->(S,T) identifies `(C*)^2` with

    { S != 0, T+S != 0 }.

For generic P=p!=0, the original P-fibre is a rational T-curve with finitely
many punctures, and J(P,Q) is nonzero on its affine part. Its finite ramified
punctures are T=+sqrt(p),-sqrt(p), each with e=2; the additional missing points
T+S=0 are unramified for generic p. Hence g=0, r_infty=1 and B_fin=2=mu-1.

This control couples a global polynomial source, a terminal Belyi contact,
a genuine normalization/discriminant, and the correct generic-fibre deep
escape pattern. It still fails Keller unramifiedness globally: the source
axes are contracted to the origin. A proof eliminating this failure for all
actual source states must use the global unit Jacobian, not merely its top
contact row or unramifiedness on one generic P-fibre.

## 5. Verification and handoff

`check_escape_ramification.py` contains exact symbolic checks and a separate
sparse rational-coefficient polynomial arithmetic oracle for the contact
Wronskian/Jacobian. `verification.json` records the actual run. These are
regression checks; neither the checker nor this note promotes any result to
PROVED HERE. The standard full repository gate was not run in a complete
checkout, and independent review/freeze remain controller obligations.

The result supplied to integration is the quantified theorem (18) of the
companion note, with exact primitive/covered scope, plus the repaired deep
escape statement. The final universal step remains open: prove a global
inequality or gluing obstruction excluding every state that survives (18).
No surviving parameter set is asserted to come from a Keller counterexample.
