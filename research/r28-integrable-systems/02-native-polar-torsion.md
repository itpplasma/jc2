# R28 integrable systems: complete native polar torsion and time descent

18 September 2026. **AUTHOR-PROOF**, independent review pending. JC2 **OPEN**.
Checker: `check_native_polar_torsion.py`. This extends `R19_FIBRE_TORSION`
from its first layer to the entire torsion module; it does not assume the
Kaliman all-irreducible-fibres normalization inside RNS.

## CLAIM / WHY IT MATTERS / FIRST UNSUPPORTED STEP / FALSIFIER

**Claim.** For a nonsingular primitive polynomial P, the full C[P]-torsion of
M_P=C[x,y]/J(P,C[x,y]) is the direct sum of componentwise principal-part
modules, one copy for every excess component of every fibre. For a supplied
rational Hamiltonian primitive, its class in this module exactly decides
whether an actual polynomial primitive exists, at ALL pole orders.

**Why it matters.** This is an original-ring, coefficient-sensitive global
obstruction, not another terminal-chart row. It completes the banked
first-torsion-layer and integral-fibre denominator-removal statements. A
rational primitive can be turned into a polynomial one by explicit subtraction
if and only if its finite pole vectors vanish modulo the diagonal.

**First unsupported step.** No argument here produces a rational time for an
arbitrary RNS P, or proves that the distinguished time class [1] is nonzero
for every noncoordinate RNS P. Nonzero torsion somewhere in M_P does not
by itself imply that [1] is nonzero. The full module is NOT finitely generated
when a fibre has more than one component.

**Falsifier.** The nonsingular source family in section 5 has exact rational
times, arbitrarily large finite-time monodromy, and explicit nonzero native
pole vectors. Any consumer erasing those vectors by summing components fails.

## 1. Exact hypotheses and statement

Let B=C[x,y], K=C(x,y), delta=J(P,-), and assume P has no affine critical
point and ker(delta on B)=C[P]. The latter is the banked primitive/common-
generator hypothesis; for a Keller component it is justified in R19's source
packet, rather than by assuming all fibres irreducible.

Write the (reduced) fibre P-c=0 as a disjoint union of n_c irreducible
components. Smoothness makes the factors f_(c,i) pairwise comaximal. Put
w_c=P-c and let

    H_c=C[w_c,w_c^-1]/C[w_c].

The action of P on H_c is multiplication by c+w_c, with nonnegative powers
discarded. Define the rational saturation space

    S_P={R in K : delta R in B}.

There are canonical C[P]-module isomorphisms

    S_P/(B+C(P))
       ~= Tor_(C[P])(M_P)
       ~= direct_sum_c (C^(n_c)/C.diagonal) tensor_C H_c.       (1)

The direct sum means finite support for each element. No finite-generation
claim is hidden in (1). In particular

    dim_C M_P[(P-c)^m] = m(n_c-1)                  (m>=1).     (2)

Multiplication by P-c on the c-primary torsion is surjective. Its successive
kernels grow linearly; there is no largest torsion depth when n_c>1.

## 2. Proof in the original polynomial ring

### 2.1 Every affine pole is vertical

Suppose R has a pole of order m>0 at an irreducible f. In the local DVR B_(f)
write R=f^-m u with u a unit. If f does not divide delta f, the term
-m f^(-m-1)u delta f gives a pole of order m+1 in delta R; the differentiated
unit contributes at most order m. This contradicts delta R in B. Hence
f divides delta f.

The induced derivation on C(f=0) is nonzero: otherwise f would divide both
P_x and P_y, contrary to nonsingularity. Its constants are C, since a nonzero
derivation of a characteristic-zero function field of transcendence degree one
over algebraically closed C has no nonconstant constants. Since delta P=0,
P is constant on f=0. Thus f divides some P-c.

This also proves ker(delta on K)=C(P). Indeed multiplying an invariant
rational function by a suitable product of powers of P-c clears all affine
poles. The resulting polynomial invariant belongs to C[P].

### 2.2 Canonical principal parts at each fibre component

At the generic point of f_(c,i), w=P-c is a uniformizer up to a unit. If R
has a pole of order m there, reduce w^m R modulo f_(c,i). Its induced
derivative vanishes because delta(w^m R)=w^m delta R. Thus the reduction is
a scalar a_(c,i,m) in C.

Subtract a_(c,i,m)/w^m and repeat. This strictly decreases the local pole
order and gives a unique finite principal part

    PP_(c,i)(R)=sum_(k>=1) a_(c,i,k) w^-k,
    R-PP_(c,i)(R) regular at f_(c,i).                          (3)

Adding a polynomial changes none of these data. Adding rho(P) adds the SAME
principal part on every component of P=c. Therefore (3) defines the map from
S_P/(B+C(P)) to the right side of (1).

If its image is zero, each fibre has one common principal part. Subtract their
finite sum, a rational function of P. What remains is regular at every affine
prime divisor and hence is an element of B. This proves injectivity and gives
an actual terminating polynomial descent, not formal or integral membership.

### 2.3 Every principal-part vector is attained

Fix c and a finite set of desired parts S_i(w), and let m be their maximum
order. By the ordinary polynomial Chinese remainder theorem choose b in B
such that

    b == w^m S_i(w) mod f_(c,i)^m             for every i.     (4)

The ideals are comaximal because the distinct components of a smooth fibre
do not meet in the affine plane. Each ideal f_(c,i)^m is delta-stable, and
delta w=0. Consequently delta b is divisible by every f_(c,i)^m, hence by
(P-c)^m. Thus R=b/(P-c)^m belongs to S_P and realizes the prescribed parts.
Summing over finitely many c proves surjectivity. This retains the literal
polynomial numerator and the actual source factors at every step.

### 2.4 Identification with torsion

The map is [R] -> [delta R] in M_P. Its kernel is B+C(P), by the rational
constant-field result above. All its images are torsion, since a nonzero
b(P) clears the denominator of R and

    b(P) delta R = delta(b(P)R).

Conversely, if b(P)[G]=0 in M_P, there is a in B with delta a=b(P)G.
Then R=a/b(P) has delta R=G. This proves the middle identification in (1).
Equation (2) follows from the explicit principal-part module, not a bound
extrapolated from m=1.

## 3. Exact polynomial-time criterion and annihilator

Suppose G in B and a rational R with delta R=G are supplied. For each c,k
form the vector class

    v_(c,k)=[(a_(c,1,k),...,a_(c,n_c,k))] in C^(n_c)/C.

Then

    exists Q in B with delta Q=G
        iff every v_(c,k) is zero.                            (5)

Necessity also follows by writing R-Q in ker(delta on K)=C(P). Sufficiency
is the finite subtraction of section 2.2. If m_c is the largest k with
v_(c,k)!=0, the EXACT annihilator of [G] is

    Ann_(C[P])([G]) = ( product_c (P-c)^m_c ).                 (6)

An empty product is 1. For Hamiltonian time use G=1 (or rescale kappa).
The invariant is the entire componentwise vector, not its sum. Cancellation
of a summed trace is no reason for (5) to hold.

If every fibre is irreducible, the right side of (1) is zero and the banked
rational-to-polynomial primitive theorem is recovered. No simultaneous
Kaliman/RNS normalization is inserted; disconnected fibres are retained.

## 4. Explicit arbitrary-depth torsion for ONE fixed source

Take P=x+x^2y and z=1+xy, so delta z=P. For every m>=1 let

    b_m(z)=(1-z)^m sum_(j=0)^(m-1) binom(m+j-1,j) z^j,
    R_m=b_m(1+xy)/P^m.

Here b_m is divisible by x^m after substitution and b_m==1 mod z^m. Thus
R_m has pole-vector (0,w^-m) on the two components x=0 and z=0 of P=0.
Direct differentiation gives

    delta R_m=(-1)^m (2m-1)!/((m-1)!)^2 * y^(m-1).            (7)

Moreover P R_m-R_(m-1) is polynomial, with R_0=0. The class in (7) therefore
has exact annihilator P^m. Higher torsion is unbounded while P is FIXED;
changing the source degree is not responsible for this phenomenon.

## 5. Rational Hamiltonian times, source pole vectors and monodromy

For integers d,k>=1 put

    h=x^k y,
    P=x+x^(kd+1)y^d=x(1+h^d),
    I(h)=sum_(j=0)^(k-1) binom(k-1,j) h^(dj+1)/(dj+1),
    R=I(h)/P^k.                                               (8)

P has no critical point. On P=p!=0, h parametrizes the fibre by

    x=p/(1+h^d),  y=h(1+h^d)^k/p^k,
    delta h=p^k/(1+h^d)^(k-1),  delta I=P^k,  delta R=1.       (9)

Every nonzero fibre is irreducible. The zero fibre has d+1 disjoint components:
x=0 and h=alpha for the d roots alpha^d=-1. At x=0, R is regular. Since
I'=(1+h^d)^(k-1), at h=alpha the only polar coefficient is

    PP_alpha(R)=I(alpha)/P^k,
    I(alpha)=C_(d,k) alpha,
    C_(d,k)=d^(k-1)(k-1)! / product_(j=1)^(k-1)(dj+1) !=0.    (10)

Thus (1) specializes to Tor(M_P)=H_0^(direct_sum d), and the time has vector

    [ (0,C_(d,k)alpha_1,...,C_(d,k)alpha_d) P^-k ] !=0.

Equations (5)-(6) give the exact result

    Ann([1])=(P^k),                                           (11)

so no polynomial mate of ANY degree exists for these sources. The no-mate
family is banked in R17's rational-mate classification; what is added here is
its complete torsion placement and exact all-component time obstruction.
For d>=2 the sum of the nonzero-component coefficients is zero, yet the
componentwise class remains nonzero. Summing it away loses the obstruction.

For k=2, I=h+h^(d+1)/(d+1). Its d critical points are simple, their values
are distinct, and the exact resultant is

    Res_h(I(h)-w,1+h^d)=(-1)^d (w^d+(d/(d+1))^d).             (12)

The degree-(d+1) polynomial cover is connected. Its finite branch monodromies
are transpositions, and these generate its monodromy group: loops around the
finite branch values generate the punctured-plane fundamental group. A
transitive group generated by transpositions is S_(d+1), as follows by the
connected graph whose edges are those transpositions. Thus the nonlinear
inverse-time monodromy can be arbitrarily large symmetric, even though the
local variational gauge over the native solution field is rational at every
order. The missing native premise is again R in C[x,y], exactly the nonzero
vector in (10), not a variational equation.

## 6. Evidence and boundary

The checker proves finite exact identities by direct ORIGINAL-plane
Jacobian differentiation, independent polynomial CRT remainders, an explicit
fixed-source tower, and resultant critical-value computations. It checks
20 (d,k) time controls, 8 fixed-source depths and 9 branch resultants: 196
assertions PASS. During development two checker-only bugs were repaired:
a d=1 quotient representative needed reduction on BOTH sides, and the partial
fraction sign is y/(1+xy)=1/x-1/P. Both cases remain in the replay.

The module theorem is proved in section 2 at arbitrary pole order. The
computation is corroboration, not its proof or an independent audit. The
input first-layer theorem and primitive lemma are in
`research/general-pq-carry-20260911/r16/c0-terminal-referee/execution-20260917/01-native-moments-and-fibre-torsion.md`.
Bonnet, arXiv:math/0602223 (primary abstract checked), studies related
relative-exactness torsion of polynomial one-forms. No unproved identification
with Bonnet's module is made, and no worldwide novelty claim is asserted.

The remaining RNS implication is NOT called a last gap. One must supply a
rational primitive or a P-only generic-fibre obstruction, then prove an actual
nonzero time vector for the claimed source class, or construct its polynomial
descent. A vanishing generic-fibre period without the vertical vector is not
enough; a nonzero torsion module without identifying [1] is not enough either.
Full repository gate and independent review remain separate from local PASS.
