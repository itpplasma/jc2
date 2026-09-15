# Universal face-source exactness, including its deck character

Decision: FOLLOW THROUGH, then retain the marked primitive quotient.
Status: AUTHOR PROOF of the identities below. This rules out a specific
unmarked/character-only source-class model for all faces satisfying the
stated exact auxiliary equation. It does not exclude a marked global class
using the whole pair and all boundary places.

## 1. Exact input and late sibling provenance

The late inspection of R10-04 found

`r10/04-h10-universal-rees/03-canonical-source-block-over-the-coefficient-ring.md`,
blob f77db1a2af760406ec4801a7c09321ed7d577a1c.

It gives the native H6 auxiliary equation and independently reconstructs a
polynomial raw diagnostic of the first source. Its universal H10 remains
OPEN. We do not import its entire formal-coordinate construction. The
algebra needed for the conclusion here is proved directly below.

Let k have characteristic zero, W,a,h positive integers, and R,E in k[u],
with R!=0 and

    W R E' - a R' E = -h R.                            (1)

In the H6 face setting a=rho-h, W=rho*r0-h*s0,
R=u^r0 product_i(u^h-lambda_i)^e_i, E=u*f(u^h), and (1) is an exact
retained auxiliary-face equation. Its application is conditional only on
having that actual auxiliary equation, not on arbitrary numeric corner
labels. No polynomial-normalization PN or whole-pair descent is inferred.

## 2. Universal exactness theorem

Take the normalization of the cyclic cover

    v^W=R(u),

componentwise if it is reducible, and its smooth projective completion.
In its rational function algebra,

    d(E/v^a)=-(h/W) du/v^a.                            (2)

Proof. Differentiate v^W=R to get v'/v=R'/(W R), and use (1):

    d(E/v^a)
      =v^-a [E'-(a/W)(R'/R)E] du
      =-(h/W) v^-a du.

This proves (2) without a series expansion, degree estimate, genus
assumption, or restriction to any fixed m,n. QED.

Thus the source differential du/v^a has the explicit global meromorphic
primitive

    -(W/h) E/v^a.                                      (3)

On any affine open where the primitive is regular it is also exact in
ordinary algebraic de Rham cohomology. If the primitive has a pole forbidden
by a chosen marking, the relevant obstruction is a MARKED primitive
quotient, not a nonzero unmarked meromorphic de Rham class.

## 3. The source character does not restore nonvanishing

After adjoining the W-th roots of unity, the deck action v -> zeta*v sends
BOTH E/v^a and du/v^a to zeta^-a times themselves. Hence the exactness (2)
is already an exactness IN THE SOURCE CHARACTER. It is not an artifact of
averaging over sheets.

For a reducible cyclic cover the action may permute components. Equation
(2) remains an identity on the entire normalization and restricts to each
component; the character statement is about the total algebra with its deck
action. No assumption that every sheet lies on one component is made.

Therefore the fallback 'keep the source character' repairs trace
cancellation but cannot, by itself, make THIS particular source differential
nonexact. One must also retain the allowed pole/descent lattice of its
primitive, or choose a genuinely different global object.

## 4. First defect coefficient has the same exact primitive

For K=mn-m-n and L_*=K W+a, define

    C=-kappa R^K E.

A direct product-rule calculation gives

    W R C'-L_* R'C=h*kappa R^(K+1).                    (4)

Indeed the left side is
-kappa R^K [W R E'+(KW-L_*)R'E], and KW-L_*=-a; apply (1).
The source integration factor is exactly the cyclic power above:

    C/R^(L_*/W)=-kappa E/v^a,
    d(C/R^(L_*/W))=(h*kappa/W) du/v^a.                 (5)

Here R^(L_*/W) means R^K v^a ON THE COVER. It is not assumed rational on
the u-line. Formula (5) identifies the linear primitive and the nonlinear
first-defect diagnostic's source at their stated coefficient scope.
It does not identify a formal-coordinate diagnostic with an unmodified
raw defect row after every H9 adapter.

## 5. H5 is the same exactness mechanism

The H5 source equation

    3 H R5' - 2 H' R5 = kappa H

on v^3=H gives

    d(R5/v^2)=(kappa/3) dz/v^2,

precisely the calculation in file 02. The H5 dual discrepancy survives
because it compares that primitive with the RESTRICTED common completion
image; it is not the unmarked cohomology class of dz/v^2.

The bottom moment uses a different base projection and carries curvature,
not this class. B16 additionally retains a base square class and its even
root character. Thus this universal exactness result unifies the H5 and
native first-defect differential calculations, but does NOT falsely identify
all three calibrations with one nonzero ordinary cohomology class.

## 6. A concrete divisor check for a proposed marked replacement

At a finite root u=c of R of multiplicity r>0, let g0=gcd(W,r). On a
normalization branch, u-c has order W/g0 and v has order r/g0. Therefore

    ord(du/v^a)=(W-a*r)/g0-1.                           (6)

This follows by differentiating a uniformizer expansion in characteristic
zero. Any proposed allowed divisor for the primitive in (3) must be checked
against ALL these branches and the branches at infinity. Merely choosing
a character does not supply that divisor bound.

Equation (6) also makes clear why source-face exactness does not by itself
imply genus zero or absence of poles: multiplicities with a*r>W produce
poles. The genus-one H5 calibration is one explicit control, not an
assertion that this auxiliary cover is the actual Keller generic fibre.

## Terminal meaning

The universal class of this face-source differential is ZERO even before
tracing away its character. The stronger marked obstruction remains the
class of its explicit primitive modulo the complete permitted primitive
image, with graph/descent constraints retained. Proving that class nonzero
universally, or proving B_fin=0 via all-place H9 contact data, remains the
substantive missing step. No H9/H10 node is promoted by this theorem.
