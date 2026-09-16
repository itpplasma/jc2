# Collinear marked fibres force genuinely repeated critical geometry

16 September 2026. AUTHOR-PROOF; independent review pending. This is a
refinement of the marked ramification theorem, not unrestricted JC2.

## 1. Two elementary geometric lemmas for polynomials

Let D be a nonconstant complex polynomial with every finite critical
value in {+1,-1}. Call a simple root of D^2-1 a leaf. There are always
at least two leaves: if N=deg D and s is the number of distinct roots of
D', their number is N+1-s>=2.

### Lemma CL: if ALL leaves are collinear, D is affine-Chebyshev

After an affine change, let the line be the real axis. Suppose that a
root of D^2-1 lies above this axis. Choose z0 of maximal imaginary part
M>0 among ALL roots of D^2-1. It is not a leaf, so D'(z0)=0. Write
sigma=D(z0), sigma in {+1,-1}. The polynomial Q=D+sigma does not vanish
at z0. Factoring it into roots beta with positive multiplicities nu_beta,

    0=Q'(z0)/Q(z0)=sum_beta nu_beta/(z0-beta).

Its imaginary part is

    -sum_beta nu_beta*(M-Im(beta))/|z0-beta|^2=0.

All summands are nonpositive. Thus every root of Q has imaginary part M.
Every such root beta is nonreal and therefore not a leaf; hence D'(beta)=0.
Apply exactly the same identity at beta to the opposite polynomial
D-sigma, which is nonzero there. It forces all its roots to have imaginary
part M too. This puts EVERY root of D^2-1 at height M, contradicting the
existence of leaves on the real axis. Using a minimum rules out roots
below the axis. All roots of D^2-1 are therefore real.

Now let alpha be any critical point, of value sigma. Again Q=D+sigma
is nonzero at alpha, and all roots beta of Q are real. The derivative of
its logarithmic derivative is

    (Q'/Q)'(alpha)=-sum_beta nu_beta/(alpha-beta)^2 < 0.

Since Q'(alpha)=0, this implies Q''(alpha)!=0. Thus every root of D' is
simple. The leaf count is exactly two. The polynomial identity and ODE
in note 01, section 6, then give D=+/-T_N after affine change of variable.
This proof requires neither an external convex-hull theorem nor a claim
that D originally had real coefficients.

IMPORTANT SCOPE: the hypothesis is that ALL leaves are collinear. The
argument does not assert that an arbitrary three leaves cannot be collinear
when additional leaves occur away from their line.

### Lemma OC: one critical point puts every leaf on one circle

If D' has only one distinct root beta, integration gives

    D(w)=a(w-beta)^N+sigma, a!=0, N>=2, sigma in {+1,-1}.

The leaves are exactly the N roots of

    (w-beta)^N=-2sigma/a.

They lie on a circle of nonzero radius centered at beta. A straight line
meets this circle in at most two points. In particular three DISTINCT
collinear marked leaves exclude this case for every degree N.

## 2. Consequences for the newly constructed cubic producer

Consider

    B=C[q,w,r]/(q^2r-w(w^2+4/9)).

The three roots 0,2i/3,-2i/3 of T are collinear. If an actual bracket-one
pair has maximal weights (2,3), note 01 produces D'=-4kappa R and marks
ALL three roots of T as leaves of D. Put

    h=sum_(R(alpha)=0)(ord_alpha R-1),
    s=number of distinct roots of R.

Note 01 gives h>=1 and exactly h+2 leaves. If h=1, those leaves are
exactly the three collinear marks, contradicting Lemma CL. Therefore

    h>=2.                                                (1)

Lemma OC also gives s>=2. Consequently

    deg R=h+s>=4.                                       (2)

More precisely, every surviving pair has at least two distinct critical
points of D and at least two excess multiplicities distributed among them.
This excludes not only finitely many polynomial degrees but the entire
one-excess and single-critical-point mechanisms in all degrees.

The all-Hamiltonian descent theorem at boundary branch
22d4f70d076d5e85e0618c957a982adfb118cffd applies: any plane polynomial mate
of a pulled-back first coordinate descends to B. Thus allowing a mate
outside the three-generator subalgebra does not evade these restrictions.
The maximal-weight-(2,3) hypothesis remains explicit.

The same conclusion (1) holds for any square-free cubic T whose three
roots are collinear, and s>=2 holds whenever T has three collinear roots.

## 3. Controls and exact limits of the conclusion

The collinearity hypothesis is material. D=2w^3(4-3w)-1 has excess h=1
and three leaves 4/3,(-1+i sqrt(2))/3,(-1-i sqrt(2))/3. These are NOT
collinear. It saturates the count for a different cubic T.

The single-critical-point controls D=2w^N-1 have N leaves on the unit
circle and h=N-2, arbitrarily large. Thus h>=2 alone does not imply s>=2;
the actual collinear marked triple is used in Lemma OC.

Even a correct theorem eliminating all (2,3) pairs here would not imply
unrestricted JC2 without a legal reduction from arbitrary plane Keller
pairs. No such reduction or finite negative-tail termination is supplied.
The precise remaining sector is h>=2, s>=2, with arbitrary finite
D_j,E_j satisfying the full bracket and all T-divisibility conditions.

## 4. Exact replay

verify_collinear.py checks the polynomial/logarithmic identities, the
explicit noncollinear quartic control, the circle family for arbitrary
symbolic radius and exponent calibrations, and the exact cubic marked
roots. The unbounded conclusions use the displayed proofs, not the finite
calibration range.
