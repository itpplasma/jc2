# Intrinsic time module: finite-fiber torsion is an entire principal-part module

19 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Initial read: main@23ee7f08c977b77a1483676811768c6fb691c851. This is a
mathematical packet, not a replacement dashboard. PLAN.md owns assignments.
No historical novelty is claimed for relative de Rham theory or the elementary
module arguments below. No CAS, native backend, or full repository gate was
executed for this packet; the owner assigns those tasks to Luna.

## 0. Why this packet is different from another finite matrix

The current finite pencil detects polynomial mates at its proved cutoff.
The full source obstruction has an intrinsic definition independent of that
cutoff. Its finite-value torsion is generally NOT a finite Smith module.
We calculate the whole torsion module, including arbitrarily deep principal
parts. This both connects the latest fiber-kernel formula to geometry and
prevents an incorrect identification of the finite cokernel with the full
relative de Rham module.

INPUTS: a polynomial submersion P, algebraic closedness of C(P) in C(x,y),
polynomial differential forms, exact sequences, and idempotent lifting across
nilpotent ideals. The algebraic-closedness hypothesis is explicit; the
constant-field bridge in review 109 is a separate existing input when needed.
No RNS rectangle, prefix, pole cutoff, mate, or finite-generation hypothesis
is used in Theorems 1 and 2.

## 1. Intrinsic object and relative differentials

Put B=C[x,y], R=C[z] acting by z=P, and

    delta(f)=J(P,f)=P_x f_y-P_y f_x,
    M_P=B/delta(B).

Assume (P_x,P_y)=B and K=C(P) is algebraically closed in L=C(x,y).
Then ker_B(delta)=C[P]. Indeed the constants of the nonzero K-derivation on
the one-variable function field L/K are algebraic over K, hence equal K;
and K intersect B=C[P]. For the latter assertion a denominator with root c
would give a pole along a component of P=c, since a reduced numerator in P
is nonzero at c. Every P=c is nonempty.

Choose a,b in B with a P_x+b P_y=1. In Omega^1_(B/R) put

    eta = a dy-b dx.

Then eta(delta)=1, Omega^1_(B/R)=B eta, and d_(B/R) f=delta(f) eta.
Thus M_P is exactly H^1 of the two-term algebraic relative de Rham complex
B -> Omega^1_(B/R). The identification is independent of the Bezout choice:
both forms evaluate to one on the basis delta of Der_R(B).
The distinguished time class is [1] in M_P, represented by eta.

Theorems about arbitrary differential forms or a nonzero module do not imply
that this distinguished class is nonzero.

## 2. The complete finite-value torsion theorem

Let b_c be the number of components of the smooth fiber P=c. Smooth components
are disjoint. For t=z-c and every integer k>=1:

    M_P[t^k] ~= (R/(t^k))^(b_c-1).                  (1)

The isomorphism depends on component labels; the dimension and module type do
not. In particular dim_C M_P[t^k]=k(b_c-1). Moreover

    (M_P)_(t-primary torsion)
      ~= (R[t^-1]/R)^(b_c-1),                       (2)

and the full R-torsion is the direct sum of (2) over c. The right side denotes
principal parts at c, not rational functions with arbitrary other poles.
No assertion that M_P itself is finitely generated is made.

### Proof of (1)

B is R-torsion-free. Apply the snake lemma to delta and multiplication by t^k:

    0 -> ker(delta)/t^k ker(delta)
      -> ker(delta on B/t^k B) -> M_P[t^k] -> 0.     (3)

We calculate the middle kernel, rather than assuming it is one-dimensional.
Modulo t the ring is the product of the b_c smooth irreducible curve rings.
On each such curve a regular function killed by the nowhere-zero derivation
is constant: its image in the function field has zero differential in
characteristic zero. Hence ker(delta on B/tB)=C^(b_c).

The b_c orthogonal component idempotents lift uniquely through the nilpotent
ideal (t)/(t^k) to idempotents e_(i,k) in B/t^kB. They are delta-invariant,
since delta(e)=2e delta(e) and 1-2e is invertible. The lifts are compatible as
k increases. If f is delta-invariant modulo t^k, subtract its componentwise
constant residue sum a_i e_(i,k); the remainder is divisible by t. Dividing by
t and repeating proves

    ker(delta on B/t^kB)
       = direct_sum_i (R/(t^k)) e_(i,k).

The left term of (3) is the diagonal copy R/(t^k). Quotienting gives (1).
The connecting map is explicit: a lift f with delta(f)=t^k g maps to [g].

### Proof of (2) and the transition maps

Under that connecting map the inclusion M_P[t^k] -> M_P[t^(k+1)] is induced by
f mod t^k -> t f mod t^(k+1), because delta(tf)/t^(k+1)=delta(f)/t^k.
The compatible idempotents therefore identify the transition with
multiplication by t on R/(t^k). Its direct limit is R[t^-1]/R, by sending
h mod t^k to h/t^k mod R. Primary decomposition of any element annihilated by
a polynomial then gives the full torsion statement.

### Consequences that are safe to use

All fibers irreducible implies M_P is R-torsion-free. If a rational generic-
fiber time exists in B tensor_R K, then [1] is torsion; consequently it is zero
when all fibers are irreducible, and there is an actual polynomial mate.
This is rational-to-polynomial descent, NOT proof that a mate has degree one.

Conversely, a disconnected smooth fiber produces unbounded torsion orders in
the FULL module. A finitely generated R-module cannot contain such a primary
torsion module. Thus finite-puncture counting cannot establish coherence;
this recovers and sharpens the older principal-part-ladder warning rather
than overruling it.

The geometric formula (1) is not the same object as the new finite-pencil
formula dim ker C_P(c)=b_c-1. Both see component constants, but one measures
full relative-cohomology torsion at every order and the other a finite
presentation. Keep the two connecting maps separate.

## 3. Exactly what may be identified with the native pencil

Define intrinsically

    I_intr(P)={h in C[z] : h(P) belongs to delta(B)}
             =Ann_R([1] in M_P).                    (4)

For a native pencil C_P with target e0, reconstructing its columns as actual
source polynomials gives a map on the relevant target classes. In particular

    I_native(P) subset I_intr(P).

Equality requires the precise completeness statement

    delta(q)=h(P), q in B
      ==> h e0 belongs to image_R C_P,              (5)

for EVERY h in R, not only a test for delta(q)=1. If the existing cutoff proof
supplies (5), the cyclic submodules R[e0] and R[1] are isomorphic. That does
NOT identify the entire finite cokernel with M_P. Theorem 2 gives a direct
obstruction to such a whole-module identification on reducible-fiber sources.

REVIEW TASK: inspect review 109 and the source-pencil normalization step for
(5). If it only states h=1, prove the extension using the normalized generic
time and its C[z]-coefficient transport. Do not simply assert full-cokernel
isomorphism. This is a small, precise bridge, not an unrestricted JC2 theorem.

## 4. Source-native rational-only control

Take

    P=x+x^2 y=x(1+xy),
    delta=(1+2xy) partial_y-x^2 partial_x.

This is a submersion. Its generic fiber is parametrized by x in G_m, with
y=(P-x)/x^2, so its constant field is C(P). The zero fiber has two disjoint
components x=0 and 1+xy=0; every other fiber is irreducible. Directly,

    delta(1/x)=1,
    delta(1+xy)=P.

Thus I_intr contains (z). There is no polynomial time q. Otherwise
1/x-q belongs to C(P). A rational function of P with a pole at P=0 has a pole
on BOTH zero-fiber components, whereas 1/x-q has a pole on x=0 and is regular
on 1+xy=0. Without a pole in C(P) it cannot cancel the pole on x=0 either.
Therefore I_intr=(z), but the full zero-primary torsion is R[z^-1]/R and has
elements of every torsion order. One bounded annihilator does not bound the
whole module.

This is a submersion with a rational mate, not a polynomial Keller pair.
The coordinate P=x is the positive control: delta=partial_y and M_P=0.
The source P=x^m, m>1, fails the submersion/constant-field hypotheses and must
not be fed to (1) as a purported counterexample.

## 5. A transverse-connection consequence, with a deliberate stop

Now suppose J(P,Q)=1 and define D=J(-,Q). Then

    D(P)=1, D(Q)=0, [D,delta]=0.

D induces a connection on M_P with [D,z]=1. The polynomial forms dP,dQ are a
basis of Omega^1_B, and the usual polynomial de Rham complex becomes the
Koszul complex of D and delta. Taking delta-cohomology first, with
ker(delta)=C[P], shows that D:M_P->M_P is bijective: differentiation on C[P]
is surjective, and H^1_dR(A2)=H^2_dR(A2)=0.

This does NOT force M_P=0. For alpha not in Z, the differential module
C[z,z^-1]e with D(z^n e)=(n+alpha) z^(n-1)e has bijective D and is nonzero,
torsion-free and regular singular. For rational nonintegral alpha it even has
finite local monodromy. This exact abstract control blocks claims that
acyclicity, regular singularity or finite monodromy alone close the problem.
It is not asserted to arise from a polynomial Keller pair.

A useful smaller consumer: if M_P is torsion-free and its generic differential
module has a nonzero rational horizontal section v, then a nonzero polynomial
multiple h(z)v lies in M_P; repeated application of D gives a nonzero constant
multiple of v in M_P, contradicting injectivity of D. Thus such a rational
horizontal section is forbidden. Producing one from Keller geometry remains
OPEN; do not rename this consequence as a proof of genus zero.

## 6. Luna deliverables (no duplicate generic matrix work)

IT-1 REVIEW: reconstruct the snake sequence, idempotent kernel and direct-limit
transition; check all hypotheses rather than just k=1.
IT-2 TEST: exact component-idempotent lifts for P=x+x^2y at k=1,2,3,4 and a
coordinate control. Export delta(f)=P^k g identities and transition maps.
IT-3 BRIDGE: settle (5), then add a cyclic-class regression test comparing
I_native with I_intr for polynomial, rational-only and no-rational-time cases.
IT-4 REVIEW: check the Koszul argument and the nonintegral-Kummer control; keep
that control when exploring Hodge or differential-Galois approaches.
IT-5 DISCOVER: on the torsion-free normalization, seek an AMBIENT source
constraint on [eta] or the connection beyond these identities. Do not keep
searching for vertical Smith torsion after irreducibility has been proved.

Independent review, all code/checker work and the full gate belong to Luna.
No script execution, reviewer verdict or proof-graph promotion is claimed here.

Background inspected in this run: Dimca--Saito, Algebraic Gauss-Manin Systems
and Brieskorn Modules, https://arxiv.org/html/math/9906129v2 (the distinction
between geometric Gauss-Manin information and the Brieskorn module is relevant);
Bonnet, Relative cohomology of polynomial mappings,
https://arxiv.org/abs/math/0602273 (abstract-level lead only; its conditions at
infinity must not be imported silently). These do not certify this packet's
new deductions. A complete prior-art audit of (1)--(2) remains pending.
