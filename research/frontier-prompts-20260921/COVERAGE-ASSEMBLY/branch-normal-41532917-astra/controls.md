# Exact controls and a rigid nonordinary multibranch calibration

21 September 2026. Author-written proofs and checkers; independent review
pending. These are targets, local covers and finite actions, NOT polynomial
Keller counterexamples. `proof.md` gives the universal source deductions.

## 1. A whole family in the newly excluded target class

Let a,b in C satisfy a*b*(a-1)*(b-1)*(a-b) != 0 and

    R(a,b)=15a^2 b-20a^2-16ab^2+22ab+8a-9b != 0.

Set p=t^2(t-1)(t-a), q=t^3(t-1)(t-b). Their degrees are 4 and 5. The
parameter is integral over C[p], and the field degree [C(t):C(p,q)] divides
both 4 and 5, so this is a finite birational normalization of the image.
The derivatives are

    p'=t[4t^2-3(a+1)t+2a],
    q'=t^2[5t^2-4(b+1)t+3b].

The resultant of the bracketed quadratics is exactly R(a,b). Hence their
only common critical parameter is t=0. This parameter is intrinsically
singular, with coordinate orders 2 and 3. Since gcd(p,q)=t^2(t-1), its image
(0,0) also contains the smooth branch t=1 and no other normalization point.
Every other finite analytic branch is smooth. Their contacts need not be
classified to apply Theorem 4: ALL of these curves are excluded as complete
irreducible nonproper divisors of a plane Keller map of degree >1. This is
an all-parameter algebraic open family, not a bounded enumeration.

## 2. Exact rigid-R1 member a=2, b=3

Here

    p=t^4-3t^3+2t^2,
    q=t^5-4t^4+3t^3,
    R(2,3)=-67.

At t=1 the derivatives are (-1,-2), so the smooth branch has tangent y=2x.
At t=0 the cusp has tangent y=0. The cusp and smooth branch have intersection
multiplicity 2: a local equation of the smooth branch has linear term y-2x,
whose cusp pullback has leading term -4t^2. The cusp is an A2 branch. For
example, put u=t sqrt(p/(2t^2)); then p=2u^2. Subtract the even part of q
and divide its remaining unit in u^2 to get u^3. Its complete local algebra
is C[[u^2,u^3]], of normalization colength 1.

The elementary exact sequence for a reduced union of two branches is

    0 -> O_(union) -> O_cusp direct_sum O_smooth
      -> C[[x,y]]/(I_cusp+I_smooth) -> 0.

It shows normalization colength 1+0+2=3 at the origin. This is an ANALYTIC
delta calculation, unrelated to the source-sheet Delta of `proof.md`.

### 2.1 Exact exhaustion of the other finite singularities

Put z=t+u,w=t*u for a pair of distinct normalization parameters. Dividing
p(t)-p(u) and q(t)-q(u) by t-u gives respectively

    f=z^3-3z^2+2z+(3-2z)w,
    g=z^4-4z^3+3z^2+(-3z^2+8z-3)w+w^2.

At z=3/2 the first equation is -3/8, so no solution is lost by setting

    w=z(z-1)(z-2)/(2z-3).

Substitution in the second gives the exact certificate

    (2z-3)^2 g = -z(z-1)^2 H(z),
    H(z)=z^3-7z^2+20z-18.

The root z=0 gives only t=u=0, not another branch. The root z=1 gives
{t,u}={0,1}, the origin pair. H has three distinct roots, none 0,1,3/2;
gcd(H,numerator(z^2-4w))=1, so each gives two different parameters. Their
six parameters are the zeros of

    C(t)=t^6-7t^5+16t^4-14t^3+8t^2+12t-48.

Indeed Res_z(H,(2z-3)(t^2-zt)+z(z-1)(z-2))=3C(t). This polynomial is
squarefree, with C(0)=-48,C(1)=-32. Thus the three pairs share no parameter.
They give three distinct double-image points: a higher common-image point
would supply additional pairs or repeated partners already excluded by the
complete equations f=g=0.

For the transversality certificate the divided tangent determinant is

    [p'(t)q'(u)-q'(t)p'(u)]/(t-u)
       =-w[20w^2-45wz+88w+20z^2-64z+36].

Its numerator after substituting w(z) is coprime to H. Every one of these
three double points is therefore an ordinary transverse node. The common
derivative gcd is t, already handled at the origin. This proves exhaustion
of ALL finite singularities for the displayed curve.

### 2.2 The literal canonical conductor-direction space

In the normalization at the origin take jets modulo t^4 at parameter 0 and
modulo v^2 at parameter 1, where v=t-1. This six-dimensional jet space has
coordinates (coefficients of 1,t,t^2,t^3 at 0; value,derivative at 1).
The image of the completed local algebra is the three-dimensional span of

    1 : (1,0,0,0;1,0),
    p : (0,0,2,-3;0,-1),
    q : (0,0,0,3;0,-2).

Products of two of p,q vanish in this quotient. The full local algebra is
contained in the inverse image of this span. That inverse image has
normalization colength 6-3=3, equal to the actual colength proved above.
Consequently they are EQUAL as complete local subrings of the normalization,
not merely matching finite jets with an unproved finite-determinacy bound.
This also proves that the jet kernel is contained in the local algebra.

For m=c0+c1 t+c2 t^2+c3 t^3+c4 t^4 the complete-local membership conditions
are exactly

    c1=0,
    c1+c2+c3+c4=0,
    6c1+21c2+22c3+24c4=0.

Their solutions are m=c0+c4 p. The other three singularities are ordinary
nodes and are not imposed in the canonical nonnode conductor space. Hence

    L0 = span_C(1,p) = C[p] intersect C[t]_(degree<=4).

This is the FULL canonical rigid-R1 condition for (r,s)=(4,5). Its bad point
is genuinely multibranch, so the node-plus-unibranch theorem C284 cannot be
applied to it. Theorem 4 of this packet excludes it directly.

The displayed zero projection fibres are not collapsed: p(2)=0 but q(2)=-8;
q(3)=0 but p(3)=18. This is only a control of these particular fibres. No
claim that all other fibres or coordinate-transformed projections lack a
previously known obstruction is needed or made.

## 3. Local analytic realization of a nonzero branch defect

The finite cubic map (a,t)->(x,y)=(a,t^3+at) has Jacobian a+3t^2. Remove
its critical prime a+3t^2=0. Its branch curve is 4x^3+27y^2=0, since

    disc_T(T^3+xT-y)=-4x^3-27y^2,
    4a^3+27(t^3+at)^2=(a+3t^2)^2(4a+3t^2).

The remaining prime over the cusp is generically retained. At the cusp
origin there is one size-three local orbit, with one retained branch-test
sheet but no retained point above the origin: e_cusp=2, r=Delta=1. The
branch-normal image is S3. The source open is isomorphic to C* times C,
not the whole affine plane, and has Euler characteristic zero. Thus it
satisfies the local phenomenon but NOT the plane-source Euler premise.

For a multibranch local control take its disjoint union with the double
cover (u,v)->(u^2,v), remove u=0, and an identity cover. The total local
sheet degree is six. Label the cubic orbit {0,1,2}, the double orbit {3,4}
and the retained identity sheet {5}. One cusp meridian is (01), its local
normal closure is S3 on {0,1,2}; the smooth-branch normal image is <(34)>.
The retained branch tests are

    R_cusp={2,3,4,5},   R_line={0,1,2,5},   A_origin={5}.

The two branch-normal losses are 1 and 0, summing to Delta=1. Substituting
the entire local group for each branch-normal subgroup gives losses 3+3,
NOT 1. This exact control detects the false extension of our formula to
full local groups. A disconnected union of local analytic models is not an
actual global Keller source and is not presented as one.

## 4. Negative controls and execution record

`check_coverage.py` implements the polynomial identities, Sylvester
resultant, collision exhaustion, tangent gcds, complete-local jet matrix,
finite permutation normal closures, set budgets and coordinate transport.
The mathematical proofs above and in `proof.md` justify what is being
checked; a checksum or finite run is not universal source coverage.

Commands actually run, with Python 3.13.5 and SymPy 1.14.0:

    python check_coverage.py > checks.json
    python check_coverage.py --mutate full-local > mutation-full-local.log 2>&1
    python check_coverage.py --mutate resultant > mutation-resultant.log 2>&1
    python -m py_compile check_coverage.py

The final positive run exits 0. Both named mutation runs exit 1. The
positive run also rejects: fixed=retained for a missing singleton;
independent conjugation preserving generation (S3 order 6 becomes order 2);
identifying two intrinsic-node retained branch sets; dropping the smooth
branch in the conductor test; and admitting a nonbirational constant-
coordinate endpoint. A preliminary extension run failed because an exact
polynomial equality was compared in factored versus expanded syntax;
the final checker expands the difference to zero. This was a checker
representation repair, not a failed mathematical resultant identity.

Finite controls: 66,792 set configurations, including 5,482 with positive
capacity; 6,720 external-defect integer instances; three lawful degree-
descent examples; four separate polynomial inverse identities on a known
triangular-composition automorphism. These do not enumerate all sources.

The checker and receipt are author-written. No fresh independent reviewer,
repository gate, proof-context helper, Lean formalization or whole-repository
test was run in this connector-only repository session. Git writes are
remote API commits, not a claimed local checkout git push.
