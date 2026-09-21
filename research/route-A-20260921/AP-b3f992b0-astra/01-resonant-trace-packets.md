# Arbitrary-prime resonant trace packets

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; independent review pending.
Base: jc2@b3f992b0712cd96ae4975be9eb84bb0e7136cfba.
No unrestricted JC2 proof or trace-regularity theorem is claimed.

## 1. Exact question and credit

The CA theorem handles a unique dominant pole factor of residue degree one.
This note removes BOTH qualifications from the pole detector, while retaining
all factors of the SAME field extension. It identifies a finite list of
resonant leading coefficients and proves that one cannot vanish. The global
regularity implication remains a separate, unproved source theorem.

The general coordinate-power/Newton bound is already in
research/r30-general-polar-rules/frontier-native-fiber-trace-20260919/
01-fiber-kernels-and-retained-sheet-traces.md, Section 3. Its 2(mu-1) bound
is NOT a new result here. The refinement is the exact resonant coefficient
formula, minimal-residue-polynomial recurrence, and handling of tied slopes
and nontrivial residue extensions in the newer CA interface.

## 2. Literal local source

Let O be a complete equicharacteristic-zero DVR, with fraction field K0,
uniformizer u and residue field k. Suppose a finite separable algebra
L0=product_j L_j has normal integer rings T_j finite over O. Let w_j be
the normalized valuation of T_j, a_j=w_j(u), l_j its residue field and
f_j=[l_j:k]. In the application this is L tensor_K K0, obtained by
completing ONE actual finite normalization; it is not a substitute source.

Write Tr for the sum of its field traces. For z in L0 with a pole, set

    lambda=max_j(-w_j(z)/a_j)=p/q>0, gcd(p,q)=1,
    D0={j: -w_j(z)/a_j=p/q}.

A zero component has valuation infinity and does not maximize lambda.
For j in D0, q divides a_j. The element b=u^p z^q is integral in every
T_j, has nonzero residue beta_j in l_j for j in D0, and has zero residue
in the remaining factors. Define

    M_r=sum_(j in D0) a_j Tr_(l_j/k)(beta_j^r), r>=0.

These are k-valued leading coefficients. The fields l_j need not equal k;
for a complex target curve k is its function field, not the constant field C.

## 3. Exact trace coefficients and a finite nonvanishing theorem

The Artin-fibre trace formula gives, for every r>=1,

    u^(pr) Tr(z^(qr)) in O,
    [u^(pr) Tr(z^(qr))] mod u = M_r.                  (3.1)

Proof: T_j/uT_j has a filtration with a_j successive l_j layers. On each
layer multiplication by b^r is multiplication by its residue. Thus its
k-linear trace is a_j times the residue-field trace. Sum all factors and
use K0-linearity of the trace. This is also Stacks, Lemma 49.4.8 (0C13),
with base change of the finite free trace. No Kummer coordinate is assumed.

Let h(T) be the monic least common multiple of the minimal polynomials
of the nonzero beta_j over k. Put d=deg h. Then

    h(0)!=0,     d<=sum_(j in D0) f_j,
    M_0=sum_(j in D0) a_j f_j !=0.                   (3.2)

**Theorem RP.** Some r with 1<=r<=d satisfies M_r!=0. For every such r,

    ord_u Tr(z^(qr))=-pr.                           (3.3)

In particular a detecting exponent n=qr satisfies

    n<=q*d<=sum_(j in D0) a_j f_j.                  (3.4)

Proof. Write h(T)=T^d+h_(d-1)T^(d-1)+...+h_0. It annihilates each
beta_j. Apply sum a_j Tr_(l_j/k) to these identities:

    M_d+h_(d-1)M_(d-1)+...+h_1 M_1+h_0 M_0=0.

If M_1,...,M_d all vanished, h_0 M_0=0, contradicting (3.2). Here
characteristic zero and the positive integer multiplicities ensure
M_0!=0; positivity of elements of k is neither meaningful nor assumed.
Equation (3.1) proves (3.3). Finally q divides each a_j, proving (3.4).

More generally the exact recurrence

    M_(r+d)+h_(d-1)M_(r+d-1)+...+h_0 M_r=0, r>=0

provides a finite coefficient certificate. Computing it is NOT a proof
that its coefficients vanish on a Keller source.

**Caution.** M_r=0 does not imply Tr(z^(qr)) is regular. Subleading
coefficients can still have poles, and nonresonant moments can have poles.
For u=t^3, z=t^-2+t^-1, q=3 but Tr(z^2)=6/u. RP detects an exact
maximal-slope pole; it does not classify the earliest pole moment.

## 4. Two qualifications of CA are now explicit, not silently dropped

For one dominant factor with f=1, d=1. RP recovers the CA detecting
exponent q=a/gcd(a,m) and its order, where w(z)=-m.

For f>1, cancellation is real. Over k=C(s), take l=k(alpha), alpha^f=s,
and an unramified DVR extension. For z=alpha/u, the first f-1 traces
vanish and Tr(z^f)=f*s/u^f. The extension is genuinely nontrivial over
C(s); adjoining sqrt(2) to a complex constant field is not such a control.
Here d=f, so the bound on r is attained.

For tied factors with u=t_1^2 and u=-t_2^2, and z=t_j^-1, the residues
of u z^2 are 1 and -1. M_1=0, M_2=4, giving Tr(z^4)=4/u^2. Thus the
single-factor prescribed exponent a cannot be used without its hypotheses.
All factors enter the sum; no branchwise maximum of traces is used.

## 5. Original polynomial Keller source: unrestricted conditional consumer

Use R=C[P,Q] subset B=C[x,y], det J(P,Q) in C*, and the actual finite
normalization S of R in L=Frac B, with degree mu. For a complete nonproper
component C_i let e_i=mu-d_i be the TOTAL missing sheet degree, including
all normal indices and residue degrees. Both coordinates are integral in
every retained DVR factor over C_i. Consequently every factor in D0 for
z=x or y is missing, and RP gives a detecting exponent at most e_i.

**Corollary UR (conditional).** If, for every actual nonproper component
C_i, the functions Tr(x^n) and Tr(y^n), 1<=n<=e_i, are regular at its
generic point, then the original Keller map is an automorphism.

Proof. A coordinate pole at any missing prime produces, by RP, a trace
pole at one of these exponents, contradiction. At retained primes the
coordinates were already regular. Normality of S then puts x,y in S;
since S subset B=R[x,y], S=B. The original map is finite and etale.
A connected finite etale complex-plane cover has one sheet; the finite
birational morphism to the normal target is an isomorphism. Its inverse
coordinate functions give all four identities, not just a rational inverse.

The standard retained-sheet argument gives e_i<=mu-1: an irreducible
target divisor h=0 has nonconstant pullback h(P,Q); one of its affine curve
components must dominate h=0 by quasi-finiteness. Thus at least one sheet
is retained. The old 2(mu-1) detector follows, as explicitly credited.

An adaptive alternative uses the RP packet for each coordinate that has a
pole: source polynomiality would have to contradict its nonzero M_r. This
makes ties/residue extensions part of the exact finite interface. It does
NOT produce the required regularity. There is no theorem here that puts
all sources into the one-missing-prime CA sector.

## 6. Attempted forcing and the remaining gap

Three candidate continuations have distinct outcomes.

(A) All-k codifferent memberships force M_r=0: blocked by the independently
reviewed CA saturation theorem. Those memberships are already automatic
after C/126 separation; RP introduces no additional consequence of them.

(B) Exact Jacobian volume plus retained sheets forces M_r=0: the connected
rational control in the companion note refutes this weakening. Its failure
of whole-plane polynomiality is stated explicitly.

(C) Whole-plane polynomiality of BOTH P and Q forces all the required trace
moments regular, or supplies an incompatible identity for their RP leading
coefficients: OPEN. It is not established by (A), (B), or the recurrence.

Thus RP closes the missing qualifications in a detector, not the universal
source-forcing step. The graph must keep (C) red. No new complete Keller
source sector is excluded by this note alone.

## 7. Primary references and review request

Read 21 September 2026: Stacks 0C13, Lemma 49.4.8 (local Artin trace
as length times residue-field trace); 0EXQ, Section 15.113 (normalization
of ramification and residue degree). The recurrence argument is proved
above. URLs: https://stacks.math.columbia.edu/tag/0C13 and
https://stacks.math.columbia.edu/tag/0EXQ . Classical ingredients and the
older Newton detector are not claimed as novel. Novelty of this packet
formulation is UNRESOLVED.

Fresh review must check the complete-algebra source adapter, weights and
residue fields, h(0), the n bound, missing unramified factors, subleading
poles, and the separate regularity hypothesis. Author finite regressions
are not independent proof review, Lean, or a universal-source certificate.

## 8. Concurrent-task handoff

At refresh 66f3d194166b2e9f78b3ba76d954606f2789ac97 the separately owned
AG-508ecdc1-astra/checkpoint.md was discovered. That worker proposes an
LCM-index/residue-degree detector. This note is handed to that owner as a
slope-adaptive refinement: q is the reduced dominant-slope denominator, and
d is the degree of the residue minimal polynomial. AP does not take over
AG's files or start a second general trace-library project. AP's next
substantive task is the distinct legal simple-pole coordinate reduction.
The concurrent trace-regularity-51b82ecf-astra/proof.md supplies a stronger
whole-polynomial non-Keller control; it is not authored or reviewed here.
