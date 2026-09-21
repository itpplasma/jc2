# Fixed-passport trace grids and one generic affine coordinate

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; independent review pending.
Initial source: 508ecdc1890b4da6847854675929686251cc6aab.
Incoming mathematical work reconciled through fd04bc199b29ab98a5b04610fd1f6a22fa6af2d2.
Unrestricted trace regularity and JC2 are NOT proved here.

## 1. Delta, credit and exact source

The concurrent AP packet
`../AP-b3f992b0-astra/01-resonant-trace-packets.md`
(blob a9a433e9eb97250096bfc07ff148096584b82da3 at the refresh) already proves the slope-adaptive resonant trace theorem with arbitrary residue extensions and tied dominant factors. Its author is credited for that result; it is not claimed as a new theorem of this packet. AP's next task is legal simple-pole coordinate reduction and is not duplicated here.

This continuation extracts two different refinements: a fixed list of exponents depending ONLY on the generic ramification/residue passport, and replacement of the two original coordinate tests by one generic linear coordinate. It gives a complete proof of these refinements. They are conditional inversion tests, not source-forcing theorems. The earlier dense 2(mu-1) Newton detector is already in the 19 September native-fiber-trace packet and is not new.

Use one actual polynomial Keller pair F=(P,Q), R=C[U,V] subset B=C[x,y], K=Frac(R), L=Frac(B), mu=[L:K], and S the integral closure of R in L. Its finite normalizer Y=Spec(S) contains the original X=Spec(B) as an open subset. Retain every missing prime M_j and its actual image component C_i. At a generic C_i let a_j be the normal ramification index and f_j the residue degree of each missing prime over C_i. Set

    e_i=sum_j a_j f_j,
    J_i=sum_j(a_j-1) f_j,
    c_i=e_i-J_i=sum_j f_j,
    A_i=lcm{a_j : M_j maps to C_i}.

Missing unramified primes have a_j=1 and contribute to c_i. These integers come from the actual generic finite algebra; they are not coordinate degrees. C's reviewed source-index identity can supply this passport, but its special singularity and Euler hypotheses are not needed in the local trace argument.

## 2. Local fixed-grid theorem

Let O be a complete equicharacteristic-zero DVR with uniformizer u and residue field k. Let T=product_j T_j be a finite normal O-algebra whose generic algebra is a product of finite separable fields. Write a_j=w_j(u), f_j=[k_j:k] for its normalized valuations and residue extensions. Let M be a specified nonempty subset of its factors, let

    A=lcm_(j in M) a_j,       c=sum_(j in M) f_j,

and assume z is integral in every factor outside M. Zero components have valuation infinity.

**Theorem FG.** If z has a pole in any factor, at least one of the c traces

    Tr(z^A), Tr(z^(2A)), ..., Tr(z^(cA))

has a pole in O. More precisely, put

    s=max_j(-w_j(z)/a_j)>0,       p=A*s.

Then p is a positive integer, and for some 1<=ell<=c,

    ord_u Tr(z^(A*ell))=-p*ell.                       (FG)

No unique dominant factor or residue-degree-one assumption is made.

Proof. Every factor attaining s is in M, so its slope denominator divides A. The element b=u^p z^A is integral in every T_j. It has nonzero residue beta_j in the dominant factors and zero residue in all others. For an integral element h of T_j, filter T_j/uT_j by powers of its maximal ideal. Its a_j successive layers are k_j, and multiplication by h acts on each layer by its residue. Reduction of the finite free algebra trace therefore gives

    [u^(p*ell) Tr(z^(A*ell))] mod u
       = sum_(dominant j) a_j Tr_(k_j/k)(beta_j^ell).   (1)

After a separable closure of k, list all conjugates of the nonzero beta_j. There are at most c entries. Group equal entries into distinct nonzero theta_1,...,theta_d with integer weights n_1,...,n_d. Each n_r is a sum of positive integers a_j, and is nonzero in characteristic zero. This is not an assertion that complex trace values are positive.

If the first d moments in (1) vanished, the invertible matrix (theta_r^ell)_(1<=ell,r<=d) would annihilate the nonzero weight vector. Its determinant is

    (product_r theta_r) product_(r<t)(theta_t-theta_r) != 0.

This is impossible. A nonzero residue in (1) gives the exact order (FG). QED.

Equivalently, apply AP's RP theorem to z^A, whose dominant slope is an integer. This supplies a shorter dependency proof of the same corollary. The proof above records every trace weight and factor for review.

## 3. Original-source conditional inversion criterion

**Corollary FC.** Suppose that for every actual nonproper component C_i all the functions

    Tr(x^(A_i*ell)), Tr(y^(A_i*ell)),  1<=ell<=c_i,

are regular at the generic point of C_i. Then the original Keller map is a polynomial automorphism.

Proof. At every retained prime x and y are regular. Apply FG to the complete generic normalizer algebra at C_i, with M its missing factors. The displayed regularity rules out all remaining coordinate poles. Every height-one prime of S lies over a height-one prime of R, and the same conclusion already holds outside the complete nonproper divisor. Normality gives x,y in S. Since S subset B=R[x,y], S=B. Thus F is finite and etale. Its connected complex-plane covering has degree one, and the resulting finite birational morphism to the normal plane is an isomorphism. The two inverse coordinate functions give both compositions, hence all four inverse identities. QED.

The improvement is the fixed sparse set of exponents, not a new proof that they are regular. The number of tests is at most 2 sum_i c_i before deduplication, but their exponents may be large: A_i*c_i>=e_i, sometimes strictly. No computational speedup is inferred. For a common normal index a, the exponents are a,2a,...,c_i*a and the largest equals e_i. When c_i=1, the reviewed CA two-trace criterion is recovered exactly.

## 4. A generic linear coordinate detects every missing prime

**Lemma GL.** If Y minus X has k distinct prime components, then all but at most k constants lambda in C have the following property:

    z=x+lambda*y has a pole along EVERY missing prime.

Proof. At a missing height-one prime M, x and y cannot both be regular. Otherwise B=R[x,y] would be contained in S_M, giving a morphism Spec(S_M)->X over Y. Its closed point would put M in the original open X, a contradiction. Equivalently use uniqueness of the centre of this valuation on the separated Y.

If w_M(x)<w_M(y), x+lambda*y has the first pole for every lambda. If w_M(y)<w_M(x), every nonzero lambda preserves the pole. If the two valuations agree and are negative, cancellation is possible only when the residue of x/y is the constant -lambda. This excludes at most one constant, even when the residue field is not C. A finite union over the k primes proves the assertion. QED.

Consequently there is a member of any prescribed set of k+1 distinct scalars that is good for every missing prime, though choosing it requires the actual leading-residue tests. No unknown genericity exception is discarded. The change (x,y)->(x+lambda*y,y) is a polynomial automorphism with determinant one and leaves the actual map, field extension and ramification passport unchanged when transported correctly.

**Corollary GC (one-coordinate conditional endpoint).** Choose such a good lambda. If, for every actual C_i,

    Tr((x+lambda*y)^(A_i*ell)) is regular along C_i
    for 1<=ell<=c_i,

then D is empty and F is an automorphism. Indeed if any missing prime existed, z would have a pole there, contradicting FG. Thus one generic coordinate reduces the number of prescribed trace tests to sum_i c_i. In the globally single-prime residue-one case, ONE prescribed trace Tr(z^a) suffices after the stated generic coordinate choice.

This does not prove Tr(z^a) regular. It does not say an arbitrary fixed x detects every missing prime, and it does not remove the need for a source-global producer.

## 5. Sharpness and controls

For k=C(s), l=k(alpha), alpha^f=s, and z=alpha/u in an unramified missing factor, the first f-1 traces vanish and the f-th equals f*s/u^f. The dependence on total residue degree cannot be dropped. This is a genuine extension of C(s), not adjoining a constant square root to C.

For two index-two factors with opposite leading residues of u*z^2, Tr(z^2)=0 while Tr(z^4)=4/u^2. The fixed grid with c=2 detects this. Equal leading residues are grouped by adding their integer weights, not subtracted. Root-of-unity controls show that all first c-1 weighted moments can vanish.

A missing unramified factor still requires a test. Arbitrary signed weights, characteristic-p weights that vanish, or discarding residue conjugates invalidate the argument and are explicit mutations. Vanishing of a maximal-slope coefficient does not imply regularity of that trace; subleading poles may survive, as AP's example u=t^3, z=t^-2+t^-1 demonstrates.

The executed checker has 1,111 exact regression assertions, including multiplication-matrix traces over Q(s,u), weighted Vandermonde determinants, cyclotomic cancellations, passport identities and generic-coordinate exceptions. This is one author checker, not independent mathematical review or a proof of source applicability.

## 6. Strategy and first remaining implication

BP22 correctly puts source restrictions before stronger topology. Its equality conclusion c_i=1 is componentwise unless the complete support is irreducible. FG/FC avoid promoting that componentwise conclusion to a global one-prime theorem: components with larger c_i receive their own finite residue tests. This is a wider conditional interface, not a new source-to-equality classification.

The universal remaining implication is exactly: whole-plane polynomial Keller data must force the required trace regularity, or an independent source-global identity must contradict the nonzero residue moments. C's separated all-k containments do neither. The AP recurrence and the present Vandermonde argument prove that a pole is detectable, not that poles cannot occur.

The newly arrived trace-regularity worker's polynomial non-Keller family preserves several weaker numerical/canonical constraints while carrying an interior critical divisor. Its proof and handoff are preserved; this packet does not reinterpret that family as a Keller counterexample or claim that the full source producer has been disproved.

Primary algebra input: Stacks Project 0C13, Artin local trace as length times residue trace; 0EXQ, ramification/residue normalization; 0AVB, normal height-one intersections. The finite trace filtration and the determinant argument are written out above. Classical ingredients, generic linear avoidance and the older Newton detector carry no novelty claim; novelty of this fixed-passport interface is unresolved.

Fresh review must verify the actual complete-algebra adapter, all weights, fixed-grid integrality, generic-coordinate exceptions, and the finite-etale terminal suffix. No new reviewed status, independently excluded source sector, local-shell git push, or unrestricted JC2 proof is claimed.
