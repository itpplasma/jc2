# E: integral-centroid descent of finite generic symmetries

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**; the imports
are classical and no priority or unrestricted JC2 claim is made.
Pre-write main: `c5ae7ee234081691982b232fa9fae36a1237cb63`.
The latest PLAN and both new E-SPECIAL Luna reviews were read. This note does
not depend on the unreviewed E-GENERIC affine-exhaustion or duality theorem.
No CAS, full gate, Lean run or independent review is claimed for this note.

## 0. Quantified theorem and the change of mechanism

Let F=(P,Q):U=A^2_C -> A^2_(t,q) be a polynomial Keller map, normalized to
J(P,Q)=1. Assume every closed P-fiber is irreducible. Fix these coordinates
BEFORE introducing the generic curve. Assume the complete nonproper locus
D projects finitely to A^1_t. Put

    S=C[x,y], k=C(P), B=k tensor_(C[P]) S, L=C(x,y).

An automorphism below means a k-algebra automorphism of the ACTUAL affine
generic fiber ring B. Equivalently it is a k-automorphism of its smooth
projective completion preserving the COMPLETE affine boundary as a set.
It is not merely an automorphism of the projective curve, a branch-value
permutation, a topological mapping class, or an automorphism defined only
after a nontrivial extension of k.

**Theorem SD (symmetry descent).** If D is nonempty, EVERY finite-order
sigma in Aut_k(B) extends to a polynomial automorphism of the original
C[x,y], preserving P and every finite parameter. More precisely, for a root
of unity a in C* and a polynomial zeta in C[t],

    sigma(Q)=a Q+(1-a) zeta(P).                         (SD1)

The polynomial zeta is the centroid of the complete set of distinct finite
omitted generic Q-values. The extension is to the ORIGINAL source, not to
an unspecified birational model.

**Theorem SI (symmetry inverse consumer).** Under the source hypotheses
above, if Aut_k(B) contains any nonidentity finite-order element, then F is
a polynomial automorphism.

Consequently a hypothetical noninvertible reduced Keller source of generic
genus >=2 has

    Aut_k(B)={1}.                                      (SD2)

This is a new sufficient consumer, not a proof that such a symmetry exists.
Unlike extending an arbitrary rational vector field, the finite symmetry
has an integral target action; that action preserves the finite
normalization and the entire missing boundary. These are the source-global
objects that eliminate its finite-value extension defects.

## 1. Units force the action on Q to be affine

The Keller identity gives

    Omega^1_(B/k)=B dQ.

Also B*=k*. Here is the source proof: write a unit as f/h(P), with
f in S and h in C[t] nonzero. Its inverse gives f g=h(P)h1(P). The UFD
S and irreducibility of every P-c force f to be a constant times a product
of factors P-c. Thus f/h(P) belongs to k*. This is the same complete
source-unit argument as docs/generic-fiber-mordell-weil.md, Section 2.

Pullback by sigma is an invertible B-semilinear map of the free differential
module. Hence

    d(sigma Q)=a dQ,      a in B*=k*.

Relative differentiation is over k. Geometric integrality makes k
algebraically closed in L, so d(sigma Q-aQ)=0 implies

    sigma Q=aQ+b,        b in k.                       (1)

This is a proof using the full polynomial source's unit group, not an
assertion that every regular derivation or every Riemann--Roch function is
affine in Q.

If sigma has finite order m, iteration of (1), with sigma fixing k, gives
sigma^m(Q)=a^m Q+b(1+a+...+a^(m-1)). Since Q is transcendental over k,
a^m=1. Thus a is a constant complex root of unity. If a=1, characteristic
zero forces b=0. If a!=1, finite order alone does NOT remove poles of b;
that is exactly the obstruction addressed next.

## 2. The centroid removes ALL parameter denominators

Because D->A^1_t is finite, its monic reduced equation is

    Delta(t,T)=T^d+d1(t)T^(d-1)+...+dd(t),
    di(t) in C[t], d>=1.                              (2)

On the generic t-fiber its roots are exactly the DISTINCT finite Q-values
of missing points. These include images of omitted unramified sheets, not
only branch values. This identification follows from the actual finite
normalization described in Section 3. All conjugates are retained.

Let alpha_1,...,alpha_d be the distinct roots after splitting, and define

    zeta(t)=(alpha_1+...+alpha_d)/d=-d1(t)/d in C[t].   (3)

The affine formula (1) means that sigma preserves the pole divisor of Q.
Since it also preserves the complete affine boundary, it permutes its finite
part. Consequently T->aT+b permutes the complete distinct-value set
{alpha_1,...,alpha_d}. Taking its centroid gives

    zeta=a zeta+b,       b=(1-a) zeta.                (4)

Therefore b is POLYNOMIAL in P. Formula (SD1) holds without deleting a single
finite value. In particular the rational-fiber loophole that survives a
pure valuation-genus argument is gone for these finite symmetries.

Repeated values at different omitted points are not a defect of this step:
we only take the centroid of the set of values, which is invariant under an
affine permutation. We do NOT replace the missing-point divisor or its
ramification weights by this distinct-value set.

Equation (SD1) gives a genuine polynomial target automorphism

    tau(t,q)=(t,a q+(1-a)zeta(t)),
    tau^(-1)(t,q)=(t,a^(-1)q+(1-a^(-1))zeta(t)).       (5)

The centered target coordinate q-zeta(t) transforms by the constant
character a. This is not a ramified base change or a rational target shear.

## 3. Finite normalization descends the symmetry to the whole source

Put R=C[P,Q], let A be its integral closure in L, X=Spec A, and retain the
actual open immersion j:U=A^2 -> X, with F=pi o j and pi:X->A^2 finite.
These are the standard same-source normalization inputs already reviewed
in the repository. Let M=X minus U, with its reduced closed support.

Since sigma is a field automorphism and sigma(R)=R by (5), it preserves the
integral closure A: applying sigma to a monic integral equation over R gives
another such equation. The inverse gives equality. Thus sigma induces an
automorphism of X over the target automorphism tau, fixing P.

### 3.1 No isolated missing components

For completeness, the source-affineness argument supplies the purity needed
here. Suppose z were an isolated component of M. Choose an open neighborhood
W of z meeting no other component of M. The original coordinate functions
x,y are regular on W minus {z}. Normality of the surface extends them across
z, since it has codimension two. They define g:W->A^2. The maps j o g and
the inclusion W->X agree on W minus {z}, hence on W by separatedness. Their
value at z would place z in j(A^2), a contradiction.

Thus a nonempty M is a union of its finitely many prime divisors. Points
lying on those divisors remain included; purity is not a deletion of their
singular or intersection points.

### 3.2 Every missing divisor is horizontal for the FIXED P

The finite morphism pi maps a missing divisor to a curve in D. If that
divisor were vertical over a finite t=c, its image would be a positive-
dimensional subset of the finite fiber D_c, impossible. Hence every missing
divisor dominates A^1_t. Its generic point appears in the generic missing
set M_eta=X_eta minus U_eta.

Because sigma(B)=B and sigma(A)=A, the automorphism of X preserves the open
generic source U_eta and therefore M_eta. Every component of M is the
closure of a point of M_eta. Hence sigma permutes these WHOLE components,
and purity proves sigma(M)=M. It follows that sigma preserves X minus M=U.
Its restriction is the required polynomial automorphism of the ORIGINAL
plane, including every fiber P=c. This proves Theorem SD. QED.

This argument is unaffected by quotient singularities of X, multiple missing
components, their special points, or ramification. It does not assume X
smooth. Normality, finiteness, actual affineness and horizontal completeness
are the exact hypotheses used.

## 4. A nontrivial finite polynomial symmetry of a Keller component closes

We use two classical primary-text-checked facts, with their scopes recorded
in Section 8:

* a finite cyclic group of polynomial automorphisms of A^2_C is polynomially
  linearizable;
* a polynomial Keller map injective on one affine line is a polynomial
  automorphism (Gwozdziewicz, Theorem 1.1).

Here is their exact consumer. Let sigma be a nonidentity finite-order
polynomial automorphism with sigma(P)=P. In polynomial coordinates u,v,
linearization and diagonalization give

    sigma(u)=lambda*u,       sigma(v)=rho*v.

The origin is fixed, and dP is nowhere zero there. Since P is invariant,
its nonzero linear part is invariant. Therefore at least one eigenvalue is
one. Both cannot be one, because sigma is nonidentity and already linear.
After exchange write lambda=1 and rho!=1. The whole line v=0 is fixed.

Invariance of P implies P_v(u,0)=0 for every u. The submersion condition
therefore gives P_u(u,0)!=0 for every complex u. A polynomial in u without
zeros is a nonzero constant, so

    P(u,0)=alpha*u+beta,        alpha!=0.             (6)

Thus the transformed Keller pair (P,Q) is injective on v=0: its first
coordinate alone is injective there. Gwozdziewicz's theorem gives a
polynomial inverse. Undo the polynomial source coordinates to obtain the
inverse of F. Neither generic injectivity nor injectivity on a missing
normalization divisor was substituted for injectivity on this ACTUAL line.

If the nonproper set is empty, F is already finite etale on A^2 and the
standard connected-cover/degree-one consumer gives its polynomial inverse.
If it is nonempty, Theorem SD extends the given finite generic symmetry,
and the preceding argument gives the inverse. This proves Theorem SI.

A smooth projective curve of genus >=2 has finite automorphism group; every
affine-curve automorphism extends uniquely to its projective completion.
Thus every element of Aut_k(B) has finite order in the high-genus branch.
Theorem SI proves (SD2) for a hypothetical noninvertible source.

## 5. Explicit inverse transport, and which operations are permitted

Gwozdziewicz yields the inverse of the actual transformed Keller pair, not
merely a formal or rational inverse. Let theta:A^2_(u,v)->A^2_(x,y) denote
the source linearization coordinates, and H=F o theta. For its polynomial
inverse K one has

    G=theta o K,
    G o F=id_(x,y),       F o G=id_(t,q).

Both component identities in each composition are included. If F was the
Kaliman target transform tau0 o F_original, with tau0 and its inverse
stored in the source record, then G_original=G o tau0 and both inverse
compositions follow. The fixed P, its generic curve and its boundary are
not changed after the symmetry is supplied.

The finite-projection hypothesis can be arranged in the initial E target
choice: after Kaliman's initial target change, write d_N(u,v) for the top
homogeneous part of a reduced equation of the complete nonproper curve.
Under t=u+bv, q=v, its leading q coefficient is d_N(-b,1), nonzero for all
but finitely many b. These are additional exclusions from Kaliman's cofinite
set of irreducible-fiber directions. BUT this is an INITIAL source adapter,
not permission to change P later and carry an old generic symmetry along.

## 6. The valuation approach, its exact limitation, and its repair here

There is a useful independent partial extension lemma. For a polynomial P
with all closed fibers irreducible, a k-automorphism of the generic affine
fiber cannot have a pole along a fiber P=c of positive geometric genus.
Indeed resolve the pencil on a smooth projective surface W by blowups only
at infinity. Its boundary components are rational. Resolve a birational
symmetry of W by point blowups on both sides (Stacks, 54.17). A positive-
genus strict fiber cannot be contracted by a birational morphism of smooth
surfaces: every exceptional curve in such a factorization is rational.
It must map birationally to a positive-genus vertical component over c,
which is the same strict fiber, as all other components are boundary.
Consequently its divisorial valuation is preserved. Horizontal source
regularity was already part of the generic affine automorphism hypothesis.

This only confines poles to rational special fibers and does not itself
settle them. Theorem SD is stronger: for a finite symmetry of the actual
Keller source with nonempty finite-over-P D, (4) supplies a polynomial target
action and Section 3 extends it across even those rational fibers. No
rational-fiber exclusion or all-fiber genus equality is assumed.

## 7. Controls, nonclaims, and the first remaining gap

**Empty nonproper locus must be a separate branch.** For P=x,Q=y, the generic
involution x->x,y->-y+1/x is an automorphism of C(x)[y] but not of C[x,y].
It has order two and a genuine pole at x=0. Here D is empty, so there is no
nonempty centroid set to give (4). F is nevertheless an automorphism,
exactly as Theorem SI says. This refutes an unguarded version of Theorem SD,
not the stated theorem.

**A polynomial submersion without a mate is insufficient.** The polynomial
P=x+x^2*y^2 is fixed by y->-y and has no affine critical point:
P_y=2x^2y and P_x=1+2xy^2 cannot vanish together. Its P=0 fiber is reducible.
The fixed-line calculation does not manufacture a Keller mate. Such a mate
would make Gwozdziewicz apply, which would in particular force P to be a
coordinate, contradicting this reducible fiber.

**Geometric or unpointed automorphisms are insufficient.** A hyperelliptic
involution need not preserve the complete puncture divisor. Merely knowing
that the compactification has genus two does not meet the hypothesis.
Likewise an affine permutation of the branch-value set need not lift to an
automorphism of the actual covering/source curve. A symmetry defined only
after a finite extension of C(P) must descend before Theorem SD applies.
The theorem asserts none of these missing adapters.

**Old E controls stay legal.** The localized t=y^2-x^n example is not the
original polynomial plane and has extra units; the source-unit and source-
normalization descent argument above cannot be transferred to it. Note 05's
literal-Jacobian-one cusp control also has the nonconstant unit x and rational
rather than polynomial target functions. Its nonzero E class is consistent
with every statement here.

The exact surviving E parent is still generic vanishing (or an alternative
universal contradiction). Theorem SI removes the sector where a nontrivial
FINITE k-automorphism of the COMPLETE actual affine generic fiber is
produced. There is no proof that every high-genus survivor has such a
symmetry; indeed most abstract pointed curves have trivial automorphism
group. This is a source-faithful symmetry consumer, not a symmetry producer.
No implication 'finite local monodromy => a k-rational generic automorphism'
is used; that implication is not automatic.

## 8. Primary literature and read-depth record

**Plane linearization.** H. Kraft and P. Russell, Families of Group Actions,
Generic Isotriviality, and Linearization, arXiv:1204.3196v1 (14 April 2012),
Section 3, Lemma 2 and its proof; published Transformation Groups 19 (2014),
779--792, DOI 10.1007/s00031-014-9274-9.
https://arxiv.org/html/1204.3196v1
The primary research text was read in HTML, specifically Lemma 2 and the
amalgamated-product/linearization argument. Its specialization Y=Spec C
and a finite cyclic reductive group supplies exactly the needed polynomial
linearization. This does not import any linearization claim for dimension
three. The original Kambayashi 1979 publisher fetch returned 403; no reading
of that unavailable primary paper is claimed.

**One-line inverse.** J. Gwozdziewicz, Injectivity on one line,
arXiv:alg-geom/9305008v1 (19 May 1993), Theorem 1.1.
https://arxiv.org/pdf/alg-geom/9305008
Both pages, the theorem, and its proof were read in the primary PDF and
visually inspected. It requires an algebraically closed field of
characteristic zero, a POLYNOMIAL Keller map, and injectivity on an ACTUAL
affine line. Section 4 verifies all three after a polynomial source change.
This is a classical imported consumer, not a new inverse theorem.

**Surface factorization, used only in Section 6.** Stacks Project,
Section 54.17, Lemmas 54.17.1--2 (tag 0C5Q), and Lemma 54.4.3 (0C5H).
https://stacks.math.columbia.edu/tag/0C5Q
https://stacks.math.columbia.edu/tag/0C5H
Primary statements and proofs read in HTML. Their regular two-dimensional,
proper/birational hypotheses are satisfied by the resolved projective
surface and its common resolution. They are not being applied to the
possibly singular finite normalization X in Section 3.

All bibliographic/graph edits are proposed through the lane integration
handoff, preserving the user's prohibition on rewriting shared dashboards.

## 9. Finite Luna obligations

1. Rebuild B*=k* and d(sigma Q)=a dQ, including the relative constant field.
2. Check finite order forces a in C* but does not itself control b; verify
   the centroid argument with repeated values, all conjugates and e=1
   missing sheets retained in the source record.
3. Audit sigma(A)=A, missing-boundary purity, horizontality for the fixed P,
   and the closure argument at EVERY finite value, including singular X.
4. Check the D=empty separate branch against the explicit 1/x involution.
5. Rebuild the finite-group linearization/fixed-line/Jacobian inverse
   consumer from the primary statements and verify the four compositions.
6. Check Section 6 independently; it is not a hidden premise of SD or SI.
7. Confirm the theorem excludes only actual descended pointed symmetry
   sectors, not arbitrary genus-two, branch-symmetric, or isotrivial data.

No full-scope node should be promoted before these checks. The proof itself
is complete at the quantified hypotheses above; symmetry production and
generic E vanishing remain unproved source implications.
