# H10: no rational two-variable source-preserving monomialization

**AUTHOR PROOF; independent review pending. Full H10 A/B remains OPEN.**
GPT-6 Astra Pro, 15 September 2026.
Branch: worker/r7-h10-endpoint-finite-systems-gpt-6-astra-pro-20260915.
Parent checkpoint: 6503b86270347529e7d483a354dd588629e522da.
Main inspected: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
Only new worker files. The controller retains integration ownership.

## Working packet

TERMINAL CLAIM: the full common-coefficient R6 system (18) is empty on
A and B, with both full faces, both windows, all negative modes, exact
plane descent, the same H,c and c*kappa != 0.
NEW QUESTION DECIDED: can the previous separated rectification obstruction
be evaded by allowing BOTH new coordinates to depend rationally on BOTH
old variables? Not if the angular monomial is preserved exactly.
FIRST GAP: a full solution has not been proved to supply this exact
monomialization; equality of initial forms is not equality of functions.
FALSIFIER: rational eta(z,T),tau(z,T) satisfying both equations (2), or
an exceptional finite fiber missing from Lemma 1.
FORBIDDEN: turn an obstruction to a normalization into full H10 emptiness;
replace a first integral by a complex constant rather than a function of S;
use genus of a generic fiber to assert nonrationality of a whole surface.
CHECK: check_r7_h10_nonseparated.py, derivatives from definitions, both
quadratic A labels, every finite critical value and a rational control.

The R6/H9 hypotheses and family-C review remain those read at the parent.
The active R8 H10 lane at 735319c concerns contact discriminants and
alternating monodromy; that result is not used or duplicated here.
The parent all-kernel-cover theorem treats phi(z),psi(z). The present
statement is about arbitrary rational functions of z AND T. The proof
keeps the entire rational first-integral function f(S).

## 1. Data, conventions and statement

All fields have characteristic zero and algebraically closed constants C.
Normalize the nonzero angular root beta to one only in this auxiliary
problem. This does not add a normalization to the original marked pair.
Let

    A: e=4, L=5, H=z(z-1)^4(z-a), 2a^2-5a+5=0;
    B: e=5, L=7, H=z(z-1)^5;  L=2e-3.

Use the corrected primitives

    R_A=z(z-1)(z-a)(z-(5-a)/3), C_A=-5(a+1)/6;
    R_B=z(z-1)(9z^2-21z+14)/9, C_B=-14/9;
    3R' - 2(H'/H)R = C != 0.                            (1)

The identities hold on both A labels. The first is checked after reduction
by the quadratic; it also rules out every collision between 0,1,a and
(5-a)/3. In the rational surface field C(z,T), put S=H(z)T^3. Brackets
mean J_(z,T), with that ordered pair of variables.

**Theorem 2.** There are no rational functions eta,tau in C(z,T) and
constant k != 0 such that

    eta^e tau^3=S,       tau {eta,tau}=k T.              (2)

Birationality is NOT assumed: the result excludes even a dominant rational
map with these two identities. There is no upper/lower T-support bound,
no separated-variable ansatz, and no restriction on poles. In particular,
allowing rational T-dependent mixing cannot provide an EXACT sourced
monomialization of the primary H5 angular function.

The capitalization EXACT is substantive. This does not rule out
eta^e tau^3=S+lower-weight terms, or an algebraic coordinate map.

## 2. Every finite fiber of the primitive map has a simple point

**Lemma 1.** On the smooth projective cubic-root curve E with function
field C(z,y), y^3=H(z), let t=R/y^2. The function t has degree L,
one pole of order L, and exactly three finite branch values. Each such
fiber consists of one point of multiplicity three and L-3 simple points.
Every other finite fiber consists of L simple points. In particular,
for EVERY scalar lambda, t+lambda has a simple zero.

Proof. H has a simple zero, so it is not a cube and E is connected.
Implicit differentiation using (1) gives

    dt = C dz/(3y^2).                                  (3)

At a root of H of multiplicity r coprime to three, the local orders of
z-z0 and y are respectively 3 and r. Hence ord(dt)=2-2r.
At each simple root this is zero. At z=1 it is -L-1, so t has exactly
one pole, of order L. These are all finite zeros/poles of dt, because
away from the roots of H its expression (3) is a nonzero unit times dz.
All constants in (1) are nonzero and no roots collide.

Since deg H=6 and H is monic, there are three distinct unramified points
above z=infinity. At each, y/z^2 tends to a different cube root of unity.
The differential dz/y^2 has order two there. Thus the ramification index
of t at each is exactly three. Since R is monic of degree four, its
values there are the three distinct cube roots of unity. There is no
other ramification away from the pole. The degree is the degree L of
its pole divisor. Thus at each of those finite branch values precisely
one point has index three, and the other L-3 points are simple. Because
L is five or seven, L-3 is positive. This proves the assertion for every
finite lambda, including zero and the three exceptional values. QED.

The proof is valid after any algebraically closed extension of the constant
field. This is needed below, where lambda depends algebraically on the
transcendental generic-fiber value s; it is not restricted to numerical
samples of lambda in C.

## 3. The rational first integral is retained in full

The generic fiber S=s has field, after extending constants to an algebraic
closure of C(s), given by T^3=s/H(z). It is geometrically integral:
at z=0 the right side has order -1, hence is not a cube in that rational
function field. A degree-three binomial which is not a cube is irreducible
when constants contain the cube roots of unity.

Consequently the relative algebraic closure of C(S) in C(z,T) is C(S).
Equivalently, the rational constants of the nonzero derivation {S,-}
are exactly C(S). One can see this directly on the generic fiber: in
characteristic zero a function with zero differential is algebraic over
the ground field, and geometric integrality permits no nontrivial algebraic
constant extension. The derivation is nonzero since {S,z}=-3HT^2.

Set

    U=R/(HT).   Then {S,U}=-C T.                        (4)

This follows by literal differentiation, not a formal series expansion.
It supplies a useful rational source pair by itself. The obstruction
below is not the existence of a rational primitive: (4) is one.

## 4. Proof of Theorem 2

Choose (p,q)=(1,-1) in A or (2,-3) in B. Then ep+3q=1. If (2) held,
the unimodular monomial parametrization would give, with v rational,

    eta=S^p v^3, tau=S^q v^(-e), v=eta^q tau^(-p).

Put W=v^(-L). Direct exterior differentiation gives

    tau d eta wedge d tau
       = S^(p+2q-1)/L * dS wedge dW.

Thus, with h=1-p-2q (h=2 in A, h=5 in B),

    {S,W}=k L S^h T.

By (4), and keeping the FULL rational first-integral kernel, it follows that

    W=f(S) - (k L/C) S^h U,  f in C(S).                 (5)

No reason exists to replace f(S) by a constant; the proof does not do so.
On the geometric generic fiber S=s choose a cube root s^(1/3) in its
constant field and put y=s^(1/3)/T. Then y^3=H and U=s^(-1/3)t. Hence

    W=f(s) - (k L/C) s^(h-1/3) t.

The coefficient of t is nonzero. Lemma 1, over this extended constant
field, says that W has a simple zero. But W=v^(-L) is an L-th power
of a rational function on this same curve, so every valuation of W
must be divisible by L. A simple zero is incompatible with L=5 or 7.
This contradiction proves Theorem 2. QED.

## 5. Controls and execution

The sharp source-sensitive control is H=z^e, eta=z, tau=T. It satisfies
both equations (2) with k=1 for either e=4 or e=5. Here R=z and C=-L,
and on the cubic curve parametrized by z=w^3,y=w^e, t=w^(-L).
The lambda=0 fiber has no simple zero. Thus a blanket monomialization
obstruction based only on source degree or coprime indices is false;
Lemma 1's actual divisor is essential. Jacobian-zero controls also fail
k!=0; (4) shows nonzero rational source alone is insufficient.

The checker runs 54 exact audits in 0.368 seconds, with a 45-second cap.
It rebuilds both plane derivatives, the unimodular inverse, source form,
particular primitive, and local orders from H's factored multiplicities.
Both A roots are kept by quotient arithmetic. The finite infinity
contact is independently checked by deg(R^3-H^2)=9. Predictions held.
No Groebner basis, independent review, or full-repository gate is claimed.

The original completion, finite-row, near-Keller and extreme-row fixtures
are not rerun: the theorem uses the two EXACT rational identities (2),
not any prefix, and claims no descent from them. Triangular automorphisms
are not excluded without (2). The Abhyankar variable-source pair does
not supply (2). No existing note, PLAN, or proof-graph entry is altered.

## First gap

The full A/B system (18) remains undecided. A full pair has only a marked
initial form S^m, S^n; it has not been shown to furnish eta,tau obeying
EXACTLY (2). Nor is such a bridge asserted necessary here. Theorem 2
closes the rational two-variable monomialization subproblem, not H10.
