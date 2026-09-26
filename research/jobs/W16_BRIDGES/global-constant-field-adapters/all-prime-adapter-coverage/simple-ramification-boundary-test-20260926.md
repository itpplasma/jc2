# Simple ramification: boundary primitivity and a failed uniform closure

26 September 2026. AUTHOR PROOF / EXACT COUNTERCONTROL; independent review required.
Consumer: W16_SCOPE_ASSEMBLY. Read base: 642ba3118c6ba10bbc194e7ab5e478d411f5968a.
Scope: an original-source adapter at e=2, and a counterexample to extending its
boundary-primitivity conclusion to all e. This is NOT W16 or JC2 closure.
No authoritative graph, queue, probability or scheduling change is proposed.

## 1. The proposed decisive step and its outcome

The attempted shortcut was to force every ramified missing affine line to map
with degree one to its target-image normalization, and then exclude the image.
Two distinctions prevent that shortcut from closing W16:

1. The degree-one conclusion is valid for a simple Jacobian zero (e=2), but
   is false for a double Jacobian zero (e=3), even for a finite polynomial map
   with a smooth irreducible critical line and no other critical component.
2. Degree one onto the normalization does not mean immersion into the embedded
   target curve or injectivity on its points. Explicit finite maps below have
   the exact e=2 determinant while their critical images have cusps or nodes.

These controls are NOT Keller sources: their critical curves lie in their
original planes, and removing the critical line gives Gm x A1, not A2. They
therefore invalidate the weakened closure, not the full original-source goal.

## 2. Exact two-jet identity for one complete polynomial map

Let A,B in C[u,c] satisfy J_(u,c)(A,B)=K*u, K in C*. Assume the restriction
(u=0) -> (A(0,c),B(0,c)) is nonconstant. Write

    A=p+u*A1+u^2*A2+...,   B=q+u*B1+u^2*B2+...,
    D=gcd(p',q'),   p'=D*a, q'=D*b, gcd(a,b)=1.

Here D is chosen monic, and at least one of p',q' is nonzero. All quantities
are polynomials in c, and the complete higher coefficients are retained.
The u^0 determinant coefficient says A1*b=a*B1. Coprimality gives
A1=H*a, B1=H*b for one H in C[c]. The u^1 coefficient then gives EXACTLY

    K = 2*D*(A2*b-a*B2) + H^2*W,
    W = a*b'-a'*b.                                      (1)

Consequently gcd(D,W)=1 and gcd(D,H)=1. The assertions also cover a=0 or
b=0: then W=0 and (1) forces D to be constant. No division by a root of D
or by a possibly zero coefficient is made.

Although only two determinant coefficients are needed for this necessary
condition, (1) is derived from the complete identity J=K*u. There is no
claim that solving these two rows produces a full polynomial map.

## 3. The boundary map has generic degree one

THEOREM. Under section 2, C(p,q)=C(c). Thus A1_c maps birationally onto
its image, and is the normalization of that affine image curve.

First, C[c] is finite over C[p,q]: choose a nonconstant one of p,q, whose
monic polynomial equation makes c integral. The normalized image is a smooth
rational affine curve. Its smooth projective completion is P1, since its
function field is a subfield of C(c). It has only one omitted point: the
finite map from A1_c extends to P1_c, and every omitted point would have a
preimage among the single point c=infinity. Hence that normalization is A1.
Equivalently, for a polynomial h and polynomials p0,q0,

    p=p0(h), q=q0(h), C(p,q)=C(h),
    deg(h)=[C(c):C(p,q)].

One can avoid the genus statement here by the usual polynomial form of
Luroth's theorem; the finite/one-infinity argument specifies the affine scope.

Put D0=gcd(p0',q0'), a0=p0'/D0, b0=q0'/D0. The pair a0(h),b0(h) is coprime:
a Bezout identity for a0,b0 remains a Bezout identity after composition.
Thus, up to nonzero constant factors,

    D=h'*D0(h),  a=a0(h),  b=b0(h),
    W=h'*(a0*b0'-a0'*b0)(h).

If deg(h)>1, h' has a finite complex root. That root belongs to BOTH D
and W, contradicting (1). Therefore deg(h)=1. QED.

Geometric strengthening. The lift c -> (p(c),q(c),[a(c):b(c)]) to the
projectivized tangent directions is an immersion. If D(c0)!=0, its base
component already has nonzero derivative. If D(c0)=0, (1) gives W(c0)!=0,
so the tangent-direction component has nonzero derivative.

If D has order m>=1 at c0, choose linear target coordinates with a(c0)!=0
and subtract the tangent slope from the other coordinate. Integrating p'=Da
and q'-(b(c0)/a(c0))*p' shows orders (m+1,m+2); their coefficients are
nonzero because W(c0)!=0. The branch is primitive, but it is singular.
This does NOT exclude two different parameters with the same target image.

## 4. Exact W16 adapter, and what it does not consume

For one ACTUAL missing prime of normal ramification e_M=2, first use the
existing primitive-chart adapter. Its exponent is then e_chart=e_M=2 and
its actual outputs have J_(u,c)(A,B)=-q*kappa*u. The chart boundary maps
nonconstantly to the actual missing prime and then its target image.
By the theorem this composite boundary map has function-field degree one.
Degrees in the intermediate residue fields multiply. Therefore both the
chart-to-missing-prime residue degree and the missing-prime-to-image degree
are one. In particular the actual residue degree f_M=1.

This conclusion does not require pure beta, prime q, a source-degree bound,
a delay bound, or a singleton boundary. It does require the actual primitive
chart and its nonconstant map to the same missing prime; it does not select
e_M=2 on an arbitrary source.

The already recorded quotient model C[[u,c]]^mu_g has no invariant linear
forms for g>1. Its two invariant target functions would have a determinant
of total order at least two, inconsistent with -q*kappa*u. Thus the e=2
record has no nontrivial quotient stabilizer of that type, consistently with
the boundary degree calculation. This is not a new assumption that q=1.

Neither f_M=1 nor this local smoothness proves that the target image is a
smooth embedded A1. Consequently neither alone activates a line-component
exclusion or the injective-original-source-line theorem. M is not a line
inside the original source X; it is a missing line in the finite normalizer.
The original W16 higher-delay and source-embedding obligations remain.

## 5. A finite e=2 control with a noninjective critical-line image

For any nonconstant f in C[c], choose its polynomial antiderivative H0 and set

    A=u+f(c), B=u*c+c*f(c)-H0(c).

Then J_(u,c)(A,B)=u, and B=c*A-H0(c). The equation H0(c)-A*c+B=0 is monic
up to a constant in c, so c is integral over C[A,B]; u=A-f(c) is integral
as well. The map is finite. Its critical line is exactly u=0.

Take f=c^3-c and H0=c^4/4-c^2/2. Then

    A=u+c^3-c, B=u*c+3*c^4/4-c^2/2.

On u=0 the two parameters c=1 and c=-1 both map to (0,1/4), with distinct
nonzero tangent directions (2,2) and (2,-2). Thus even a finite map with
J=u and birational critical image need not be injective on that line.
At roots of 3*c^2-1 the same curve has cusp germs instead of immersions.

This is NOT an admitted Keller-source example. For instance, under the
selected q=1,e=2 substitution u=1/s, c=s^3*t+s, its first output contains
the uncanceled term 1/s and is not in C[s,t]. It therefore fails the actual
source-polynomial condition, not the exact chart determinant condition.

## 6. A finite e=3 counterexample to universal boundary primitivity

Set, with exact rational coefficients,

    A=c^4+u*c,
    B=c^6+(3/2)*u*c^3+(3/8)*u^2.                         (2)

Direct polynomial identities give

    J_(u,c)(A,B)=-(3/4)*u^2,
    B^2-A^3=u^3*(8*c^3+9*u)/64,                         (3)
    c^8-6*A*c^4+8*B*c^2-3*A^2=0,
    u^2+4*c^3*u+(8/3)*c^6-(8/3)*B=0.                   (4)

Equations (4) prove finiteness by successive monic integrality. The polynomial
in c in (4) is irreducible over C(A,B): viewed over C[A,c], it is primitive
and linear in B, since its constant coefficient is not divisible by c.
Generically u=(A-c^4)/c, so the complete function field is C(A,c). Its
generic field degree is therefore eight. No numerical root counting or
finite-jet assertion is used.

The reduced critical set is the smooth line u=0. Its image is the cusp
B^2=A^3 and its restriction is (c^4,c^6). Hence

    C(c^4,c^6)=C(c^2),
    e=3, f=2, generic map degree=8.

This disproves the attempted extension "J=K*u^(e-1), finite map and smooth
critical line imply f=1". It even retains one irreducible critical component
and a singular rational image. Rank zero occurs at the origin; overlooking
that point is the invalid e=2-to-e=3 transfer.

It is NOT a Keller counterexample. Removing u=0 from its source gives
Spec C[u,u^(-1),c], whose unit u is nonconstant, so this open is not A2.
The complete actual R subset A subset C[x,y] / source-open contract is absent.
For the q=1,e=3 pure chart u=1/x, c=x^4*y+x, the output B has an uncanceled
(3/8)*x^(-2) term. Thus this control also fails the whole-source membership
condition explicitly. It cannot be spliced into another source's divisor data.

## 7. Review and the actual unresolved implication

The geometric closure attempted here does not work uniformly. Section 3
proves the e=2 residue-degree restriction. Section 6 refutes its proposed
all-e extension. Section 5 refutes the further inference from birationality
to pointwise injectivity or a smooth embedded target image.

What a successful source-global proof still must add is an implication using
one actual original-plane embedding and its COMPLETE boundary that excludes
these residual behaviours, or a different universal contradiction. The local
finite-map identities alone do not supply it. This packet does not prove
that every genuine global boundary method is exhausted.

Existing source inputs at the pinned base:
- all-prime-adapter-coverage/primitive-residue-exact-contact-20260926.md;
- all-prime-adapter-coverage/review-ramified-selector-20260926/review.md;
- W16/uniform-chart-exact-j/quotient-point-jacobian-20260925/result.md;
- W16_GLOBAL/ramified/mixed-residue-normal-form/result.md, especially its
  complete source-end test, which the controls above fail.

Literature context, not a novelty claim: El Amrani, Granger, Loeb and Tan,
"Smooth critical points of planar harmonic mappings", arXiv:1407.3403v1,
Appendix A, Theorem A.1, gives the corresponding local regular-critical-point
order-pair statement. The HTML statement and proof were read; no harmonic
hypothesis is imported into this complex polynomial argument. The elementary
coefficient proof above gives the global affine-line residue-degree adapter.
https://arxiv.org/html/1407.3403v1#A1.ThmtheoremA.1

The companion exact checker corroborates (1)-(4), the node, the composed
boundary obstruction, and both failed source entrances. It is not independent
review and does not certify the global missing implication. Keep W16 OPEN.
