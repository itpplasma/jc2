# Exact bad-locus completion for the m=7 normalizer component

**Disposition: AUTHOR-PROOF / sharply delimited.** For the actual m=7 carrier,
componentwise duality has an exact all-point formulation using the normalized
component dualizing module, and a smooth-resolution adjunction formula that
includes bad points and infinity. The formulas identify the missing source
invariant. They do not bound it or improve the complete m=7 cubic-contact
ledger. A finite-flat normal control below has a nonzero bad-point correction.

## Frozen carrier and exact statement

Fix one hypothetical m=7 Keller pair F=(P,Q), its actual normalizer
π:Y→T=A²_{P,Q}, the actual active curve Γ=Γ₃, and any actual boundary prime
B⊂Y∖X dominating Γ. Use the same source and output frame as in
ROW8C_M7_SOURCE_NORMALIZER_BUDGET. Write C=Y×_TΓ for the whole affine
scheme-theoretic fiber. Let Γ^pl⊂P² and B^pl be projective closures in a
chosen compactification, and let \bar B→B^pl and \bar Γ→Γ^pl be their
normalizations. The induced finite map q:\bar B→\bar Γ has degree δ_B; in the
reviewed completion both normalizations are P¹.

Choose projective models compatible with a proper extension of π, resolving
its indeterminacy first, so the induced map q':B^pl→Γ^pl is a morphism. It is
finite because it is proper and nonconstant on these projective integral
curves. The map on normalizations is q:\bar B→\bar Γ.

Define the target conductor divisor C_Γ on \bar Γ by
\[
\nu_\Gamma^*\omega_{\Gamma^{pl}}\simeq\omega_{\bar\Gamma}(C_\Gamma).
\]
It includes finite singularities and points at infinity. Define C_B^ω on
\bar B by
\[
(\nu_B^*\omega_{B^{pl}})_{\rm tf}\simeq\omega_{\bar B}(C_B^\omega).
\]
This is the **signed canonical-normalization defect**. When B^pl is
Gorenstein it is the usual conductor divisor; in the non-Gorenstein case it
includes the additional canonical-module defect and is not assumed effective.

The finite-flat base-change theorem supplies the relative dualizing module on
the affine open:
\[
\omega_{C/\Gamma}:=\operatorname{Hom}_{\Gamma}(\mathcal O_C,\mathcal O_\Gamma)
\simeq (\omega_{A/R})|_C.
\]
The absolute dualizing sheaf is
\(\omega_C=\omega_{C/\Gamma}\otimes\omega_\Gamma
\simeq\operatorname{Hom}_{\Gamma}(\mathcal O_C,\omega_\Gamma)\).
Let I_B=ker(O_C→O_B). Since Γ is a plane curve, it is Gorenstein. The
modules O_B and I_B are torsion-free over Γ, hence maximal Cohen–Macaulay.
The long exact Hom sequence has Ext¹_Γ(O_B,O_Γ)=0 for this MCM module over
the one-dimensional Gorenstein curve. Finite duality therefore gives the
exact component extraction
\[
0\longrightarrow\omega_{B/\Gamma}
:=\operatorname{Hom}_{\Gamma}(\mathcal O_B,\mathcal O_\Gamma)
\simeq\operatorname{Ann}_{\omega_{C/\Gamma}}(I_B)
\longrightarrow\omega_{C/\Gamma}
\longrightarrow\operatorname{Hom}_{\Gamma}(I_B,\mathcal O_\Gamma)
\longrightarrow0. \tag{A}
\]
This identity is valid at every finite closed point, without assuming Y
Gorenstein, B Cartier, or C reduced. It makes the first local datum explicit:
the actual component ideal I_B inside the full fiber algebra, together with
the local module ω_{C/Γ}.

For this finite projective map q':B^pl→Γ^pl, finite duality gives the exact
normalization formula, where
\[
\omega_{B^{pl}/\Gamma^{pl}}
:=\omega_{B^{pl}}\otimes(q')^*\omega_{\Gamma^{pl}}^{-1}.
\]
Its affine restriction is the module extracted in (A), while the chosen
projective closures supply the additional points at infinity.
\[
(\nu_B^*\omega_{B^{pl}/\Gamma^{pl}})_{\rm tf}
\simeq \omega_{\bar B/\bar\Gamma}
       (C_B^\omega-q^*C_\Gamma)
\simeq \mathcal O_{\bar B}
       (R_q+C_B^\omega-q^*C_\Gamma), \tag{B}
\]
where R_q=Σ_b(e_b(q)-1)[b] is the full ramification divisor, including
points above infinity. Thus the all-point component correction is not zero
by convention: it is exactly the divisor read from the normalized
component-dualizing module, minus the canonical conductor of B, plus the
pullback of the target conductor. If λ_b is the coefficient of the normalized
relative-dualizing lattice measured against
ω_{\bar B/\bar Γ}, then at b over α the exact local equation is
\[
e_b(q)-1=\lambda_b-c^\omega_{B,b}+e_b(q)c_{\Gamma,\alpha}.
\]
Here c^\omega_{B,b} and c_{\Gamma,\alpha} are the coefficients of the two
conductor divisors. This formula is defined at every finite point and at
infinity; λ_b is obtained from the annihilator module in (A) on the affine
open and from the chosen compactification at infinity.

## Resolution formula: bad points, non-Cartier terms, and infinity

Choose a projective compactification of Y, resolve it and the rational
extension of π to a morphism f:W→P², and resolve the closure of B so its
strict transform B'⊂W is smooth. Then B'≅\bar B. Let Γ^pl⊂P² denote the
projective closure of Γ, and retain its full pullback
\[
f^*\Gamma^{pl}=\sum_D m_DD,
\]
including every retained, missing, and exceptional component, also over
infinity. Let j_D=ord_D(det df), the coefficient of the relative canonical
divisor K_{W/P²}=K_W-f^*K_{P²}. This is defined even when K_Y is not Cartier
or Q-Cartier; it is not an assumed pullback of K_Y.

Adjunction on the smooth surface W, followed by normalization of the plane
curve, gives the complete divisor-class identity
\[
\boxed{\quad
R_q\sim
\left.(K_{W/P²}+B'-f^*\Gamma^{pl})\right|_{B'}
+q^*C_\Gamma.
\quad} \tag{C}
\]
The coefficient along B' cancels: generically j_{B'}=m_{B'}-1, so
j_{B'}+1-m_{B'}=0. Every other divisor contributes its signed restriction
\[
(j_D-m_D)\,D|_{B'}\qquad(D\ne B'). \tag{D}
\]
For strict transforms of other original finite-normalizer primes over the
affine target curve, the codimension-one tame formula gives j_D=m_D-1.
Exceptional divisors and divisors above target infinity instead contribute
their actual j_D-m_D;
finite flatness supplies no sign or size for these coefficients. Formula (C)
therefore remains valid across non-Gorenstein points and non-Cartier
components, while (A)–(B) identify the conductor data hidden when one tries
to express it downstairs on B.

With compatible canonical representatives, the complete infinity part is
\[
R_q|_{q^{-1}(\infty)}
=\sum_{b\mapsto\infty}(e_b(q)-1)[b],\qquad
\sum_{b\mapsto\infty}(e_b(q)-1)=\delta_B-\#q^{-1}(\infty).
\]
It is part of the projective formula (C), not an omitted zero. The full degree
is the already-reviewed Riemann–Hurwitz identity deg R_q=2δ_B-2.

On the Gorenstein/Cartier open set, (C) reduces to the prior local formula
\[
R_q\sim\nu_B^*((D_\pi+B-C_\Gamma^{fib})|_B)
       -C_B^{cond}+q^*C_\Gamma,
\]
with the complete scheme fiber C_Γ^{fib}=π^*Γ. Across the omitted set, (C)
is the exact replacement; passing from it to a downstairs expression requires
the local I_B, the normalized module in (A), and the exceptional intersection
vector in (D). No step sets these terms to zero.

## Comparison with the complete m=7 ledger

For the same actual B→Γ₃, the reviewed cubic ledger is
\[
\delta_Bd_i=3I_{i,B}+T_{i,B},\qquad T_{i,B}\ge0,
\]
where T_{i,B} already contains every retained-source, other-missing, and
exceptional intersection in the zero divisor of g_i∘π. Formulae (A)–(D)
concern the component dualizing module and the pullback of Γ₃; they are not
identified with the divisors g_i=0. At a marked cubic root, the contact is
already exactly ord_b((g_i∘π)|_{\bar B})=m_i(α)e_b(q), which is included in
3I_{i,B}+T_{i,B}. The new formula adds no second copy of that contact.

The only new statements here, relative to the reviewed different-norm packet,
are the component extraction (A) and the all-resolution completion (C).
They are structurally separate from the cubic ledger. After the conductor
terms are separated, the ramification degree is exactly 2δ_B-2, already
present in ROW8C_DIFFERENT_NORM_SIGNED_LEDGER; equation (B) also gives
\[
\deg((\nu_B^*\omega_{B^{pl}/\Gamma^{pl}})_{\rm tf})
=2\delta_B-2+\deg C_B^\omega-\delta_B\deg C_\Gamma.
\]
The new exact module extraction is not a new numerical bound. To turn it into
a bound on T_{i,B}, one must control the actual ideals I_B, the signed
coefficients j_D-m_D, the canonical-normalization defect C_B^ω, and their
incidences with both cubic pullbacks. The current m=7 carrier fixes none of
those globally. Thus this is an exact component formula, not an independent
numerical obstruction or an m=7 exclusion.

## Exact finite-flat hostile control

Take A=C[s,t]^{μ₃}, with scalar action, and R=C[u,v], u=s³, v=t³. Put
a=s²t, b=st². Then
\[
A=R\oplus Ra\oplus Rb,\qquad a²=ub,\quad b²=va,\quad ab=uv.
\]
This is a finite free normal domain of rank three and the integral closure of
R in its fraction field. For Γ=(u=0), the unique reduced component is
B=(u,a,b)≅A¹_v, with π^*Γ=3B, δ_B=1, and q:B→Γ the identity. Both B and
Γ are smooth, so their conductor divisors vanish. At the origin the fiber
algebra is C[a,b]/(a,b)², with two-dimensional socle; Y is non-Gorenstein
there and B is not Cartier.

The codimension-one different is D_π=2B+2B_v, where B_v is the prime over
v=0. Since 3B_v=div(v) and v restricts to the coordinate on B, the Q-Cartier
restriction gives
\[
(D_\pi+B-\pi^*\Gamma)|_{\bar B}=2B_v|_{\bar B}
=\tfrac23[0].
\]
But q is the identity, hence R_q=0. The exact resolution explains the
correction: the minimal toric resolution inserts E²=-3. In the quotient
lattice N=Z²+(1/3)(1,1)Z, E is the ray (1/3,1/3); one has
ord_E(u)=ord_E(v)=1 and j_E=ord_E(det df)=1. Thus f^*Γ=3B'+E and
B_v'∩B'=∅. Since 3B_v=div(v), its total transform is
3B_v'+E, so ρ^*(2B_v)=2B_v'+(2/3)E. The resolved adjunction is
\[
(K_{W/P²}+B'-f^*\Gamma)|_{B'}=(2B_v')|_{B'}=0,
\]
whereas ρ^*(D_π+B-π^*Γ)|_{B'}=(2/3)[0]. The missing term is exactly
-(2/3)E|_{B'}=-(2/3)[0]. It cancels the tempting positive term. This
control satisfies the finite-flat
normalizer hypotheses and the generic (ε,δ)=(3,1) data; it is **not** an
original-plane Keller source: it supplies neither the m=7 source chart nor a
retained open A² on which these functions form the same polynomial pair with
Jacobian one. It does not refute a stronger m=7 source theorem.

## First missing source datum and nonclaims

For an actual m=7 B→Γ₃, the first missing input is the completed local
component algebra at every omitted point: the ideal I_B⊂O_C, the annihilator
module in (A), and its normalized valuation. Equivalently, compute the
common-resolution vector (j_D,m_D,I(B',D)) for all exceptional/other
components, then include the projective points over infinity and both
conductor divisors. The reviewed source gives the generic
(ε_{M_i},δ_{M_i})=(3,1) and the full cubic principal-divisor identity, but
not this local module/intersection package.

**Nonclaims:** no bound on C_B^ω, any j_D-m_D, T_{i,B}, δ_B, or μ; no
actual-source counterexample; no m=7/m=9 exclusion; no unrestricted JC2
conclusion.
