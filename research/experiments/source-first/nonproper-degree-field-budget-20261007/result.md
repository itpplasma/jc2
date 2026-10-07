# Nonproper curve degrees in the full source degree budget

2026-10-07. AUTHOR CANDIDATE, awaiting independent reconstruction. The original
source is one hypothetical noninvertible plane Keller map. This argument does
not assume the global-degree-field-slack packet or its Euler characteristic
formula. It reconstructs the norm degree budget directly and consumes Chau's
actual-source parametrization theorem. No priority claim is made for this
combination of classical inputs.

## Frontier, scope and before/after

Let F=(P,Q) on S=C[x,y], with J(P,Q)=kappa in C*, R=C[P,Q], L=C(x,y),
mu=[L:Frac R]>1, d=max(deg P,deg Q), and

    tau=d/gcd(deg P,deg Q).

Let r>=1 be the number of distinct irreducible components of the complete
nonproper value curve. The candidate conclusion is

    mu <= d-1-r*tau*ceil(3/tau).                         (T)

In particular mu<=d-4. If tau=2 then mu<=d-1-4r; if tau>=3 then
mu<=d-1-r*tau. Distinct target components and distinct primes upstairs are
different indices throughout.

FIRST UNPROVED IMPLICATION under review: the divisor of the norm of a generic
source affine line produces the exact full degree budget (1), and the SAME
Jacobian makes each target-infinity coordinate pole exceed its ramification.
The later use of parametrization must account for nonbirational parameters.

BEFORE: the current author global slack permits mu=d-3 and gives stronger gaps
only on selected profiles. AFTER, if reconstructed: every such maximal profile
is excluded, and the number and parametrized degrees of all nonproper components
give the explicit stronger bound (T). Positive-pole source descent remains a
separate reviewed restriction. Nothing excludes arbitrary smaller mu or larger d.

Nearest related inputs: `global-degree-field-slack-20261007/result.md`,
`docs/target-coordinate-minimum.md`, CHAU04-T1 and DERIVED-NOGRAPH in the
statement ledger. The last is author-only and assumes nondividing degrees;
it is not used. The polynomial-parametrization correction below uses field
degrees instead of assuming Chau's displayed parameter is proper.

## 1. Exact norm degree budget

Zariski's main theorem puts the actual etale source as a dense open subset
of Y=Spec(A), where A is the full finite normalization of R in L. Normalize
the target projective plane in L to obtain a normal projective surface Ybar
finite over P2. Its affine target chart is precisely Y.
The source open is proper in Y: otherwise F is finite etale, hence a trivial
connected cover of the simply connected complex plane A2, contradicting mu>1.
Its complement has a curve component. If it had only codimension-two support,
normal Hartogs extension would give A=S, making the open immersion an
isomorphism. Thus r>=1. Divisor accounting does not assume isolated deleted
points absent; such points have no contribution to a principal divisor.

Let E_i be ALL affine missing height-one primes, with target image Gamma(i),
residue degree f_i, and M_i=max(0,-v_i(x),-v_i(y)). Every M_i is positive:
otherwise the DVR contains S, its generic source inverse extends to Spec(S),
and separatedness puts E_i in the source open, contrary to its marking.

Let W_j be ALL primes over the target line at infinity, with ramification
e_j, residue degree F_j, and source coordinate pole m_j. At least one source
coordinate is polar there, since P,Q are polynomial in them and the target
coordinates are polar. Choose a generic constant linear source frame avoiding
leading cancellation at all these finitely many primes. The quantities M_i,
m_j and both ordinary output degrees are unchanged.

For a generic source affine line ell={h=0}, h=ax+by+c, its image curve has
degree d and F|ell is generically injective. To prove the latter, the variety
of distinct pairs (z,w) with F(z)=F(w) has dimension at most two: projection
to z has finite fibers, since F is etale and quasi-finite. Each distinct pair
determines one affine line through it. Generic fibers of the resulting map
to the two-dimensional space of affine lines are empty or zero dimensional,
hence finite. Thus generic ell has only finitely many collision pairs.
Its polynomial parametrization has maximum degree d and no projective base
point, giving image degree d by generic injectivity.

The divisor of N=Norm_(L/Frac R)(h) on the affine target has one simple zero
on that image curve and pole order sum_{i:Gamma(i)=Gamma} M_i f_i on each
missing target image Gamma. There are no other finite zeros or poles: on the
source h vanishes only on ell; at every missing prime its valuation is -M_i.
Generic ell avoids coincidence of its image with a missing target component.
Norm divisors push forward valuations with residue degrees.

Write the rational norm as its image-curve equation divided by these target
equations with their indicated powers, up to a nonzero constant. Its order
at the target line at infinity is therefore -d+sum_i M_i f_i deg Gamma(i).
Computing that same order upstairs gives -sum_j m_j F_j. Consequently

    d = S + sum_j m_j F_j,
    S = sum_i M_i f_i deg Gamma(i).                       (1)

The generic target-infinity DVR also gives

    mu=sum_j e_j F_j.                                    (2)

These statements use the complete finite normalization, not a selected chart.

## 2. The source volume pays a positive infinity excess

Swap outputs if necessary so deg P=d. At the generic target-infinity point use
u=1/P and z=Q/P. The target form is -u^(-3) du wedge dz. At W_j, finite
separability in characteristic zero and u of order e_j give

    v_(W_j)(dx wedge dy) = -2e_j-1.                      (3)

Here the SAME constant nonzero Jacobian identifies the source and target forms.
In the generic linear source frame both coordinates have order -m_j. Their
wedge has order at least -2m_j-1; hence m_j>=e_j.

If equality holds, their leading coefficient ratio must have nonzero residue
derivative, since the wedge has exactly order -2m_j-1. Thus W_j is centered at
the generic point of the source line at infinity in the source P2. On L=C(x,y)
its normalized valuation is that line valuation: the source line DVR has the
same fraction field, so any dominating normalized valuation coincides with it.
In particular m_j=1. But then e_j=-v_(W_j)(P)=deg P=d, contradicting equality
unless d=1. A degree-one Keller map is an affine automorphism and is outside
mu>1. Therefore m_j>=e_j+1 for every j.

Define eta=sum_j F_j(m_j-e_j). Equations (1),(2) yield

    d=mu+eta+S,       eta>=sum_j F_j>=1.                 (4)

No normal ramification index at an affine missing prime is assumed greater
than one. This infinity calculation is separate from those affine indices.

## 3. Parametrization degrees, without a proper-parameter assumption

Primary input: Nguyen Van Chau, *Note on the Jacobian condition and the
non-proper value set*, Ann. Polon. Math. 84 (2004), Theorem 1, pp.203–204,
`literature/chau-2004.pdf`, DOI 10.4064/ap84-3-2; CHAU04-T1 in our ledger.
The theorem statement was reread in the local primary PDF. Its printed
Corollary 1 coefficient formula is not used.

After a generic linear source change, the two degrees equal their y-degrees,
with constant nonzero leading y-coefficients. Put a=deg P/g, b=deg Q/g,
g=gcd(deg P,deg Q), so gcd(a,b)=1 and max(a,b)=tau. The theorem supplies
for every Gamma a polynomial parameter with coordinate degrees n*a,n*b,
n>=1. Let h be its generic field degree over C(Gamma). The tower of function
fields shows h divides both n*a and n*b, so h divides n. Homogenizing this
polynomial parameter gives a base-point-free P1 map of degree n*tau. Its
generic degree is h, hence

    deg Gamma=(n/h)*tau in tau*Z_(>0).                   (5)

This does not assume birationality of the displayed parameter.

## 4. Low-degree components consume the constant-Jacobian hypothesis

No component can lie in a fiber of a polynomial target coordinate H. If it did,
compose F with an actual polynomial target automorphism having H as one output.
Its constant Jacobian, source S, ring R and full normalization are transported
unchanged. Nonproper components are transported because that automorphism and
its inverse are proper homeomorphisms. Chau's theorem applied in a generic
linear source frame gives positive degree for BOTH coordinates of the
transformed component, contrary to constant H there.

An affine line is a coordinate fiber. An irreducible affine conic over C is,
after an affine change, either a parabola, also a polynomial coordinate fiber,
or xy=c with c!=0. In the latter case a polynomial parametrization would give
two polynomials whose product is c, making both constant. Thus that conic is
also impossible. These elementary quadratic normal forms need no general
curve rectification theorem. Every Gamma therefore has degree at least three.

Combining with (5), put B_tau=tau*ceil(3/tau). Then deg Gamma>=B_tau. Every
distinct nonproper component has at least one missing E_i over it; M_i,f_i>=1.
Thus S>=r B_tau. Equation (4) proves (T). It also gives the retained exact data

    S in tau*Z,       mu+eta congruent to 0 modulo tau.   (6)

## 5. Controls, provenance and remaining gap

The cheap falsifier is the actual field-degree-two non-Keller map
G=s+s^2 y, H=y, in source coordinates X=s+y^2,Y=y. Its full finite normalizer
is C[g,y,w]/(w^2+w-gy). The missing line is y=0,w=-1; its target image is a
line. For generic source ell={X-aY-b=0}, the norm is -R(g,y)/y, where
R=g+C-y C^2 and C=y^2-a y-b. Here d=5,mu=2,S=1,eta=2 obey (4), but the
nonproper-degree step fails exactly because J=1+2sy is nonconstant. The actual
full map, normalizer and retained critical curve are kept together.

Arbitrary-degree two-shear automorphisms have explicit polynomial inverses,
mu=1 and empty nonproper locus, so they are outside (T)'s hypotheses. Finite
regressions test these controls and the norm calculation; they do not prove
the universal source geometry or Chau's theorem.

This is a stricter unconditional restriction if independently reconstructed,
not an inverse consumer. Smaller mu and larger d still survive. The argument
does not produce an upper bound on source degree, a regular boundary connection,
or interpolation row-tail bounds. Those would require new source-forced input.
The OpenAI proof-design lesson used here is dependency minimization: exact
norm accounting and one degree obstruction replace a sharper local estimate.
