# Global objects: ordinary cohomology versus the marked primitive quotient

Decision: INVENT A NEW PATH, retaining a primitive/descent lattice.
Status: AUTHOR PROOF of the elementary statements below. They construct the
obstruction object; they do not prove universal source nonvanishing.
Base main: 2eee20e8262c66033c8242ba76061f175d71436d.

## 1. The generic-fibre differential, with conventions fixed

Let B=C[x,y], P,Q in B, J(P,Q)=kappa in C*. Put K=C(P) and
A=B tensor_(C[P]) K. Set delta=J(P,-)=P_x partial_y-P_y partial_x.
The pair P_x,P_y generates the unit ideal, since

    P_x Q_y-P_y Q_x=kappa.

Thus C=Spec A is smooth. On the open sets where P_y or P_x is invertible,

    eta=-dx/P_y=dy/P_x

defines the SAME relative differential: P_x dx+P_y dy=0. It patches to a
regular nowhere-zero form on C, with

    df=delta(f)*eta,       dQ=kappa*eta.                  (1)

No division by an identically zero P_y is required. On a smooth affine
curve all one-forms are closed, hence

    H^1_dR(C/K)=Omega^1_(A/K)/dA,
    [eta]=0.                                             (2)

The latter is an identity for every actual Keller pair, not a contradiction.
If a construction of a different marked source class is claimed, (2) does
not disprove it; the new class must explicitly retain information which (2)
forgets.

For the projective-curve statements below, pass if necessary to a finite
field extension k/K splitting the relevant geometric component and boundary
points, and work on a smooth geometrically connected completion X/k with
C=X\S. State any subsequent descent back to K separately. No identification
of different components or of root, coefficient and Keller-sheet covers is
made.

## 2. Principal parts and the precise limitation

For an effective divisor D supported on S, define

    L(D)=H^0(X,O_X(D)),
    Prin_D=H^0(X,O_X(D)/O_X).

The sheaf sequence gives

    0 -> k -> L(D) -> Prin_D -> H^1(X,O_X)
      -> H^1(X,O_X(D)) -> 0.                             (3)

If Q has poles bounded by D, its actual principal parts lie in the image
of L(D), so their connecting class is zero. In the Serre-dual description,
for every holomorphic omega on X,

    sum_(s in S) Res_s(Q*omega)=0.                       (4)

Over a nonsplitting field insert residue-field traces. Formula (4) is the
complete-curve residue theorem, because Q*omega has no poles off S.
A prescribed local source vector can still have nonzero class if it cannot
be completed by the allowed global modes. That requires a proof about the
prescribed vector and the allowed image; it does not follow from kappa!=0.

The automorphism P=x+y^2,Q=y has kappa=1 and generic fibre A^1. For its
completion P^1, H^1(O)=0. Thus no assertion of an ordinary nonzero class
proportional to kappa can hold for every Keller pair without the nontrivial
corner restrictions. The H5 elliptic cyclic-cover control in 02 is stronger
for the source-calibration question: its relevant source form is itself
exact even when the cyclic cover has positive genus.

## 3. A more faithful global quotient

Let S also denote the reduced boundary divisor. Choose D effective on S,
and let W be a k-linear subspace of L(D), representing HOMOGENEOUS allowed
primitive variations at the specified curve-fibre level. Set

    V_D=H^0(X,Omega^1_X(D+S)),
    E(D,W)=V_D/dW,
    E(D)=V_D/dL(D).                                       (5)

For an affine allowed space q0+W, the exact source obstruction is

    obs_(D,W,q0)(beta)=[beta-dq0] in E(D,W).              (6)

It vanishes iff beta=d(q0+w) for some w in W. This statement retains the
exact primitive image, including the affine shift, rather than only a
cohomology class of beta.

### Theorem 1: marked-to-unmarked exact sequence

There is a canonical exact sequence of k-vector spaces

    0 -> L(D)/(W+k) --d--> E(D,W) -> E(D) -> 0.          (7)

Proof. The last map is the quotient by dL(D). Its kernel is dL(D)/dW.
Since the only rational functions with zero differential on the smooth
geometrically connected curve in characteristic zero are constants,
this kernel is canonically L(D)/(W+k). QED.

For a globally exact beta=dq with q in L(D), its marked obstruction lies
ENTIRELY in the left-hand term of (7). Its image in ordinary cohomology is
zero, but its primitive may fail the chosen marks. This is the precise
place where a source obstruction can survive after ordinary exactness.

### Theorem 2: bounded unmarked quotient injects into affine de Rham

The natural map

    E(D) -> H^1_dR(C/k)                                  (8)

is injective.

Proof. Suppose beta in V_D is df for f regular on C. At a boundary point s,
write f=c*t^(-e)+higher with e>0 if f has a pole. Then df has pole order
e+1, since -e*c!=0 in characteristic zero. Its allowed order is at most
D_s+1, so e<=D_s. At points off S, f has no pole by regularity. Therefore
f lies in L(D), and beta is already zero in E(D). QED.

The same pole argument proves that a rational primitive of a form regular
on C is regular on C. It does NOT prove descent to C[x,y] before generic
localization, nor membership in an arbitrary marked finite support.

Together (7)--(8) prove that an unmarked de Rham obstruction and a marked
primitive obstruction are genuinely different layers, even for exact forms.

## 4. Why fibrewise k-linear W is still insufficient for JC2

The image of finitely many original plane monomials on a generic fibre is
not permission to assign arbitrary coefficients in C(P). Replacing an
original coefficient lattice by its K-span can add denominators and
unmarked combinations. A contradiction for the larger space is useful;
existence in the larger space is not a polynomial mate.

Consequently the universal replacement must retain the integral coefficient
ring and the literal source marks. File 05 constructs that finite marked
complex, whose fibrewise geometric shadow is (5)--(7). The cohomological
terminology does not remove this arithmetic/descent obligation.

## 5. A useful exact duality fact, not a nonvanishing theorem

Every finite-dimensional coefficient functional can be represented by a
LOCAL residue pairing. For example, for U subset L(D), choose a k-rational
point p outside S (after finite extension if needed), a uniformizer t, and
N>deg D. The N-jet map U -> k[[t]]/(t^N) is injective: a nonzero f with
poles bounded by D cannot have a zero of order N>deg D.

Extend any ell in U* to the finite jet space, writing

    ell(f)=sum_(j=0)^(N-1) a_j [t^j]f.

Then

    ell(f)=Res_p(f * sum_j a_j t^(-j-1) dt).             (9)

The annihilator of an allowed image is therefore a residue-dual space.
But the test differential in (9) is generally MEROMORPHIC, not holomorphic,
and its polar/jet cost is part of the marking. Merely producing a residue
formula for a row covector is not a new global obstruction theorem.

Coordinate invariance holds after transporting the differential itself:
for t=c*s+O(s^2), the coefficient-of-t^-1-dt equals the coefficient-of-
s^-1-ds. For a ramified substitution t=s^e, pullback multiplies the residue
by e; it is not an invertible coordinate change. Character/root-cover
bookkeeping is therefore indispensable.

## 6. External fact boundary

The local derivative and quotient proofs above are written out. The
standard proper-curve duality and divisor framework is checked against
Stacks Project, Algebraic Curves, Duality (tags 0BS3/0E31) and Riemann-Roch
(tag 0B5B). The complete-curve residue reference is J. Tate, Residues of
differentials on curves (1968); the final literature ledger records the
primary text verification. No external theorem asserting JC2, genus-zero
forcing, or automatic polynomial descent is imported here.

## Downstream meaning

This file supplies definitions, a faithful exact sequence and a falsifier
of the unmarked interpretation. It does NOT supply a universal nonzero
section in the marked quotient, H9's UniversalCollapse, H10 emptiness, or
local nilpotence. Those are separate obligations, not consequences of (7).
