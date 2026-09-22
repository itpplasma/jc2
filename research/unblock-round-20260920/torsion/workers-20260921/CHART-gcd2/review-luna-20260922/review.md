# Independent Luna audit: CHART-gcd2 / Theorem 46

Reviewer: Luna, independent proof audit
Date: 2026-09-22
Requested input: author packet at commit ce2a687b

## Frozen input

The packet was frozen by the commit and blob manifest below. The shared checkout
has advanced since that commit, but the tracked packet files have no diff relative
to ce2a687b. The untracked Sage/Python scratch copies visible in the checkout are
not part of this review input.

| file | ce2a687b blob |
|---|---|
| 01-target-and-bridge.md | f834a0b0af435fa8ca8cbe564948b93941cda58d |
| 02-result.md | d7cc1427f6e3c741b8e31afdda7243da005bcfb |
| README.md | cdb4a05d94040a7c8f7b573409957815a948889f |
| candidate46.sage | e7203c311f841518e4949a851b610118cac5caeb |
| expansion46.sage | 62b99f46e73f6e5c633619c1ea402ddfca786671 |
| expansion_radical.sage | 5022546065f0a229e41e662b7921cf2786295c60 |
| family46.sage | 0d841642d4d965f9bac214444bc27933cc99b699 |
| k_formulas.sage | a295ca3b972c76d80200161cdcd17f9f75c0eeae |
| newton46.sage | b395ef634a5a8069117ab24824afab91416eda7f |
| receipt.txt | 4d7c676a0f66caa3f50ac0fe23e20061dd113b0e |
| search46.sage | 835b390e826c10c4be45a188d93254d450a48201 |
| t4_reduced.sage | a326e4dd04b56f688dee65e4d86593720be894e3 |

## Verdict

**PASS-WITH-SCOPE (author-level algebra; no promotion).**

Theorem 46 is valid at the following exact scope: A and B are in C[u][Z],
their Z-degrees are (4,6) or (6,4), at least one leading coefficient is a
nonzero constant (hence both are), and J(A,B)=rho(u) is a nonzero polynomial.
The same-face proof, including the root-cluster and resultant assembly, closes
the (4,6) case. The (6,4) case follows by swapping the two coordinates.

I found no invalid load-bearing bridge in that theorem after reconstructing the
compressed finite-top-face argument. The first genuinely open implication is
the one stated by the packet: the analogous Newton leading-order lemma for the
next gcd-at-least-two bidegrees. This review does not promote Lemma N, the
source chart entrance, Theorem RL, or the unrestricted JC2 target.

There is one non-load-bearing wording repair: 01-target-and-bridge.md calls
the branch inequality

    deg A_Z <= deg rho + 1

an equivalent form of integrality. The proof actually needs the strict
positive-branch condition deg rho - deg A_Z > -1 together with
X0-independent discriminant degree. For integer degrees the former is
deg A_Z <= deg rho, not <= deg rho+1. The theorem proof uses the stronger
condition and the discriminant calculation, so this is a target-text repair,
not a failure of Theorem 46.

## Independent reconstruction

### Leading coefficients, depression, and top faces

Writing the leading coefficients as a_d(u) and b_N(u), the coefficient of
Z^(d+N-1) in the Jacobian is

    d a_d b_N' - N b_N a_d'.

If either leading coefficient is constant, the hypothesis that the Jacobian
has no Z-dependence forces the other one to be constant. The polynomial
depression Z to Z-a_(d-1)/(d a_d) is therefore a ring automorphism fixing u,
and it preserves the Jacobian and the integrality question.

The adapted positive weight has a nonzero lower A-face; otherwise A_u is zero
and a nonzero Z-independent Jacobian cannot occur. The top faces are monic
weighted-homogeneous forms with A0(Z,0)=Z^4.

For the packet's Case F, I reconstructed the cubic-packet argument in the
needed general form rather than treating the word “verbatim” as a proof.
Because the full Jacobian is rho(u), a nonzero top face is a nonzero scalar
multiple of a power of u. If A0 and B0 had a common zero with u nonzero,
the weighted Euler tangent vector at that point would annihilate both forms,
forcing their two gradients to be dependent and hence forcing J(A0,B0)=0
there, a contradiction. Thus the top-face resultant is nonzero.

The resultant is isobaric: for Z-degree d and N its coefficient weight is
dN times the Z weight. Giving X and Y their natural weights d times the Z
weight and N times the Z weight, the top weighted part of
Res_Z(A-X,B-Y) is Res_Z(A0-X,B0-Y). Its pure-u term is the nonzero top-face
resultant, while every term containing X, Y, or a lower coefficient has
strictly smaller ordinary u-degree. Hence the full resultant has a constant
leading u-coefficient and gives a monic equation after substituting
X=A, Y=B. This validates Case F for the stated (4,6) scope.

In Case S, weighted Euler and unique factorization give
B0^4=c A0^6 and hence A0=H^2, B0=c' H^3. Depression forces
H=Z^2+u^(2w) after a scalar rescaling of u. This also correctly gives
2w integral.

### Lemma E: fractional expansion and the Jacobian formula

The binomial expansion of A^(1/4) in the Z-infinity Laurent ring is
well-defined because A is monic. Successive elimination of leading powers
gives a unique expansion of B in A^(k/4), with polynomial coefficient
functions. Direct differentiation gives

    J(A,c(u) A^(k/4)) = c'(u) A^(k/4) A_Z.

The distinct fractional leading powers show that a Z-independent Jacobian
forces all coefficient derivatives above index -(d-1) to vanish. Conversely,
once these coefficients are constant, polynomiality of B forces the remaining
negative Laurent tail to cancel all negative Z powers; the only possible
nonnegative term in the Jacobian is the index -(d-1) constant term. This
establishes the stated criterion without localizing in u.

For d=4, direct coefficient extraction gives

    ct_(-1)=-K1,
    ct_(-2)=-K2,
    ct_(-3)=-K3-K1*a2/4,

and therefore

    rho=-4 K3' - K1*a2'.

The second term is essential; the family control correctly refutes the
tempting formula rho=-4K3' alone. The displayed K1, K2, K3 formulas are
consistent with this extraction and with the exact Hankel-gradient check.

### Lemma N: leading orders

I checked the hand case split against the algebraic degree list. If a1 is
zero, K2 first forces r to be constant and then K1 forces c5=c3=c1=0,
leaving rho zero. With a1 nonzero, the T2 term of K2 supplies the baseline
degree 2w+2a. A larger degree has no possible cancellation except the
T1/T5 tie; its K1 image has a unique S1 top term, so it is impossible.

At the baseline, the only possible partners of T2 are T1 at a=2w, T4 at
a=0, and T5 at b=w+a. The first two cases again leave a unique K1 top
term. In the remaining case, cancellation of T2 and T5 gives
beta^2=alpha^2. The K1 top then forces exactly one of

    (a,b,c_m)=(5w/2,7w/2,c5),
    (3w/2,5w/2,c3),
    (w/2,3w/2,c1),

with all larger odd c_j zero and
(3/4) alpha beta=-C_m c_m. The r=0 boundary has no surviving T2 partner
after the preceding cases and is therefore excluded.

The top K3 coefficients are respectively 35c5/128, 5c3/16, and 3c1/8.
Thus deg rho=(m+3)w-1; the K1*a2' correction has degree at most 2w-1
and cannot change it. Since m is odd, a=mw/2 is integral and 2w is
integral, so 4 divides 2w and w is an even positive integer.

The finite tie-line enumeration is useful as a control, but it is not being
used as the universal proof: the hand degree argument supplies the
continuum of possible leading orders. The enumeration reports exactly
the three types above.

### Root clusters and Lemma D

For every X0, the top face of A-X0 is still (Z^2+u^(2w))^2. There are two
roots in each of the plus and minus clusters, with cross-cluster difference
of degree w. For a same-cluster pair, put G=Z^2+q. The exact identities

    G1+G2=-a1/(Z1+Z2)
    (G1-G2)(G1+G2)=-a1(Z1-Z2)

give deg(G1+G2)=a-w<nu and
deg(G1-G2)=nu, where nu=(a+w)/2. The nonvanishing of
gamma*alpha+beta follows from gamma=i and beta=plus or minus alpha.
Consequently each root has

    deg A_Z = w+nu=((m+6)/4)w

and the discriminant degree is (m+6)w, independently of X0.

The squarefreeness argument is valid in characteristic zero: a repeated
root of A-X0 in C(u) forces A_Z=A_u=0 on that algebraic branch, hence
J=0, contradicting rho nonzero. This justifies the Puiseux branch
calculation for every X0, including special finite values.

The resulting branch exponent is

    deg rho-deg A_Z = (3(m+2)/4)w-1 > -1,

so every factor B(Z_i(u),u)-Y has positive u-degree. The degree sum is
independent of X0 because the discriminant degree is. The resultant
therefore has one nonvanishing leading coefficient over all (X0,Y); a
polynomial over C that vanishes nowhere on C^2 is constant. Lemma D and
the resultant criterion then prove integrality.

### Lemma R and the resultant criterion

J nonzero makes A and B algebraically independent. The kernel of
C[X,Y,u] to C[Z,u] is a height-one prime, hence principal. In the free
rank-four algebra

    C[X,Y,u][Z]/(A-X),

the resultant is the norm of B-Y. If f is in the kernel, then f is a
multiple of B-Y in this algebra; taking norms gives f^4 divisible by the
resultant. Thus the resultant is a power of the irreducible kernel
generator. The latter is monic in u exactly when its leading coefficient
is a nonzero constant, which is equivalent to u being integral over
C[A,B]. This validates Lemma R; no illicit localization is needed.

### Lemma B

Differentiating A(Z_i(u),u)=X0 gives

    (d/du)B(Z_i(u),u)=rho/A_Z(Z_i(u),u).

The repeated-root exclusion above makes the denominator nonzero on each
formal branch. The integration degree test used by Lemma D is therefore
valid, including the exclusion of the logarithmic exponent -1 by the fact
that B is polynomial.

## Exact computation replay

Using Sage 10.9, I independently replayed the following finite controls:

* newton46.sage reports exactly the m=5,3,1 leading types and the stated
  nonzero K3 top coefficients;
* k_formulas.sage reproduces K1, K2, K3 and the four Hankel checks;
* candidate46.sage gives deg rho=11, resultant u-degree 30 with leading
  coefficient 1/2, and discriminant u-degree 18 with leading coefficient
  512;
* family46.sage verifies rho=-4K3'-K1*a2' and rejects the wrong formula and
  monomial-J shortcut;
* expansion_radical.sage with top=1 and search46.sage with boxes 1 and 2
  return only J=0 components, as recorded.

The bounded expansion_radical.sage top=2 run did not finish within the
180-second local limit. I record that as a timeout, not as negative
evidence. Likewise, the packet's t4_reduced m=5 timeout is not used in
the theorem. None of these finite computations substitutes for the
universal Lemma N or the root-cluster proof.

## Source/chart applicability

The downstream reading is conditional and correctly remains so. Under the
reviewed R1 chart-entrance hypotheses, for a missing prime with smooth
X union M, the chart has polynomial A and B, constant leading coefficient,
and J=-q*u^(e-1), which is nonzero for every e at least 1. Theorem 46
therefore applies separately to that chart. Theorem RL may then consume
u integral over C[A,B] only at its own reviewed scope.

This does not establish W16 chart production, smoothness of every
one-prime extension, or any replacement of the original source. It does
not cover nonconstant leading coefficients, singular extensions, other
bidegrees, or the larger gcd residual. The explicit family is an
existence/control family, not a source realization and not a monomial-J
example. Novelty relative to the Abhyankar-Moh expansion literature was
not reviewed here.

## Final review record

VERDICT: PASS-WITH-SCOPE

Algebraic scope passed:
constant-leading C[u][Z], degrees (4,6) and (6,4), nonzero
Z-independent polynomial Jacobian.

First bad bridge in the packet prose:
the standalone “equivalent” branch inequality in 01-target-and-bridge.md;
repair it to the strict positive-degree condition and retain the
X0-independent discriminant hypothesis. This bridge is not used
incorrectly by Theorem 46.

First open theorem after this packet:
the corresponding all-degree Newton leading-order/cluster-splitting lemma
for the remaining constant-leading gcd-at-least-two bidegrees.
