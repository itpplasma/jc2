# Independent proof audit: conductor certificate dichotomy

## Verdict

**VERDICT: PASS, with the member-transfer and source conclusions explicitly
conditional as written.** I found no invalid bridge in Theorem D, the
stronger universal delta threshold, or the stated rank-two/canonical-source
composition. The generic-rank argument works with primitivity plus
transitivity on *unordered* triples; ordered 3-transitivity is not being
silently used. The decomposable degree-four control correctly shows why
primitivity cannot be dropped.

Frozen theorem:

    research/frontier-global-20260920/C/conductor-certificate-dichotomy-20260921.md
    SHA-256 9d3afe494d0810cf86c42fc85923788094a15d4c7b7f9e1560d3dc89f0f38da0

Key frozen inputs read:

    C/268 conductor collapse                 b2e2ea8aee660f9907833bbc52f1b91db97049c07c1703fc3a262854f59d55a6
    C/268 independent review                 9e4d54197d67f71d2ea8dd81085f1068ec61327faeb4027804d5f01415240925
    C/264 universal certificate review       37dab2af0be73656a48105d6041da168e767b67d9d19dd1f9b747984aeb27938
    C/265 local-profile review               1ccdabd1e977ee59efee895ddeac75c9939eda718d99e879a1596d779c4ccc73
    C/266 member-composition review          41337852e8fa8fed1c18c0f53333e5b55d41bcbdbba2eb44895f9e4e1ab1d07b
    C/193--194 repaired slice criterion      07d7341739c1bee37abdf67acc1447646f01da3eca2ec0fe53cbd910026108b9

## 1. Generic-fibre certificate dichotomy

Let (R=C[p]), (K=C(p)), and let (L_0) be the canonical conductor
space. Constants and all (U(p)) of (t)-degree below (s) lie in (L_0),
so

    R intersect C[t]_(<=s-1) subset L0.

The pair and triple bad loci on the ordered-root covers are closed. The root
covers are finite over the squarefree base, so their images are closed there;
there are only finitely many pairs/triples. Thus a certificate condition is
open and it is legitimate to test it at the geometric generic fibre.

Assume the monodromy (G) of (p) is primitive and transitive on unordered
three-subsets of a generic fibre.

### Pair separation

If pair separation fails generically, define (i\sim j) when

    m(t_i)=m(t_j) for every m in L0.

This is a (G)-invariant equivalence relation: continuation permutes the
roots while each fixed polynomial (m) remains the same single-valued
function. A failed pair makes the relation nontrivial, so primitivity makes
it universal. Hence every (m\in L_0) is constant on a generic fibre of
(p), and therefore (m\in K). Since (m\in C[t]) is integral over the
integrally closed (R), (m\in R). The reverse inclusion above gives

    L0 = R intersect C[t]_(<=s-1).

Conversely this rigid space is constant on every (p)-fibre, so pair
separation fails everywhere. No Galois or ordered-transitivity assertion is
needed in this step.

### Triple rank

If the triple condition fails generically, rank deficiency is unchanged by
reordering the three rows. Unordered-triple transitivity therefore makes
every three-row evaluation submatrix have rank at most two. A matrix has
rank at least three only if some three rows have rank three, so the entire
evaluation matrix has rank at most two.

For the separable generic extension,

    C(t) tensor_K Kbar ~= Kbar^r,

and evaluation identifies the rank of this matrix with

    dim_K span_K(L).

The affine set (L=q+L_0) has (1,q) in its (K)-span, and these are
(K)-independent because (C(p,q)=C(t)) and (r\ge3). Thus rank at most
two puts (L_0\subset K+Kq). The reviewed C/268 theorem gives the stronger

    L0 subset R+Rq.

If (U(p)+V(p)q) has degree below (s) and (V\ne0), its two possible
leading degrees are congruent to (0) and s mod r, respectively. Since
(r\nmid s), they cannot cancel and the (Vq) term has degree at least
(s). Hence (V=0), and again

    L0 = R intersect C[t]_(<=s-1).

Therefore a nonrigid (L_0) satisfies both generic pair separation and
generic triple rank. The repaired C/193--194 criterion then supplies one
common ((m,q_0)) after avoiding the finite closed pair/triple loci and a
finite exceptional set of base values. This proves Theorem D. The argument
does not replace unordered triples by ordered 3-transitivity.

## 2. Codimension and the stronger threshold

For each non-nodal finite singularity, the conductor quotient
(T_P/\widehat A_P) has dimension δ_P. CRT on the distinct normalization
parameters makes the finite jet map

    C[t] -> direct_sum_(P non-nodal) T_P/Ahat_P

surjective, with kernel (I). Consequently, as vector spaces (not as an
ideal quotient),

    dim_C(C[t]/I) = delta_bad.

Restricting to the (s)-dimensional space of polynomials of degree at most
(s-1) gives

    dim_C L0 >= s-delta_bad.

The shear space has dimension

    dim_C(R intersect C[t]_(<=s-1)) = 1+floor((s-1)/r).

If

    delta_bad < s-1-floor((s-1)/r),

then (L_0) is strictly larger than the shear space and Theorem D gives a
certificate. The contrapositive rigid alternative is exactly

    delta_bad >= b(r,s)=s-1-floor((s-1)/r).

This is a constraint on the canonical conductor family, not an exhaustion
of analytic singularity types or positions.

## 3. Universal complement and the member boundary

The universal (Y_L) statement is correctly separated from the particular
member statement. The resultant is monic in (v), the root-incidence image
is finite and irreducible, and the certificate line gives a generic vertical
fibre whose line arrangement has distinct slopes and no triple concurrence.
The repaired C/193--194 condition is exactly what is needed here; the old
triple-rank-only criterion is not being reused.

The monic fibre-surjection argument is on the full affine base
(L\times C_u): a positive root-bound section exists globally, and restoring
each discriminant component kills base loops by vertical meridians. Hattori
on the certificate arrangement makes the universal group abelian; the
irreducible reduced resultant support has (H_1=Z), and a positive smooth
meridian maps to (1). Hence

    pi_1(Y_L) = Z.

This does not transfer to a physical curve merely because it belongs to the
same affine family. The theorem correctly requires the separate marked
member-transfer isomorphism (MT). The reviewed C/265 local profile and C/266
composition support (MT) only at their fixed-profile/coprime-degree scope;
the present note does not broaden that scope or silently promote it.

For an actual Keller map, the further source conclusion is likewise scoped:
the whole complete reduced nonproper divisor must be the curve, its
normalization must be the stated (A^1), and the actual source interface is
needed. Under MT, a cyclic complement is excluded by the retained smooth
preimage/meridian-fixed-sheet argument: the marked meridian is a primitive
generator, whereas a transitive cyclic action of degree (>1) has no fixed
point for that generator. This is not a universal JC2 statement.

## 4. Countercontrol and edge cases

The (r=4) example (p=t^4-2t^2, q=t^5) is a valid control. Its
non-nodal (A_4) point and four transverse nodes give

    I={f: [t]f=[t^3]f=0},
    L0=span(1,t^2,t^4),

which is larger than (span(1,p)), but every direction is even and fails to
separate the (t,-t) pair. Its (R)-module has rank three, and (p) is
decomposable through (t^2). Thus primitivity is genuinely used; the
example does not assert a nonabelian complement or a Keller realization.

For (r=3), transitivity implies primitivity and the unique unordered triple
condition is vacuous beyond its rank test. For (r=4), unordered triples
are complements of points, so their transitivity is weaker than ordered
3-transitivity exactly as claimed. The rigid case remains open in both.

## Conditional suffix and reopening

Theorem D and the universal part of B pass at the stated monodromy and
canonical-conductor scope. The particular-curve inequality and any actual
Keller exclusion remain conditional on MT, coprime/fixed-infinity profile,
and the complete actual-source hypotheses. No claim is made for noncoprime
special infinity, nonlinear/exact-type families, nonprimitive monodromy,
reducible supports, or unreviewed template production.

Reopen if (L_0) is not G-stable as a polynomial space, if unordered-triple
transitivity is replaced by a weaker condition, if the C/268 rank-to-rigid
degree step is used with (r\mid s), or if MT is applied outside its reviewed
fixed-profile affine closure. No repository or authoritative file was edited.
