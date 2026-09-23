# Corrected uniform odd-s first-coefficient proof

23 September 2026. AUTHOR-PROOF addendum; independent review requested.
Base: 53cf1978c801f8b4d43b9276d4b0f0bab1cd9a12.
This standalone correction leaves all previously frozen proofs and reviews
unchanged. Fresh independent review is required for the corrected case split.

## Statement

For EVERY positive odd integer s, let P,Q in the ORIGINAL source ring
C[f,u] satisfy J_(f,u)(P,Q)=k in C*, deg_u P=8, deg_u Q=4s,
and lc_u P=alpha^2 for a nonconstant alpha in C[f]. Write

    P=alpha^2 u^8+p7 u^7+p6 u^6+... .

Then alpha divides p7. Equivalently the quartic approximate root
T=[sqrt(P)]_+ in C(f)[u], with leading coefficient alpha, has

    T=alpha u^4+(p7/(2alpha))u^3+...,   p7/(2alpha) in C[f].

No total-degree bound, bb2 chart, mate-degree cutoff, root-multiplicity
restriction on alpha, or even-support Magnus hypothesis is assumed.
No existence of such nonconstant-leading Keller pairs is asserted.

## Uniform proof

The leading Jacobian equation gives lc_u Q=c alpha^s, c in C*;
scale Q to make c=1. Adjoin a^4=alpha and set

    v=a u+b, b=p7/(8a^7), P=v^8+p2 v^6+...+p8.

This is an auxiliary algebraic coefficient-field change, not a polynomial
source coordinate change. The fixed-P Faber identity gives

    Q=sum_(m=0)^(4s) kappa_m Phi_m(v;p2,...,p8),
    kappa_m in C, kappa_(4s)=1.

Indeed J_(f,v)(P,Q)=k/a, and at P=tau^8 the fixed-tau derivative
is -(k/a)/P_v=O(tau^-7). Thus all nonnegative Laurent coefficients
are constant. Subtracting their Faber sum leaves a polynomial in v of
strictly negative infinity degree, hence zero. The constants of the
finite algebraic coefficient field are C.

At a root of alpha use x=f-r and valuation ord(x)=1 in a local Puiseux
extension. Put e=ord(alpha)>0, eta=e/4=ord(a), and
mu=max_(2<=i<=8)(-ord(p_i)/i).

**Case mu<=0, including all p_i=0.** Every p_i is regular in the
Puiseux valuation ring. If b had negative valuation, its eighth power
would be the unique term of smallest valuation in
P(f,0)=b^8+sum_(i=2)^8 p_i b^(8-i), because
ord(p_i b^(8-i))>= (8-i)ord(b)>8ord(b). This would contradict
polynomiality of the ORIGINAL section P(f,0). Hence ord(b)>=0 and

    ord(p7)=ord(8a^7 b)>=7eta>=4eta=e.

This proves the required local divisibility immediately. No derivative
of a Puiseux-regular coefficient is asserted regular. If b=0 then p7=0
and the conclusion is immediate. If every p_i=0, regard mu=-infinity;
this same direct section argument applies without choosing a weight.

**Case mu>0.** With W=x^mu v,
write the leading forms as x^(-8mu)g(W), x^(-4s*mu)psi(W).
Here g is monic depressed of degree eight and not W^8; psi is monic
of degree 4s. Smaller Faber indices have strictly smaller pole weight.

If their bracket is nonzero, its equality to the leading term of k/a
forces 4s*g'psi-8g psi'=K!=0. Every root of g is then simple and
not a root of psi. But the ORIGINAL polynomial section u=0, v=b,
forces the pole of b to be <=mu, its scaled leading value b0 to be a
root of g, and psi(b0)=0 by polynomiality of Q(f,0). Contradiction.

Thus the bracket vanishes and psi^8=c g^(4s). Since s is ODD,
8 divides 4s times each root multiplicity of g exactly when that
multiplicity is even. Consequently

    g=h^2, psi=h^s,

with h a monic depressed quartic (monicity fixes the constants).
Let ell be the multiplicity of b0 in h. Then 1<=ell<=3: ell=4
would give h=(W-b0)^4, and depressedness would force b0=0, g=W^8.

The coefficient of u^(2ell) in the original polynomial P has nonzero
leading term of order

    2ell*eta-(8-2ell)*mu.

This follows by substituting W=x^mu b+x^mu a u in g and using its
exact root multiplicity 2ell at b0; lower pole-weight terms contribute
strictly higher order, since the pole of b is <=mu. Polynomiality implies
mu<=ell*eta/(4-ell)<=3eta. Therefore

    ord(p7)=ord(8a^7 b)>=7eta-mu>=4eta=e.

This holds at every root of alpha and proves alpha|p7 for every odd s.
Both cases are uniform in s. The positive-mu section bound and
coefficient estimate do not depend on s; the new nonpositive-mu case
uses only polynomiality of P on the original section.

## Exact defect and affected dependencies

The replaced bridge was:

    all p_i regular in the ramified coefficient DVR
      => J_(f,v)(P,Q) regular in that DVR.

This is false: for x=f-r, x^(1/4) is regular while
(d/df)x^(1/4)=(1/4)x^(-3/4) has a pole. Formula (4) for a Faber
sum does not remove that issue. The original s9-first-coefficient.md
and odd-s-addendum.md BOTH used this false bridge to assert mu>0;
their corresponding reviews reproduced it. Their conclusions are
recovered by the direct mu<=0 section case above; positive mu is not
needed universally. Any future use of a polar face must retain the
mu>0 guard explicitly.

The earlier composite (4,6) square-leading packet used a polynomial
root a in C[f] and depressed coefficients in C(f), so its regular
coefficients lie in the unramified x-DVR; this specific ramified-
derivative defect does not affect that step. Likewise reviewed C_cop
has a polynomial a from A=a^d and rational depressed coefficients,
so it does not acquire this defect. No wider audit is claimed.

The positive-mu argument is unchanged: weighted leading differentiation
has its usual shift by one, even on Puiseux exponents; if the leading
bracket is nonzero, all lower weighted terms have strictly higher
valuation. The original section contradiction and coefficient estimate
therefore retain their stated meaning.

## Controls, surviving gap, and scope

First hostile control: for every e>=2,

    P_e=(f^e u^4+4u^3)^2+f u^6+u, alpha=f^e.

Here p7=8alpha and t3=4, but the NEXT approximate-root coefficient
is t2=1/(2f^(e-1)). Moreover along f=0 one has P_f=u^6 and
P_u=96u^5+1, so there is no critical point on that divisor. Its
allowed leading face is (W-1)^6(W+3)^2 and ell=3. Thus the conclusion
is compatible with a surviving pole in t2. This is a P-only control:
no mate Q or constant joint Jacobian is supplied, for any s. At e=12
its first-output total degree is 32; this supplies no marked-chart entrance.
The family's identities are algebraic and are already checked in the
s9 packet; no new numerical experiment is used to prove the extension.

The tame control H=u^4+f, P=H^2+u, Q=H has J=-1 and inverse
u=P-Q^2, f=Q-(P-Q^2)^4. It calibrates s=1 and repeated faces with
constant alpha. It does not falsify the nonconstant-alpha implication.

The first missing divisibility remains

    alpha | 4p6-(p7/alpha)^2,

which would make t2 polynomial. The full odd-s theorem does not produce
this, polynomiality of the whole approximate root, membership in literal
C[P,Q], lawful target descent, an excluded Keller class, or JC2.
Even s is outside the proof: psi^8=c g^(4s) need not force g square.

The decisive dimension-two inputs remain the scalar Faber differential and
the original polynomial section. No inversion consequence is inferred for
the three-dimensional normalization control. No new literature is imported.

Provenance: s9-first-coefficient.md (frozen SHA-256
c896cd3f4414f6ce1e1dae8d91ca67ff63b261de3bf42424d09eabed4081dc98),
its separately obtained Luna review, and the reviewed C_cop Faber mechanism
in research/coord-20260922/bb7-c3-faber-prime-degree/. This corrected proof
requires its own fresh independent scope/validity review; the old review
is not claimed to certify the new case split.
