# Clean-room input contract: global gluing obstruction for JC2

Coordinator-authored packet. Base `origin/main` = 3bc32288.
Status of every item below is marked REVIEWED / AUTHOR / IMPORT.
Nothing here is a proof of JC2. Unrestricted JC2 is OPEN.

## 0. Terminal objective

For arbitrary P,Q in C[x,y] with J(P,Q)=kappa in C*, either prove polynomial
invertibility (and produce A,B with A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V),
or construct an explicit characteristic-zero polynomial Keller pair of degree
> 1 with a rigorous noninvertibility certificate.

## 1. The standing geometric setup (REVIEWED)

F=(P,Q):X=A2 -> A2=Spec A, A=C[P,Q], B=C[x,y], K=Frac A, L=Frac B.
S = integral closure of A in L. Then:

- S is finite over A, and S is contained in B;
- Zariski's Main Theorem identifies X with an OPEN subset of Y=Spec S;
- pi:Y -> A2 is finite; Y normal hence Cohen-Macaulay, so pi is finite FLAT;
- N=[L:K]=deg F. JC2 for this pair is equivalent to N=1.
- F has NO critical values (Keller), so the exceptional-value set equals the
  nonproper-value set D.
- D is a reduced curve, pure codimension one, possibly empty. If D is empty
  the map is finite and the usual terminal consumer applies, so assume D
  nonempty. Each irreducible component of D is polynomially parametrized:
  its normalization is A1, its smooth completion is P1 with exactly one
  missing point. In particular D has NO component isomorphic to G_m.

Divisor vocabulary, fixed for the whole run:

- MISSING primes: the height-one primes of Y not meeting X, i.e. the
  components of the boundary Y minus X. All of them lie over D.
- RETAINED primes: the closures in Y of the irreducible components of
  F^{-1}(D) inside X. These DO meet X.
- Let d be the reduced equation of D, C = sum of retained primes.

## 2. Established restrictions, with their exact boundaries

### 2.1 Retained-sheet theorem (REVIEWED, Luna 124)
Let Sigma_mb(D) be the set of points where the analytic germ of D has at
least two distinct branches. Then

    pi^{-1}(Sigma_mb(D))  is contained in  C_ret.

BOUNDARY: set-theoretic, inside Y. It does NOT say pi^{-1}(p) lies in X; a
retained divisor may meet a missing boundary divisor at a point outside X.
It says nothing at unibranch points (cusps) of D.

### 2.2 Retained ideals localize exactly (AUTHOR, packet 01)
J_k := S intersect d^k B. Then J_k = Gamma(Y, O_Y(-kC)), a rank-one
reflexive S-ideal, J_k = (J_1^k)^{**}. Keller forces multiplicity m_i=1 for
every retained prime. At every SMOOTH point q of Y, with c = product of the
local equations of the retained primes through q (empty product c=1),

    (J_k)_q = c^k S_q   for all k.

BOUNDARY: (3) is proved only at smooth q; at singular q only the symbolic
intersection formula holds, or a Q-Cartier subsequence.

### 2.3 Trace-ideal / codifferent chain (REVIEWED, Luna 126/127)
Locally at p in D write d = u f g with u an analytic unit and (f,g) an
m_p-primary pair. Then for every k >= 1,

    Tr(J_k) O  is contained in  (f^k, g^k) O,

with S^vee = { z : Tr(z S_O) in O } the codifferent. Valuative consequence,
for every centered divisorial valuation v on the local ring at a smooth q:

    v(c) >= min( v(f(P,Q)), v(g(P,Q)) ).

BOUNDARY: this is a NECESSARY local condition. It is satisfied by the
survivor models in 3.1 and 3.2 below. It does not by itself force N=1.

### 2.4 Node normal form (AUTHOR, packet 02)
At an ordinary node p of D, with target coordinates D={UV=0}, every germ
(Y,q)->(A2,p) over p is analytically isomorphic over the target to

    U=s^e, V=t     or     U=s, V=t^e,    e>=1.

Hence Y is SMOOTH over ordinary nodes, and the two meridian permutations
sigma, tau have DISJOINT supports on every local orbit: one of them is the
identity, the other is a single e-cycle.
BOUNDARY: this is a classification of compatible germs. It excludes nothing.

### 2.5 Finite cycle in the nonproper curve (AUTHOR from IMPORTs)
Imports: Chau (Ann. Polon. Math. 82 (2003)) — a nonempty exceptional-value
curve of a plane Keller map is not simply connected and has no A1 component;
Arzhantsev-Zaidenberg / Lin-Zaidenberg — a disconnected reduced plane curve
with simply connected components is equivalent to parallel lines.
Build the bipartite multigraph G_D: a vertex per component D_i, a vertex per
finite point p with b_p >= 2 branches, one edge per normalization preimage.
Then b_1(D) = sum_p (b_p - 1) - r + c = beta_1(G_D), and

    beta_1(G_D) >= 1,    i.e.   sum_p (b_p - 1) >= r - c + 1.

So D HAS a finite multibranch point and a genuine identification cycle.
BOUNDARY: existence of a cycle only. No transport statement.

### 2.6 Finite target stabilizer (AUTHOR from Blanc-Stampfli IMPORT)
Aut(A2, D) is FINITE. Equivalently there is no nonzero locally nilpotent, and
no nonzero semisimple G_m, polynomial derivation preserving the radical ideal
of D. BOUNDARY: a merely local or leading-term symmetry is not excluded; a
finite cyclic symmetry can survive.

### 2.7 Source units and divisor classes (REVIEWED framework)
B^* = C^*, Cl(B)=0. In the localization sequence for Y, the MISSING prime
classes generate Cl(S); a principal relation supported only on missing primes
restricts to a unit on X and is therefore constant.

### 2.8 Global retained-meridian filling (AUTHOR, packet 05)
U = A2 minus D, V = X minus F^{-1}(D), Gamma = pi_1(U,u0),
H = F_* pi_1(V,v0), an index-N subgroup of Gamma (the sheet STABILIZER,
not the kernel of the action and not the kernel of total linking number).
For each retained prime R_i choose a source meridian m_i in H. Then

    H / normal_closure_H { m_i : R_i retained }  =  1.                 (FILL)

Proof (classical): for a smooth connected complex surface X with reduced
divisor R, pi_1(X-R) -> pi_1(X) is onto with kernel the normal closure of the
component meridians; apply with X=A2, R=F^{-1}(D), pi_1(A2)=1.
BOUNDARY: (FILL) is NECESSARY, not sufficient. Only RETAINED meridians may be
filled; missing primes must NOT be filled. Trivial abelianization does not
prove H_fill=1. Other simply connected affine surfaces are not A2.

### 2.9 Boundary-degree screen (REVIEWED, Luna 125)
A finite reconstruction requires each boundary coordinate degree >= N-1 >= 3;
first components affine in a polynomial source coordinate are excluded at
every mate degree, as are monomial (m,m+1) cusp images.

### 2.10 The derivative chain
delta := J(P, -) is a derivation of B with delta(Q) = kappa; rescale to
delta(Q)=1. Then delta(Q^m) = m Q^{m-1}, and 1,Q,Q^2,... is a rigid chain.
"delta locally nilpotent iff JC2" is KNOWN and is NOT an acceptable output.

## 3. MANDATORY SURVIVOR CONTROLS

Any proposed theorem MUST be tested against every one of these. They are not
filenames; the mathematics is given. A theorem contradicted by any of them is
dead on arrival.

### 3.1 Cyclic node survivor
At an ordinary node the germ U=s^e, V=t with e>1 is locally legal. Then the
prime s=0 has generic ramification index e, hence is MISSING; the retained-
sheet theorem forces t=0 to be RETAINED. The two MEET at q. The retained
ideal is J_k=(t^k); the trace dual is generated by 1/(e s^{e-1}); and
t^k lies in (s^{ek}, t^k) S^vee for all k. For every centered valuation

    v(t) >= min( e v(s), v(t) )

holds automatically. THERE IS NO POSITIVE LOCAL DEFICIT HERE.
CONSEQUENCE: "a missing divisor and a retained divisor cannot meet" is FALSE.
Do not propose it, do not prove a corollary of it.

### 3.2 Separate-cyclic multibranch survivor
Semilocal configurations built from separately supported cyclic factors of
the 3.1 type pass ALL local trace-ideal, codifferent and valuative tests
simultaneously. A new theorem cannot be a repackaged local deficit test.

### 3.3 Cusp sheet-switching survivor (the sharpest control)
Consider the actual finite map of planes

    pi(u,v) = ( U=u,  V=v^3 + u v ),
    det Jac = u + 3 v^2,
    pi^*( 4U^3 + 27V^2 ) = (u + 3 v^2)^2 (4 u + 3 v^2).

E={u+3v^2=0} is the ramification curve (MISSING); C={4u+3v^2=0} is the
RETAINED companion. E and C are smooth and TANGENT at the origin with
intersection multiplicity 2. Removing E,

    X' = A2 minus E  =~  A1 x G_m,   via  e = u + 3v^2  and  v.

pi restricted to X' is etale of degree three onto its image; its nonproper
value set is the cusp 4U^3+27V^2=0. Its cusp monodromy is generated by the
transpositions (12) and (23): each fixes a sheet, NO sheet is fixed by both,
the braid relation holds, transitivity is genuine.

CONSEQUENCE: cusp sheet switching with a retained companion is LOCALLY and
even SEMI-GLOBALLY realizable. Any cusp exclusion must use something X'
FAILS. What X' actually fails: e is a NONCONSTANT UNIT on X', pi_1(X')=Z,
and the determinant is e, not a nonzero constant. This is a near-model, not
a Keller counterexample. Use it as a THEOREM GENERATOR: a correct global
mechanism must separate A2 from A1 x G_m using data both share locally.

### 3.4 Unibranch local-period barrier
For a reduced plane-curve germ with r analytic branches the link in S^3 is r
circles and H_2(S^3 minus link; C) = C^{r-1}. A unibranch cusp therefore has
NO ordinary local two-cycle. The multibranch residue-period argument of 2.3
does NOT transfer to a cusp. Do not manufacture a fictitious second branch.
The Milnor/Jacobian algebra of the cusp exists but its poles and cycles are
different objects; replacing (f,g) by (f_U,f_V) is NOT a justified bridge.

### 3.5 Proper-boundary adapter failure (already proved, do not redo)
For every missing prime E of Y, and every a in A, v_E(a) >= 0; in particular
v_E(P) >= 0 and v_E(Q) >= 0. THEOREM: there is no proper normal integral
surface Z containing the SAME X as an open subset with Z minus X supported
on a single prime E' having v_{E'} = v_E. (P would be regular at every
height-one point of Z, hence global regular by normality, hence constant by
properness — contradiction.) More generally a necessary condition for a
proper normal ONE-boundary model of the source plane is

    v(b) < 0  for EVERY nonconstant b in C[x,y],

which checking only v(x), v(y) does NOT establish. Do not re-derive this.

### 3.6 Automorphism control
Any proposed invariant must be genuinely invariant under, or transform
controllably under, nonlinear polynomial automorphisms of the SOURCE A2
(e.g. (x,y) -> (x, y + x^n), and compositions with linear maps), and under
polynomial automorphisms of the TARGET. RNS-style minimality properties are
NOT preserved by arbitrary such changes. An invariant that is really a
statement about a chosen coordinate is not an invariant.

## 4. THE LIVE CONCEPTUAL PROBLEM

Assume a hypothetical noninvertible polynomial Keller map exists (N>1).
Everything in section 3 says the LOCAL pieces are legal: legal node germs,
legal cusp sheet switching, legal missing/retained incidence, legal trace
ideals, legal valuations, and no single-boundary proper repair.

    INVENT A GENUINELY NEW GLOBAL REASON WHY LOCALLY LEGAL
    FINITE-NORMALIZER DATA CANNOT ALL BE GLUED INTO ONE
    POLYNOMIAL SOURCE A2.

The shape to aim for: ONE object Phi, computed in two independent ways, with

    global polynomial-source structure  ==>  Phi = A,
    nonproper finite-normalizer geometry with N>1  ==>  Phi = B,   A != B.

Raw ingredients you MAY use (a suggestion list, not a menu, and inventing
something outside it is better): retained/missing divisor incidence;
transport of sheet identities along the normalization of D; inertia and
global monodromy; valuations of x,y,P,Q; trace ideals and codifferent; the
distinguished native time class; canonical and ramification divisors;
finite-target boundary versus infinity boundary; source units; divisor class
data; polynomial section algebras; the filtration generated by the slice Q;
global regular functions on the finite normalization.

The destination "I_P=(1) implies nu(P)=1" is the DESTINATION, not the
discovery problem. Restating it is failure.

## 5. THREE PROMISING ARCHITECTURES (test seriously, free to reject)

### 5.1 Global sheet transport and the sheet-changing event
At ordinary nodes the surviving blocks (3.1) are RIGID: one meridian acts
trivially, the other is a single cycle with disjoint support. Follow retained
sheet identities along the normalization of D and around the cycle whose
existence 2.5 guarantees. If one retained sheet identity persists globally,
transitivity may force N=1. Hence any N>1 configuration must contain a
SHEET-CHANGING EVENT, presumably at a cusp or at infinity. Try to prove

  N>1 ==> sheet change ==> explicit global source defect ==> X != A2.

The defect must be EXPLICIT: a nonconstant unit, a nonzero boundary divisor
class, an incompatible trace ideal, a nontrivial section-algebra grading, an
impossible valuation of a global polynomial, an unavoidable monodromy-at-
infinity class, or something you invent. Control 3.3 shows the middle
phenomenon is realizable on the WRONG source; it is the theorem generator.

### 5.2 Multi-boundary balance (do not suppress infinity)
Work on a proper normal model where the boundary contains BOTH the finite-
target missing divisors E_finite AND the divisors H_infty over target
infinity. Control 3.5 kills the single-boundary version, which is exactly
why both families must appear. Construct a global defect functional

    Frak_D(F) = sum_E w_E Phi_E

from ramification, valuations, trace/codifferent data and boundary
intersection numbers, and DERIVE the weights w_E (from adjunction, a
Riemann-Hurwitz or Noether-type identity, or a residue theorem on the model)
rather than guessing them. Desired pattern: a global identity forces
Frak_D(F)=0, while N>1 forces Frak_D(F)>0.

### 5.3 Slice filtration versus boundary
delta = J(P,-), delta Q = 1, delta(Q^m) = m Q^{m-1}. Build a filtration of B
(or of S, or of the section algebra of the proper model) from ACTUAL boundary
valuations, and ask whether a nonproper polynomial source can support this
derivative chain. The wanted output is a NEW inequality or a finite-
dimensional obstruction from the interaction of the chain with the genuine
source boundary — an impossible Jordan/valuation pattern — NOT the known
equivalence with local nilpotence.

## 6. CONSTRUCTION MODE (equally important)

Attack from the other side as well. Take the strongest surviving hypothetical
global configuration and TRY TO BUILD IT, in this order:

  local normalizer blocks -> global divisor incidence -> global functions
  -> finite algebra S -> the pair P,Q.

Preserve every condition from sections 1-3 at every step. When construction
FIRST fails, isolate the exact algebraic reason, then ask whether that reason
generalizes into a theorem. This is a preferred theorem-discovery mechanism.
If a construction actually succeeds through a genuine polynomial pair, record
the exact pair. A local cover, a finite algebra, a formal jet or a rational
pair is NOT a JC2 counterexample.

## 7. HARD PROHIBITIONS FOR THIS RUN

DO NOT: browse the web; search literature or theorem names; write a
bibliography; summarize the repository; review existing proofs; do project
management; work the q=3 fixed-cell rows; raise degree caps; run broad
brute-force search as the main strategy; name a field of mathematics
("use topology / Hodge theory / tropical geometry / D-modules") without
deriving an explicit new invariant; restate I_P=(1) => nu(P)=1; assume the
desired source adapter exists; infer global realizability from local
consistency; assume properness, finite generation of an unconstructed object,
a globally retained sheet, or the absence of exceptional strata.

A literature-shaped essay is failure. A restatement of JC2 is failure. A
degree-box computation without a mechanism is failure. A clean failure that
identifies a previously invisible survivor is a useful outcome.
