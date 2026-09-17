# Coverage from an arbitrary Keller pair: the direct FE route and the model gap

Date: 2026-09-16. Author: GPT-6 Astra Pro.
Status: PROVED-HERE at author-proof scope for the constructions and conditional implications; independent review pending. Universal FE and universal JD coverage remain OPEN. No priority claim is made for standard curve arguments.

## 1. The normalized generic fibre really is available for every pair

Let P,Q in C[x,y] satisfy J(P,Q)=kappa!=0. In particular P has no affine critical point. Put K=C(P) and let L be the relative algebraic closure of K in C(x,y). It is a finite extension of K. Let A be the normalization of C[P] in L, finite over C[P]. Since each element of A is integral over C[P] and C[x,y] is integrally closed, A is a subring of C[x,y].

The smooth affine curve Spec(A) is dominated by an affine line: restrict its map from A^2 to any line on which P is nonconstant. Its smooth projective completion is consequently rational (equivalently apply Luroth to the resulting function-field inclusion in C(t)). All units of A are units of C[x,y] and hence are constants. A smooth rational affine curve is P^1 minus a nonempty finite set; if at least two points were removed a rational function with divisor supported on two of them would be a nonconstant unit. There is therefore exactly one removed point, and A=C[R] for an actual R in C[x,y].

It follows that P=h(R), h in C[z]. If deg(h)>1, choose a root c of h'. The nonconstant polynomial R-c has a zero in A^2, and dP=h'(R)dR vanishes there, contradicting J(P,Q)!=0. Thus deg(h)=1 and L=K.

In characteristic zero this relative algebraic closedness says that the generic P-fibre is geometrically integral. Over the algebraic closure Kbar, let C be that smooth affine fibre and Cbar its smooth projective completion. The nonconstant function Q gives a finite separable map

    f:Cbar -> P^1_Kbar

of degree d=[C(x,y):C(P,Q)]. This degree is unchanged by the constant extension because the generic fibre is geometrically integral. Its genus g is a nonnegative integer. This construction has used no special Newton face or polynomial coordinate normalization.

## 2. Exact ramification inventory

On the affine curve C, Q is unramified: the independent differentials dP,dQ supplied by the constant Jacobian make dQ nonzero on every tangent line to P=constant. Let S be the set of poles of Q on Cbar, and s=|S|>=1. Every pole lies outside C. Let E be the set of the other missing points Cbar\\C, namely those where Q is finite.

For a geometric missing point z let e_z be the ramification index of Q; at a pole it is its pole order. The sum of the pole orders is d, so the ramification contribution over infinity is d-s. Riemann-Hurwitz in characteristic zero therefore gives EXACTLY

    sum_(z in E)(e_z-1)=2g-2+2d-(d-s)=2g-2+d+s.        (RH-FE)

Primary source checked: Stacks Project, Section 53.12, tag 0C1B, especially its characteristic-zero formula, and Lemma 53.12.4, tag 0C1F:
https://stacks.math.columbia.edu/tag/0C1B
https://stacks.math.columbia.edu/tag/0C1F
Accessed 2026-09-16. All points here are geometric, so their residue-field degree factors are one. No tame/wild ambiguity occurs in characteristic zero.

## 3. FE directly forces generic degree one

Suppose every z in E is unramified, e_z=1. Then (RH-FE) gives

    0=2g-2+d+s.

Since g>=0 and d,s>=1, the ONLY possibility is

    g=0, d=1, s=1.

The degree-one consumer in note 03 then constructs polynomial A,B and derives all four inverse identities. Thus the proposed INDIVIDUAL-END statement FE, applied to every arbitrary plane Keller pair's geometric generic fibre, would already prove unrestricted JC2 WITHOUT a JD or extremal-exponent bridge.

Conversely an automorphism has C=A^1 and Q a coordinate on it, so E is empty. In this precise generic-fibre formulation, universal FE is equivalent to JC2, not a weaker local auxiliary fact. In particular any hypothetical degree d>1 pair MUST have a finite missing end with e_z>1, since the right hand side of (RH-FE) is at least d-1>0.

This is a consumer and an exact obstruction inventory, not an individual-end obstruction. No proof that the left side vanishes was obtained. It is not legitimate to call the aggregate formula a completion of Attack B.

As a negative control outside the plane hypothesis, on C=G_m the regular map Q=t^d, d>1, is unramified on C but has a finite missing end of index d at zero. Its inventory is d-1=2*0-2+d+1. Polynomial/regular primitives on an affine curve alone do not supply FE for that curve.

## 4. The B_n producer does not provide arbitrary-source coverage

Use the literal polynomial decoder in the imported one-shot packet, for n>=2:

    s=1+x*y^n,
    q=y*s,
    w=1-s^n,
    r=sum_(j=1)^n binom(n,j)*x^j*y^(n*(j-1)).          (D)

Its relation and three native Jacobians are independently checked by the attached script. In the function field,

    s^n=1-w, y=q/s, x=(s-1)*s^n/q^n.

Moreover q and s are algebraically independent, by the displayed birational inverse from x,y. Thus

    C(x,y)=C(q,s), C(q,w)=C(q,1-s^n),
    [C(x,y):C(q,w)]=n.                               (6)

Irreducibility can also be seen by Eisenstein for Z^n-(1-w) at the prime 1-w in C(q)[w]. If F,G in B_n have nonzero constant bracket, they are algebraically independent and the decoded polynomial map has generic degree

    n * [C(q,w):C(F,G)].                              (7)

Its Jacobian is n*{F,G}, a nonzero constant. For n=2, the two original points (-1,1),(-1,-1) have the same image (q,w,r)=(0,1,-1), giving a collision for every such decoded pair. No actual F,G with constant bracket have been supplied here.

The fixed B_2 decoder can therefore only produce EVEN generic degrees. Legal polynomial source and target automorphisms preserve generic degree. A theorem claiming that every hypothetical plane Keller counterexample is put into this fixed decoder must supply this coverage, including the required field-degree restriction. This is not a claim that an odd-degree counterexample exists. It is a rigorous scope constraint, not a universal exclusion.

Even excluding every bracket-one pair in B_2 would by itself exclude only that construction family. No assertion that arbitrary Keller counterexamples factor through (D), or through any B_n, is proved by the imported U2, X1, or one-shot packets read in this run.

## 5. Exact surviving alternatives

There are two honest universal obligations, not a proved identification of them:

- the ORIGINAL-PLANE route: rule out every ramified finite missing end in section 1, using the ambient polynomial Keller hypotheses; or
- the DESCENT route: produce a legal decreasing step for every arbitrary pair in a common well-founded invariant, without assuming it already lies in B_2 or a balanced chart.

For the controlled B_2 route, note 01 still lacks JD. Note 02 treats finite-w q-pole ends, not w-pole ends. The complete actual-weight (2,3) survivor retains the imported nodal-pencil data recorded in note 05. None of those restrictions supplies arbitrary-source coverage.
