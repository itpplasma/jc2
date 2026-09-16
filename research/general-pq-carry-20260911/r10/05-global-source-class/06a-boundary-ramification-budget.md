# A second global invariant: finite-value boundary ramification

Decision: INVENT A NEW PATH after the unmarked cohomology falsifiers.
Status: AUTHOR PROOF of the conditional bridge and exact budget. No claim
that the H6 marks universally make this budget vanish.

## 1. Complete-place ramification identity

Let X be a smooth geometrically connected projective curve over an
algebraically closed characteristic-zero field. Let C=X\S be affine and
let q be a nonconstant regular function on C whose differential is nowhere
zero on C. Set

    d = degree(q:X -> P^1),
    S_pole = {s in S : q has a pole at s}, r=|S_pole|,
    S_fin = S\S_pole,
    B_fin(q) = sum_(s in S_fin) (e_s(q)-1).

Every finite-value boundary point is included, not just ramified ones.
At such a point e_s is the order of q-q(s). At a pole it is the pole order.
Then the exact global identity is

    B_fin(q) = 2g(X)-2+d+r.                              (1)

Proof. At an affine point dq has order zero by hypothesis. At a finite-value
boundary point it has order e_s-1. At a pole its order is -e_s-1.
All poles of q lie in S, and their orders sum to d. Taking degrees in the
canonical divisor div(dq) gives

    2g-2 = B_fin(q)-d-r.

This proves (1). Equivalently it is Riemann-Hurwitz with every ramification
place assigned to its correct boundary type. QED.

In particular B_fin is nonnegative, and

    B_fin=0 implies g=0, d=1, r=1.                      (2)

Indeed 2g-2+d+r=0 with g>=0 and positive integers d,r forces that triple.
For a genuinely higher-degree q-cover, one necessarily has

    B_fin >= d-1 > 0.                                  (3)

The invariant is a sum of local orders, not a residue trace which could
annihilate a deck character. It records a precise global burden which the
finite-value infinity places must carry.

IMPORTANT: finite-value UNRAMIFIED boundary points may still exist when
B_fin=0. Thus (2) does not say C=A^1. It says q has degree one on X.
Suppressing these unramified missing points would be an incorrect step.

## 2. Application to the Keller generic fibre

For an actual Keller pair, dq=dQ=kappa eta is nowhere zero on its affine
P-generic fibre. Apply (1) on a geometrically connected component after
field extension. To deduce birationality of the PLANE map from d=1 one
must also control the generic fibre's constant field/components. In
particular, if the P-generic fibre is geometrically connected and
B_fin(Q)=0, then

    [C(x,y):C(P,Q)]=1.                                  (4)

The geometrically-connected/constant-field assertion is an explicit input
here; this note does not silently derive it from a single local H6 chart.
Without it, d=1 on one geometric component need not be total degree one.

A possible universal route now has a concrete target: identify all
finite-value boundary ramification places with the exact H9 contacts and
prove B_fin=0. That would be a replacement for local contact elimination,
not a consequence of the identity (1). The current lane does not provide
that all-place identification or vanishing proof.

## 3. Elementary birational Keller theorem, including polynomial descent

Let B=C[x,y] and suppose J(P,Q)=kappa!=0 and
C(x,y)=C(P,Q). Then B=C[P,Q]. Here is a direct proof which does not invoke
an unverified open-immersion or automatic-denominator-removal theorem.

First observe that coprime polynomials a(U,V), b(U,V) pull back to coprime
polynomials a(P,Q), b(P,Q). If an irreducible c(x,y) divided both, the image
of the irreducible curve c=0 would lie in the finite algebraic set a=b=0.
The image is therefore a single point (u0,v0), so c divides both P-u0 and
Q-v0. Write P-u0=cA and Q-v0=cB1. Modulo c their gradients are proportional
to grad c, and therefore c divides J(P,Q), contradicting kappa!=0.
The common zero set a=b=0 is finite because the two plane polynomials have
no common irreducible factor. Empty common zero set is harmless.

Now write x=a(P,Q)/b(P,Q) in coprime form in C(U,V). If b were nonconstant,
b(P,Q) would be a nonconstant polynomial, by algebraic independence of P,Q.
It divides a(P,Q), contradicting the coprime-pullback assertion. Thus b is
constant and x belongs to C[P,Q]. The same argument applies to y. QED.

For completeness, algebraic independence of P,Q follows from kappa!=0:
in characteristic zero a nontrivial minimal algebraic relation would have
nonzero differential and force dP wedge dQ=0.

## 4. All four inverse identities

Choose g1,g2 in C[U,V] with

    g1(P,Q)=x, g2(P,Q)=y.

These two identities are proved by the polynomial descent above. They imply

    (P(g1,g2)-U)(P,Q)=0,
    (Q(g1,g2)-V)(P,Q)=0.

Injectivity of substitution C[U,V] -> C[x,y] gives the other two:

    P(g1,g2)=U, Q(g1,g2)=V.

Thus the exact boundary vanishing plus the stated constant-field input
would yield all four terminal identities, not merely a rational inverse.
Neither missing hypothesis is claimed as a result of this note.

## 5. Relation to the invariant developed in file 05

The saturated marked source class tests existence of a permitted primitive
in the literal plane coefficient image. The invariant B_fin tests where
a globally exact primitive of nontrivial degree must ramify at infinity.
They are complementary: a nonzero primitive class excludes completion,
whereas a hypothetical completion of higher degree must pay the positive
budget (3). An H9 contact-to-boundary theorem could link them without
pretending that ordinary [dQ] is nonzero.

The canonical-degree and ramification facts were checked in the primary
Stacks Project text, tags 0B5B and 0C1B. The coprime-pullback and inverse
arguments are written out here. No claim of novelty for birational Keller
invertibility is made; it is included to close the conditional descent gap.
