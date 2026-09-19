# Exact Chebyshev rigidity of the surviving A-series pencil

20 September 2026. **AUTHOR-PROOF CANDIDATE; fresh independent review required.**
Actual main checked immediately before integration:
`1586e761be6b4d32b5531268f03f601cf9f2d6b0`.
This is a continuation of note03, not a repetition of the spectral argument
in note04. It does not require note04's Picard--Lefschetz inputs when
applied directly to a pair with r=2 and s odd. No full JC2 conclusion,
independent review, or repository-wide gate is claimed.

## 1. Exact normal form of the entire remaining A-series target

Assume all original-source hypotheses of note03, with r=2 and odd s>=3.
Let W be its actual polynomial target pencil. Thus

    W(U,V)=V^2-beta^2 U^s+terms of target weight <2s,
    wt(U)=2, wt(V)=s,

and W has exactly two critical values; all its s-1 finite critical points
are Morse, equally divided between two rational nodal fibres.

**Theorem.** Legal triangular/affine target coordinate operations and an
affine change of the pencil parameter put W in the exact form

    W(U,V)=V^2-T_s(U),                                   (1.1)

where T_s is the degree-s Chebyshev polynomial. These are changes of the
two polynomial target coordinates, plus a harmless relabelling of the
pencil value. They preserve the condition that the original map has a
constant nonzero Jacobian. They do not assume its inverse.

**Proof.** Write W=V^2+A(U)V+B(U). The strict target-weight condition gives
deg A<=floor((s-1)/2). Replace V by V+A(U)/2, a genuine polynomial target
shear, obtaining W=V^2-g(U), deg g=s. All critical points are V=0 and
g'(U)=0; the Morse condition says that g' has s-1 distinct roots.
The two critical values of W therefore mean that g has exactly two
critical values. Translate/scale the pencil value and rescale V by a
nonzero constant so that the critical values of g are +1 and -1.

Every root of g' is then a double root of g^2-1, and no root has higher
multiplicity because g' is squarefree. Consequently

    g(U)^2-1=(1/s^2)(U-u0)(U-u1) g'(U)^2,               (1.2)

where u0,u1 are distinct. The degree and leading coefficient determine the
quadratic factor and the constant 1/s^2. Its two roots are simple:
any multiple root of g^2-1 would already be a root of g', and its exact
double multiplicity has been removed. An affine change of U sends u0,u1
to -1,+1. The chain rule changes (1.2) into

    s^2(g^2-1)=(U^2-1)g'^2.

Differentiate and cancel the nonzero polynomial 2g'. This gives

    (U^2-1)g''+U g'-s^2 g=0.                            (1.3)

Comparing coefficients from degree s down shows that the polynomial
solutions of this equation form a one-dimensional space, spanned by T_s.
Equation (1.2) fixes the multiplier to +/-1. Since s is odd, U->-U
absorbs the minus sign. This proves (1.1). QED.

This is an elementary proof of the familiar two-simple-critical-value
Chebyshev characterization. No novelty for that univariate theorem is
claimed. Its relevance here is that note03 produces its hypotheses from
an actual polynomial Keller source at the primitive maximal gap.

## 2. The map on the actual source line is also explicit

By note03, the source line y=0 maps through the normalization of one of the
two nodal fibres with an affine-linear normalization parameter h(x)=ux+v,
u!=0. In the coordinates of (1.1), those normalizations are

    W=+1: U=2h^2-1, V=sqrt(2) T_s(h),
    W=-1: U=1-2h^2, V=i sqrt(2) T_s(h).                 (2.1)

The signs of V can be changed by h->-h. These formulas follow directly
from T_s(T_2(h))=T_2(T_s(h)) and oddness of T_s. Their function fields
are C(h): U determines h^2 and the odd polynomial T_s(h)=h R(h^2)
recovers h rationally. They are polynomial normalizations, not just formal
parametrizations.

Both maps are immersions. Away from h=0 the derivative of U is nonzero;
at h=0 the derivative of T_s is s*(-1)^((s-1)/2), which is nonzero.
The (s-1)/2 nodes correspond to the nonzero roots of T_s paired as h,-h.
They are DISTINCT finite points of the original source line, not two
branches at one source point. Their target collisions cannot be used as
an immediate contradiction to local invertibility.

After a legal affine reparametrization of source x, (2.1) is a literal
restriction on the original P,Q along y=0. It is not an assertion that
P or Q is a global coordinate.

## 3. Why this is a reduction rather than a hidden closure claim

The target polynomial V^2-T_s(U) really does have the two rational nodal
fibres required by note03. Thus classifying the target pencil has not
made it impossible. The exact remaining A-series problem is:

    extend the source-line map (2.1) and the original nonmonomial
    signed faces to TWO GLOBAL SOURCE POLYNOMIALS with J=constant!=0,
    while preserving every actual missing/retained component.

A finite or formal extension in the normal direction is not such a pair.
In particular the source-line immersion always admits a polynomial first
normal jet with the desired Jacobian: its two tangent derivatives are
coprime, so Bezout supplies the first coefficients. That observation is
NOT a polynomial-extension theorem in two variables. It prevents another
invalid attempt to close the problem from the first normal derivative.

The concurrent `maximal-gap-target-algebra-normal-form.md` also remains
in force at its conditional scope. Once T=W(P,Q) has weight zero, the
entire target weight spectrum is D*<2,s>. Looking for a still higher-degree
polynomial target multiplier in the SAME missing weight is therefore
provably futile under these reduced hypotheses.

The E6 and E8 target pencils from note04, nonmaximal gaps, proper powers
of H, and cases with nonintegral (b-a)/D are not classified by this note.
No general source-face coverage theorem has been supplied.

## 4. Review and evidence

The new review obligation is the adapter from note03's complete critical
budget to the squarefree derivative g', the exact factorization (1.2),
the legal target coordinate changes, the polynomial ODE uniqueness, and
the normalized source-line formula (2.1). The Chebyshev identity itself
is not an original research claim. A'Campo--Portilla Cuadrado,
arXiv:2503.10424v1, section5.3, provides primary-source background on
Chebyshev polynomials and their critical values; the proof needed here
is written in full rather than imported as an unchecked classification.

https://arxiv.org/html/2503.10424v1

This note contains author mathematics only. The supplemental checker for
notes01--04 records 302 finite algebra checks in its separate replay
record; those checks are not a review or a claim to verify this new
normal-form theorem. All upstream source-to-pencil hypotheses and the
full remaining extension problem must remain explicit.
