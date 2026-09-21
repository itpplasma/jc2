# A sharper A endpoint: two traces on the one-missing-prime sector

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; independent review pending.
Initial source pin: 663c97d4ea4dd23cf8ffb4f0befede356b5a90ad.
Continuation after the all-k saturation checkpoint d390ee5a0bc50b3178473a4e363870b09f3084c8. Same original R, B, S, L/K and finite normalization as 01-different-and-trace-saturation.md.

## 1. What is new and what is already known

The repository already proves a coordinate-power detector using 2(mu-1) traces, with a local improvement to the number of polar conjugates: research/r30-general-polar-rules/frontier-native-fiber-trace-20260919/01-fiber-kernels-and-retained-sheet-traces.md, section 3, introduced at 5e2314a187122945366f39b6a70e66ac4678431e. Its Newton-identity argument explicitly permits cancellation. That result is credited, not rebranded here.

The present refinement uses the NEW one-prime, residue-degree-one source sector exposed by C: there is a single prescribed trace exponent for each coordinate, with an exact nonzero leading coefficient and no competing polar factor. It reduces this sector to TWO tests, not an increasing list of all lower moments. It does not prove that the two traces are regular.

## 2. The elementary Artin-fibre trace formula

Let O be a complete equicharacteristic-zero DVR with uniformizer u and residue field k. Let T be a finite DVR extension with ramification a and residue field l of degree f over k. The reduction T/uT is a local Artin k-algebra of length a over l. For every b in T,

    Tr_(Frac T/Frac O)(b) mod u = a Tr_(l/k)(b mod m_T).  (2.1)

Indeed multiplication by b preserves the m_T-adic filtration. Its a successive residue layers are one-dimensional l-vector spaces, and on each it acts by multiplication by the residue of b. Trace is additive on this filtration. No choice of Kummer coordinate, branch monodromy, or smooth surface germ is needed for (2.1).

If f=1 and b is a unit, (2.1) is nonzero. If f>1 it CAN vanish, and that exception matters below.

## 3. A unique dominant residue-one pole cannot cancel

Consider the complete DVR factors of the SAME field extension L/K at a target divisor. Normalize each factor valuation w_j by w_j(t_j)=1, so w_j(u)=a_j. For z in L let the pole slope of a polar factor be -w_j(z)/a_j.

**Theorem P.** Suppose one factor, indexed 0, has residue degree one and STRICTLY larger positive pole slope than every other factor. Put a=a_0, w_0(z)=-m<0 and g=gcd(a,m). Then

    ord_u Tr_(L/K)(z^(a/g)) = -m/g.                     (P)

In particular ord_u Tr(z^a)=-m. The trace is the TOTAL trace, including every retained factor and every other missing factor.

Proof. Put b=u^(m/g) z^(a/g). It is a unit in factor 0, since its valuation is zero. It has strictly positive valuation in every other factor by the strict slope hypothesis; those factors may themselves have poles for z. Thus b is integral in the whole product. In factor 0, (2.1) is a times a NONZERO element of k. In every other factor, (2.1) is zero because b reduces to zero. The total trace is therefore a unit in O. By K-linearity it equals u^(m/g) Tr(z^(a/g)), proving (P). Replacing a/g,m/g by a,m proves the final assertion. QED.

A concrete leading coefficient can be read without cancellation: writing u=t^a epsilon and z=t^-m v in the dominant factor, with epsilon,v units, the residue of u^(m/g)Tr(z^(a/g)) is

    a * epsilon_bar^(m/g) * v_bar^(a/g) != 0.

This is NOT necessarily the FIRST pole moment. For u=t^3 and z=t^-2+t^-1, Tr(z^2)=6/u already has a pole although a/g=3. The theorem asserts an exact detecting moment and its order, not the absence of earlier subleading poles.

## 4. Two traces suffice with one missing prime of residue degree one

**Theorem T.** Let F be an actual polynomial Keller map, and suppose its finite normalization has exactly one missing prime M, mapping with residue degree one to its image C. Let a be its generic normal ramification index. If BOTH

    Tr_(L/K)(x^a),  Tr_(L/K)(y^a)

are regular at the generic point of C, then F is a polynomial automorphism.

Proof. If x has pole order m>0 along M, every other normalization prime over C is retained, so x is integral in all the other factors. The unique missing factor has f=1, so Theorem P gives ord_C Tr(x^a)=-m<0, a contradiction. Hence x has no pole at M; the same argument applies to y. At all other height-one primes of Y the generic point lies in the original X, where x and y are regular. Normality therefore implies x,y in S. Since S subset B=R[x,y], this gives S=B and F is finite. It is etale by the original Keller identity. Analytically a finite etale map of complex smooth affine planes is a covering, and a connected covering of the simply connected target C^2 has one sheet. Thus mu=1. The finite birational map to the normal target is an isomorphism, giving x,y in R and all four polynomial inverse identities. QED.

The geometric last step is the standard finite-etale-plane consumer, not an assumed statement about an arbitrary nonproper local homeomorphism. One could instead consume the repository's existing finite/degree-one suffix.

For a hypothetical NONPROPER source in this sector, at least one of x,y must have a pole at M; otherwise the same argument gives B=S. Consequently Theorem P proves that at least one of these two specific traces has a pole. Route A must now PROVE REGULARITY of the required traces by a genuinely independent source identity. Theorem T does not supply that missing implication.

**Conditional C application.** The author R1 source-equality packet forces one missing prime with f=1 and a=e=mu/2 for its one-multiplicity-two-bad-point, at-least-one-node scope. If its exact source hypotheses and proof pass review, the remaining A terminal test on that sector is just Tr(x^e),Tr(y^e) at the complete irreducible C. No cusp cap, global Galois assumption, or further permutation enumeration enters Theorem T. This does not exclude the sector without the trace-regularity theorem.

## 5. Pole order is not controlled by J alone

An unramified missing factor has a=1 and contributes zero to the different/index J, but if z=u^-m there, its trace still has a pole. Thus the different measures ramification, not deletion or source-coordinate pole order. The count e-J=sum f must not be discarded when comparing C and A.

There is also a source-coordinate issue. In the one-prime situation, suppose x has pole order m>0. The legal polynomial source shear

    x'=x,  y'=y+x^N

has an explicit polynomial inverse and preserves the Keller Jacobian when F is expressed in the new coordinates. It leaves the finite normalization, target divisor, a,f,e,J and original field degree unchanged up to the source isomorphism. For N with Nm greater than the pole order of y,

    w_M(y')=-Nm,
    ord_C Tr((y')^a)=-Nm.

Therefore the same geometric data do not provide a coordinate-normalization-free upper bound for these pole orders on a nonproper source. This is a conditional transformation statement, not the construction of a Keller counterexample. An actual rational control below illustrates it. A minimal-coordinate or bounded-source-degree hypothesis would be additional mathematics, not a free consequence of the C ramification ledger.

## 6. Decisive controls

1. Kummer cancellation: for u=t^a, z=t^-1, Tr(z^j)=0 for 1<=j<a, but Tr(z^a)=a/u. The prescribed exponent cannot in general be replaced by 1.
2. Residue degree: the unramified extension l=k(sqrt(2)), z=sqrt(2)/u, has Tr(z)=0 and Tr(z^2)=4/u^2. This violates f=1 and shows exactly why it is load-bearing.
3. Tied dominant factors: combine u=t_1^2 and u=-t_2^2, with z=t_i^-1 in the two factors. Both have a=2,f=1 and the same slope; the total Tr(z^2)=0, while Tr(z^4)=4/u^2. Strict dominance or uniqueness is essential.
4. Earlier pole: u=t^3, z=t^-2+t^-1 gives Tr(z^2)=6/u, so (P) is not an earliest-moment theorem.
5. Rational exact-volume control: P=-x^-a/a, Q=x^(a+1)y has J(P,Q)=1 on G_m x A1, finite degree a over P!=0, and a single omitted prime t=1/x=0 in the finite normalization. Tr(x^a)=-1/P. This is NOT polynomial on the entire source plane and is not a JC2 counterexample. It prevents substituting localized exact volume for the required whole-plane polynomiality.

## 7. Remaining A implication

The all-k multibranch containment has been resolved by the saturation theorem in packet 01: it cannot establish the needed regularity after C/126 separation. Theorem T now supplies a smaller exact target in the one-prime residue-one sector. No proof here forces Tr(x^a) and Tr(y^a) to be regular; no argument treats all missing-prime configurations. The C0 closed-trace-zero-lift and multiplicative-trace-image frontiers also remain open at their recorded external-dependency scope.

Novelty: unresolved. The Artin trace formula and valuation reasoning are elementary classical ingredients; the source-sector two-trace application is an author derivation. The earlier general Newton detector is explicitly credited. Fresh review must check the whole-product trace, residue degree, valuation normalization, strict dominance, regularity at every height-one prime, and the exact conditional C source application. Finite tests certify neither this geometry nor independent review.
