# Reduced Jung words of length at most two at the ordered D0 mark

24 September 2026. AUTHOR-PROOF; independent review pending. Scoped classification for SOURCE_AUTOMORPHISM; no graph or allocation state is changed.

## Exact claim and chart

Work over the literal generic D0 chart

    t=xy, rho=x^3*y^2, x=rho/t^2, y=t^3/rho.

For v=ord_D0, v(x)=-2, v(y)=3, and every nonzero complex constant has value zero. The D0 test in this package is the exact ordered-mark condition v(XY)=1 for the output coordinates (X,Y).

Use Jung–van der Kulk in the form Aut(C^2)=Aff *_S E, where S=Aff intersect E and

    E: (x,y) -> (a*x+p(y), b*y+c),  a,b in C^*.

For a one-syllable word, S is allowed and the same map may be described in either factor. A reduced word of length two alternates between factors, with its affine syllable outside S and its E syllable nonlinear. Composition is read right to left.

The classification is complete for reduced lengths one and two:

1. A one-syllable affine map preserves the D0 valuation mark exactly in the two coefficient families listed in Section 1.
2. A one-syllable triangular map preserves it exactly when its vertical translation is zero.
3. Among reduced two-syllable words, every E-after-A word fails the mark. An A-after-E word preserves it exactly under one explicit cancellation condition.

These are D0 valuation statements only.

## 1. Length one

### Affine syllables

Let

    g(x,y)=(A*x+B*y+u, C*x+D*y+w),  AD-BC != 0.

If A is nonzero, the term A*x uniquely gives v(X)=-2. If A=0, invertibility forces B and C nonzero, and X=B*y+u has value zero when u is nonzero and value 3 when u=0.

If C is nonzero, C*x uniquely gives v(Y)=-2. If C=0, invertibility forces A and D nonzero, and Y=D*y+w has value zero when w is nonzero and value 3 when w=0. The unique lowest-valuation terms cannot cancel: the three possible input term values are -2, 0, and 3.

It follows that v(XY)=1 exactly in these cases:

- C=0 and w=0. Then A,D are nonzero, v(X)=-2 and v(Y)=3. B and u are arbitrary.
- C!=0, A=0 and u=0. The determinant condition then forces B!=0. Here X=B*y, v(X)=3 and v(Y)=-2; D and w are arbitrary.

For completeness, in the remaining affine cases the product valuation is -4 if A and C are both nonzero; it is -2 if C!=0, A=0, u!=0; and it is -2 if C=0, w!=0. Thus no omitted zero-coefficient or translation case has value 1.

The first survivor lies in S. The second lies outside S and is a genuine one-syllable nontriangular affine map.

### Triangular syllables

Let

    beta(x,y)=(a*x+p(y), b*y+c),  a,b != 0,

with p any polynomial, including zero or degree at most one. Since every nonzero term of p(y) has valuation at least zero, a*x uniquely gives v(X)=-2. Also v(Y)=0 if c!=0 and v(Y)=3 if c=0. Therefore

    v(XY)=-2 if c!=0, and v(XY)=1 if c=0.

So exactly the triangular maps with zero vertical translation preserve the D0 valuation mark. When deg(p)<=1 this is the same affine S case already counted above; when deg(p)>=2 it is a one-syllable E\S survivor.

## 2. Length two

Every reduced length-two word has one nonlinear triangular syllable and one affine syllable outside S. Write

    beta(x,y)=(a*x+p(y), b*y+c),  a,b != 0, d=deg(p)>=2,
    alpha(x,y)=(A*x+B*y+u, C*x+D*y+w), AD-BC != 0, C!=0.

The two orientations are exhaustive.

### Affine after triangular: alpha o beta

Put (x1,y1)=beta(x,y). The triangular equations give v(x1)=-2 and v(y1)=0 if c!=0, otherwise 3. In the outer affine map, C*x1 is the unique pole in Y, hence v(Y)=-2.

If A!=0, A*x1 is the unique pole in X, so v(XY)=-4. If A=0, invertibility forces B!=0 and X=B*y1+u=B*b*y+(B*c+u). Its value is 3 exactly when B*c+u=0, and is zero otherwise. Consequently

    v(XY)=1 exactly when A=0 and u=-B*c.

This condition is compatible with invertibility: A=0 forces B,C!=0, while D and w are unrestricted. It accounts for every translation of both syllables. Under the condition the output has X=B*b*y and the leading term of Y is C*a*x, so their product has valuation 1 with nonzero leading coefficient B*b*C*a.

### Triangular after affine: beta o alpha

Put (x0,y0)=alpha(x,y). Since C!=0, the term C*x gives v(y0)=-2. The other coordinate satisfies v(x0)=-2 if A!=0; if A=0 then B!=0 and v(x0)=0 for u!=0 or 3 for u=0. In all cases v(x0)>=-2.

The outer triangular map has Y=b*y0+c, hence v(Y)=-2. If lambda is the nonzero leading coefficient of p, then lambda*y0^d has value -2d. Every lower-degree term of p(y0) has larger value, while a*x0 has value at least -2. Therefore v(X)=-2d, with no possible cancellation of the degree-d term, and

    v(XY)=-2d-2<0.

This proves that no reduced E-after-A length-two word preserves D0, including A=0 and all translations. Lower polynomial terms and a*x0 can cancel one another when their values tie, but their values remain strictly above the degree-d term.

## 3. Amalgam reductions and exact scope

The two-syllable analysis assumes reduced Jung form. If two adjacent factors belong to the same factor group, multiply them there first. If a factor lies in S next to a factor from Aff or E, absorb it into that factor. The result either has reduced length one or is one of the two alternating forms above. In particular, an affine triangular map is not an extra length-two case, and a triangular affine shear is treated by the one-syllable calculations. The identity is length zero and preserves v(xy)=1.

The complete reduced length-at-most-two D0 survivor list is therefore:

- affine C=0,w=0;
- affine C!=0,A=0,u=0;
- triangular beta with c=0;
- reduced alpha o beta with A=0,u=-B*c.

The first and third descriptions overlap on triangular affine maps in S. A concrete reduced length-two survivor is beta(x,y)=(x+y^2,y), alpha(x,y)=(y,x): then alpha o beta has output (y,x+y^2) and v(XY)=1.

## Package boundary

- Exact source and chart: the generic D0 valuation in the displayed literal chart.
- Claim and consumer: complete classification of reduced Jung words of syllable length at most two that satisfy the D0 test recorded under SOURCE_AUTOMORPHISM.
- Controls: reviewed E-A-E and A-E-A length-three seed packets, and the independently reviewed induction for every reduced word of length at least three, all pinned in freeze.json.
- First remaining gap: test these D0 survivors against the retained residue, E/M, and other global marks; D0 valuation preservation alone does not certify the full marked stabilizer.
- Cheap falsifier: any permitted affine or triangular coefficient choice outside the displayed families, or any reduced E-after-A word, with v(XY)=1 would contradict the classification. The listed examples also show the survivor set is nonempty.
- Next test: audit only the listed families against the other retained marks, then determine whether any survivor is compatible with a legal source normalization having a decreasing invariant.
- Owned output: research/coord-20260924/queue/source-normalization/short-words/.

This packet classifies only preservation of v(XY)=1. It does not prove membership in the full marked stabilizer, preserve unrelated global markings, establish a terminating source normalization, construct or normalize a particular Keller source, or imply a JC2 conclusion.
