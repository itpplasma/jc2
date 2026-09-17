# R12-07: dynamic resonant key descent and the exact orbit obstruction

16 September 2026. AUTHOR PROOF; independent review pending.
Base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
This proves a genuine, finite, polynomial target-change algorithm on its
specified resonance locus. It does NOT prove universal A-DESC.

## 1. Interface and notation

Work over C. Let J(P,Q)=kappa be a nonzero constant, and let 1<m<n be
coprime. Retain the R11 terminal-key interface:

    deg_x P=mU, deg_x Q=nU, 0<U<V,
    [x^(mU)]P=a R(y)^m, [x^(nU)]Q=b R(y)^n,
    a,b != 0, deg R=V,
    K=(mP Q_x-nQ P_x)/(c kappa)-y,
    c=H/D>0, d=deg_x K>=1,
    R^(d+1)=gamma k_d(y)^U, gamma != 0.

The same source chart has

    X=A(t)+z t^Rt, Y=t^(-H), Rt-H=(m+n)D,
    maxdeg_t F=mD, maxdeg_t G=nD,
    maxdeg_t K(X,Y)<-H,

where F=P(X,Y), G=Q(X,Y). Here `Rt` is a chart exponent; `R(y)` is the
leading-coefficient factor. They are different objects. The input includes
the H6 rectangles and strict-successor inequalities when those are used.

These are supplied R11 interfaces, not newly proved terminal existence
statements. The power relation, not the stronger pure-right-edge assumption,
is sufficient for the descent below. Thus its algebraic proof does not omit
the exceptional sector in which R(y) is not a monomial.

Set

    s=floor(n/m),
    S={nU-1} union {(r+1)mU-1 : 0<=r<=s}.

Since gcd(m,n)=1 and m>1, sm<n and the members of S are pairwise distinct.

The leading power relation is recovered after each transformation, not
assumed invariant without proof. Indeed, for d>=1 the divergence identity
B_x-A_y=m+n and A=c(y+K) give

    [x^(d+1)]B=c k_d'(y)/(d+1).

The coefficient of x^(mU+d) in V(P)=mP is therefore zero. With
[x^(mU)]P=a R^m, this gives

    (d+1) k_d R'=U k_d' R.

Thus the rational function R^(d+1)/k_d^U has zero derivative, and is a
nonzero constant in characteristic zero. This proves precisely the power
relation needed at each positive-degree step. No fixed-Euler local
finiteness is used.

## 2. Exact legal transformations and covariance

For b0 in C and g in C[T] with deg g<=s, use the actual target automorphism

    tau(P,Q)=(P+b0, Q+g(P)).                         (2.1)

Its inverse is

    (P',Q') -> (P'-b0, Q'-g(P'-b0)).                 (2.2)

Both are polynomial and have Jacobian one. In particular no rational or
formal change of the source plane has been substituted for a legal map.

**Theorem 2.1 (complete key covariance).** With the SAME c,m,n,kappa,

    K'-K = [m b0 Q_x + L_b0(g)(P) P_x]/(c kappa),   (2.3)
    L_b0(g)(T)=m(T+b0)g'(T)-n g(T).

**Proof.** Substitute (2.1) in the definition of K. Since
Q'_x=Q_x+g'(P)P_x and P'_x=P_x, expansion and collection give (2.3).
Also

    J(P+b0,Q+g(P))=J(P,Q)+g'(P)J(P,P)=kappa.

This is equality of complete polynomials, not of selected rows. QED.

The matrix of L_b0 on C[T]_{<=s} is triangular. Explicitly, if
h=sum h_i T^i and g=sum g_i T^i, then

    h_i=(mi-n)g_i+m b0(i+1)g_(i+1), g_(s+1)=0.      (2.4)

All diagonal entries mi-n are nonzero. Thus L_b0 is invertible; its inverse
is the descending recursion

    g_i=[h_i-m b0(i+1)g_(i+1)]/(mi-n).               (2.5)

Consequently the set of ALL attainable key corrections is exactly

    B = (1/(c kappa)) span_C{Q_x, P_x, P P_x, ..., P^s P_x}.  (2.6)

Indeed, to realize (lambda Q_x+h(P)P_x)/(c kappa), take b0=lambda/m and
solve L_b0 g=h using (2.5). The Q_x coefficient and the other coefficients
are independently attainable despite the apparent coupling in (2.3).

### Preservation of the terminal and source data

The leading x coefficients and the support rectangles are unchanged: every
P^r added to Q has x and y degrees at most rmU,rmV, strictly below nU,nV.
Its strict-successor weight is at most rm(V-U)<n(V-U). Constants do not
alter either strict leading row. The chart and its ramification marking do
not change.

At either endpoint the full substituted pair is exactly

    F'=F+b0, G'=G+g(F).                             (2.7)

One retains all terms of these finite polynomial expressions. Their chart
Jacobian equals that of F,G identically. Every other labelled source
expression is transported using (2.2), not discarded or projected. Any root
or moment data derived from the pair must be recomputed from (2.7); this is
NOT a claim that their old numerical coefficients stay unchanged.

The highest radial degrees remain mD,nD, since rmD<nD for r<=s. Furthermore

    maxdeg_t Q_x(X,Y) <= nD-Rt = -mD-H,
    maxdeg_t [P^r P_x](X,Y)
        <= (r+1)mD-Rt = (rm-n)D-H < -H.              (2.8)

Thus every correction in (2.6) is strictly below the marked y row. The new
key satisfies the same strict radial inequality. This explicitly proves
preservation of the terminal-key interface's chart, top degrees, and full
Jacobian equations. A canonical registry that requires fixed, rather than
transported, auxiliary coefficient normalizations still needs the associated
renormalization recorded; that is not supplied by deleting such marks.

Covariance (2.3), the inverse substitution (2.2), and the recursion (2.5)
are identities over coefficient algebras, including nonreduced ones, whenever
the displayed scalar denominators are units. The leading-coefficient
cancellation theorem below is stated over C. It is not an all-strata H10
saturation theorem.

## 3. A strict, genuinely dynamic key descent

**Theorem 3.1 (resonant next-step producer).** If the current terminal key
degree d belongs to S, an automorphism (2.1) strictly lowers deg_x K.
It changes the Euler field; it is not a polynomial iteration of a fixed V.

**Proof, P-derivative pivot.** Suppose

    d=(r+1)mU-1, 0<=r<=s.

The power relation in section 1 implies

    k_d=eta R^(m(r+1)), eta !=0.                    (3.1)

To justify the scalar, the U-th power of
k_d/R^(m(r+1)) is a nonzero constant. An element of C(y) algebraic over C is
constant; alternatively take every prime valuation and then the degree.
The leading coefficient of P^r P_x is

    mU a^(r+1) R^(m(r+1)).                          (3.2)

Take b0=0 and g(T)=lambda T^r, where

    lambda= -c kappa eta / [(mr-n)mU a^(r+1)].       (3.3)

The denominator is nonzero. Equations (2.3), (3.1), and (3.2) cancel the
ENTIRE leading x coefficient, so deg_x K'<d. No higher x term is added.

**Proof, Q-derivative pivot.** If d=nU-1, the same power relation gives
k_d=eta R^n. Take g=0 and

    b0= -c kappa eta / [m nU b].                    (3.4)

Then (2.3) cancels k_d x^d, since [x^(nU-1)]Q_x=nU b R^n. Again the
x degree strictly decreases. The two cases exhaust S. QED.

This argument uses the whole leading polynomial R(y), including all of its
roots and multiplicities. It does not impose a pure-right-edge condition.

**Lemma 3.2 (the degree-zero base case is impossible).** Suppose only that
J(P,Q)=kappa!=0, m,n,c>0, and the radial chart and strict key order from
section 1 hold. Then K cannot belong to C[y], including the case K=0.
This is proved directly, not assumed from the terminal d>=1 requirement.

**Proof.** If K=K(y), substituting y=t^(-H) shows that its constant and
linear coefficients vanish: strict maximal t degree below -H means
K is divisible by y^2. Put L=m+n and A=c(y+K). The full Keller identity
implies

    V=B*d_x-A*d_y, V(P)=mP, V(Q)=nQ, B_x-A_y=L.

Since A is independent of x,

    B=[L+c(1+K'(y))]x+b(y).

At y=0 this is (L+c)x+b(0). Thus at
p0=(-b(0)/(L+c),0), the vector field V vanishes. Its derivative matrix is
upper triangular there, with diagonal entries L+c and -c, because
K'(0)=0. On the other hand V(P)=mP and V(Q)=nQ force P(p0)=Q(p0)=0.
Differentiating V(P,Q)=diag(m,n)(P,Q) at p0 gives

    D(P,Q)(p0) DV(p0)=diag(m,n) D(P,Q)(p0).

The first matrix is invertible by the Keller equation. Therefore DV(p0)
is similar to diag(m,n), which has no eigenvalue -c when m,n,c>0.
This contradicts the displayed upper-triangular matrix. QED.

**Corollary 3.3 (termination at the exact scope).** Repeatedly apply Theorem
3.1 whenever the current top degree is in S. Since it strictly lowers the
nonnegative integer x degree, the procedure terminates after at most the
initial d steps. Each step preserves the full polynomial Keller equation
and the strict radial key order. Lemma 3.2 excludes a final key of degree
<=0 or a zero key. Consequently every hypothetical state in this interface
has a representative with

    d>=1 and d notin S.                             (3.5)

A trajectory with resonant degree at every positive-degree step is therefore
impossible. The alternative (3.5), however, is not excluded. The argument
preserves the explicitly stated interface; it does not manufacture a
renormalization of any additional frozen auxiliary coefficient conditions.

For the prepared arithmetic U=alpha dT,V=beta dT and d=alpha ell-1, each
step decreases ell by at least one. The R11 upper bound
ell<=(m+n)dT-1 therefore supplies another finite bound. This is a proved
finite reduction with a proved impossible degree-zero base case, not a
proof that every trajectory must reach that base case.

## 4. The nonresonant obstruction is exact, not a failure of the chosen order

**Theorem 4.1 (orbit-minimality at a nonresonant top degree).** If d notin S,
NO lower-weight target automorphism (2.1) lowers deg_x K. This includes
arbitrary compositions, even compositions with temporary degree increases.

**Proof.** The basis polynomials in (2.6) have the distinct x degrees

    nU-1, mU-1, 2mU-1, ..., (s+1)mU-1.

Every nonzero scalar linear combination therefore has degree in S: its
highest-degree summand cannot cancel with any other basis element. Lowering
a polynomial of degree d would require a correction of degree exactly d.
There is none when d notin S. Compositions of (2.1) again have form (2.1),
so this argument already includes every finite word. QED.

More generally, every target polynomial automorphism filtered for the weights
m,n ON THE TARGET RING C[p,q], with the indicated nonzero top terms, has the form

    P' = a0 P+b0, Q'=b1 Q+g(P), a0 b1!=0, deg g<=s.  (4.1)

This follows just by enumerating target monomials of weights <=m and <=n.
This is not a classification of all target maps whose high-weight terms might
cancel only AFTER substituting a particular P,Q. Pure scalings of P,Q leave K
unchanged. Dividing out these scalings reduces
(4.1) to (2.1), so Theorem 4.1 covers the whole group (4.1).

In ell notation the eliminable top degrees are exactly

    ell in {n dT} union {(r+1)m dT : 0<=r<=floor(n/m)}. (4.2)

Nothing in the known equality d=alpha ell-1 forces (4.2).

## 5. Arithmetic control for the surviving locus

The integers

    m=2,n=3,U=6,V=9,dT=3,alpha=2,beta=3,
    ell=2,d=3,deg_y k_d=6,D=1,H=11,Rt=16

satisfy the listed leading arithmetic, including

    Rt-H=5D,
    U Rt-H V=-3<=D,
    d Rt-H*6=-18<-H,
    ell<=14,
    (deg_y k_d)-d=3 <= (m+n)(V-U)=15.

But S={11,17,23}, so d=3 is nonresonant. This is an ARITHMETIC control only:
no complete polynomial Keller source with these data is constructed or
asserted. It proves that those numerical inequalities alone cannot force
entry into the proven resonance producer.

## 6. Exact remaining A-DESC gap

The missing universal step is now narrower:

> Starting from a nonresonant terminal state, either exclude it using the
> complete source equations, or give an actual marked transformation outside
> the group (4.1) (and outside the fixed-source-divisor stabilizer discussed
> in note 03), with a proved decreasing invariant and complete re-entry into
> the admissible terminal interface.

Neither Theorem 3.1 nor its termination corollary proves that step. A new
well-founded invariant for an enlarged transition system, and its universal
next-step producer, have not been constructed here. Universal A-DESC, H9,
H10, and unrestricted JC2 remain OPEN.

## Source provenance

- R11 core `01-global-lie-algebra.md`, especially sections 2 and 4--6.
- R11 core `02-key-polynomial-differential-system.md`, sections 1--5.
- R11 Astra-B `01-global-lie-key-and-iteration-obstruction.md`, sections 2--4.
- `docs/r11-integration-20260916.md` and `docs/proof-graph.yaml` at the base SHA.

All paths have prefix `research/general-pq-carry-20260911/r11/` and the
corresponding `gordian-knot-universal-{core,astra-b}/` provenance directory.
