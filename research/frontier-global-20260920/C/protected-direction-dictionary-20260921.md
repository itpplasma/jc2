# Protected directions: an exact finite dictionary and the silence cone

21 September 2026. Author: GPT-6 Astra, lane 3. AUTHOR-PROOF;
independent reconstruction required. Source inspected at
`7a7100a644b125e1c174f2f2f0f4a48c0e5cf35a`.

Consumer: PLAN B and the reviewed C/298, C/301 protected-family adapter and
cyclicity theorem. This note computes the remaining direction space; it does
not prove the open same-tube or actual-sheet source producers.

## 1. Literal setting

Let p,q in C[t] be monic, with degrees 1 <= n < s, and C(p,q)=C(t).
At the original point at infinity put

    w=1/t,  X=p/q,  Z=1/q,  A=C[[X,Z]] subset C[[w]],
    a=s-n,  K=floor((s-1)/a).

Fractions in this note are expanded at w=0. Define

    W_inf={m in C[t], deg m<s : m/q belongs to A}.

Let Bad be the original finite singular points other than ordinary nodes,
with their full completed local algebras A_P inside the products of
normalization branches. The actual protected space is

    W={m in W_inf : germs_P(m) belong to A_P for every P in Bad}.

These are exactly the spaces of the protected-conductor notes; no finite jet
or selected Puiseux prefix replaces their definition. All conclusions below
allow arbitrary finite multibranch Bad points and noncoprime total degrees.

For a rational function regular as a Laurent series at t=infinity, let
Pol denote its polynomial part. Define the K explicit polynomials

    H_j = Pol(p^j/q^(j-1)),       1 <= j <= K.             (1)

Ordinary polynomial division computes (1). They are monic of distinct positive
degrees

    deg H_j = j*n-(j-1)*s = s-j*a,       H_1=p.           (2)

## 2. Exact dictionary theorem

**Theorem D.** One has

    span_C(1,p) subset W subset W_inf
       subset span_C(1,H_1,...,H_K).                     (3)

For j>=2 put

    E_j=H_j/q-X^j.

Then ord_w E_j >= s+1 (with infinity for the zero series). Every m in W has
a UNIQUE expression

    m=c_0+c_1*p+sum_(j=2)^K c_j H_j,                    (4)

and (4) belongs to W if and only if both conditions hold:

    sum_(j=2)^K c_j E_j belongs to A;                    (5)
    germs_P(sum_(j=2)^K c_j H_j) belong to A_P
        for every P in Bad.                            (6)

In particular

    W_inf intersect C[p] = W intersect C[p] = span(1,p), (7)
    dim W_inf <= K+1.                                   (8)

**Proof.** The valuations of X and Z are a and s. In C[[w]]/(w^(s+1)), any
monomial containing Z except Z itself vanishes. A pure power X^j can have
nonzero jet only when j*a<=s. Powers with j*a<s are exactly j=1,...,K.
If j*a=s for one integer j, the leading monic jets of X^j and Z coincide,
so X^j-Z vanishes modulo w^(s+1). This equality case must be included.
Consequently every positive-order element of A agrees, modulo w^(s+1), with

    c*Z+sum_(j=1)^K c_j X^j.                            (9)

Only finitely many monomials of a formal series can affect this jet, so (9)
applies to the completed ring, not just to polynomial expressions in X,Z.

For m in W_inf multiply the difference between m/q and (9) by q. This gives

    m-c-sum_(j=1)^K c_j p^j/q^(j-1) = O(t^(-1)).

Taking polynomial parts proves (3). Formula (2) gives uniqueness. Also,
p^j/q^(j-1)-H_j=O(t^(-1)), so E_j=O(w^(s+1)). Since X^j,1/q and p/q all
belong to A, infinity membership is exactly (5). The finite local algebras
contain 1 and p, so finite membership is exactly (6).

Every element of the span in (3) has degree at most n. A polynomial in p of
degree at most n is affine-linear in p. This proves (7); linear independence
in (2) proves (8). QED.

## 3. The silence cone, including its boundary

**Corollary S.** For EVERY such pair with s>=2n,

    W_inf = W = span_C(1,p).                             (10)

Indeed 2a>=s, so K=1. In the boundary case s=2n the possible X^2 jet has
order s and is absorbed by Z in (9); it does not create a new direction.
The finite singularity conditions cannot enlarge W, and 1,p always survive.

Thus protected-family cyclicity is silent on the ENTIRE degree cone s>=2n,
irrespective of how many finite jets are computed. This is not a source
counterexample and does not undo closures obtained by other methods. It
refutes an attempted universal production of a protected non-shear direction
from degree, birationality, finite ordinary geometry, or increasing jet depth.

More generally any non-shear protected direction, after subtracting its unique
affine-linear p-part, has degree at most 2n-s. Useful directions require

    n < s < 2n.                                         (11)

## 4. The residual matrix has size independent of m'

Let c_inf be a certified infinity conductor exponent. Condition (5) needs
only the jets E_j modulo w^c_inf and the actual subalgebra A/(w^c_inf).
If c_inf<=s+1, all E_j belong to the conductor and the infinity test is
automatic. Otherwise only orders s+1,...,c_inf-1 can obstruct (5).
At finite Bad points use the full original conductor quotients T_P/A_P.

Equivalently, form the exact linear map

    B: C^(K-1) -> (C[[w]]/A) direct-sum sum_P(T_P/A_P),
    (c_j) |-> ([sum c_j E_j], ([sum c_j H_j]_P)_P).

All quotient spaces are finite-dimensional. Theorem D gives the exact formula

    W = span(1,p) direct-sum {sum c_j H_j : c in ker B},
    dim W = 2+dim ker B.                                (12)

Thus C/301 excludes the complete irreducible actual Keller support whenever
ker B is nonzero. Its remaining protected-rigid condition is injectivity of
THIS explicit map. The earlier shear count h_R is always exactly 2, so the
reviewed sufficient test simplifies to delta_bad<h_inf-2.

For total degrees n=m'*r and s=m'*s_0, the inequality j*a<s becomes

    j*(s_0-r)<s_0.

Therefore K=floor((s_0-1)/(s_0-r)) is independent of m'. For a fixed Chau
slope, even unbounded normalization multiplier m' leaves only K-1 candidate
non-shear directions to test. This is a finite dictionary of DIRECTIONS,
not a finite classification of curves, singularities or source cores.

In the whole band 3n/2<=s<2n, K=2: there is exactly one candidate
H_2=Pol(p^2/q). It either passes BOTH original local-algebra tests, giving
cyclicity by C/301, or the protected space is rigid. No further search over
arbitrary degree-<s directions is needed. As slopes approach one, K can grow
without bound; no all-degree finite-template theorem is asserted.

## 5. Sharp controls and a broad rigid family

For p=t^2, q=t^3+t the infinity germ is smooth, K=2 and H_2=t. The affine
curve has one ordinary node, so Bad is empty and W=span(1,p,t). This verifies
that the strict inequality in (11) cannot be strengthened to exclude all
such slopes. At the boundary p=t^2, q=t^4+t, birationality follows from
t=q-p^2; K=1 and W=span(1,p), as (10) requires.

At the noncoprime slope (4,6), the already certified controls are particularly
instructive. For p=t^4+t and q=t^6+t^5, H_2=t^2-t+1 passes the actual infinity
test. For the deepest q=t^6+(3/2)t^3, H_2=t^2 fails it. These are the SAME
one-dimensional residual matrix problem, with opposite outcomes; the
reviewed protected controls give their full certified conductor calculations.

For every k>=2 take

    p=t^2,    q=t^(2k+1)+t,
    Gamma: v^2=u*(u^k+1)^2.                             (13)

The map is finite and birational: t^2=u and t=v/(u^k+1) in the function field.
There are exactly k affine singularities, all ordinary nodes: u^k+1 has k
distinct nonzero roots, and at each the equation is a product of two smooth
transverse branches v=+/-sqrt(u)*(u^k+1). At u=0 the partial derivative with
respect to u is nonzero; the equations F=F_u=F_v=0 give no other singularity.
Thus Bad is empty. Nevertheless (10) gives W=span(1,p) for ALL k>=2.

This is an exact unbounded polynomial control to the inference
"protected rigidity forces heavy finite singularities or a deepest special
infinity stratum." These curves belong to an already closed ordinary sector;
they are not Keller sources or new source exclusions. The silence cone must
be routed to the other reviewed consumers rather than classified as heavy
solely because the protected space is rigid.

## 6. Remaining gap

Theorem D is elementary formal-series algebra. Its conditional topology
consumer is the separately reviewed C/298 and C/301, not a new import here.
The checker tests polynomial-part identities, certified local-ring controls,
the boundary coincidence, and deliberate too-long-dictionary mutations.
No finite computation proves the universal assertions above.

The remaining gap is exactly the geometric/source exclusion when B is
injective, particularly throughout s>=2n. An ordered actual-sheet corridor,
same-tube generation, or a different actual-source theorem is still needed.
This packet does not promote a universal coverage node or solve JC2.
