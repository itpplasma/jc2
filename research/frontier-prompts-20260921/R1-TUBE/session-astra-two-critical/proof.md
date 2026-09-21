# Canonical R1 need not saturate projection ramification

2026-09-21. AUTHOR-PROOF / exact countercontrol, independent review pending.
Lane: R1-TUBE/session-astra-two-critical. This file is not a proof of the universal R1 producer. Its positive repair is developed separately in this lane.

## 1. Claim, quantifiers and scope

There exists a finite birational polynomial normalization of an irreducible affine curve, with monic coprime coordinate degrees 2 <= r < s, with only ordinary nodes and unibranch singularities, whose FULL canonical degree-<s conductor-direction space equals the shear space, but whose lower-degree coordinate has smooth critical points.

Explicitly, over C put

    p(t)=t^4+t^3+t^2,       q(t)=t^5+t^4/2.

The image C has exactly one A6 point and three ordinary nodes. Its canonical space is

    L0 = span_C(1,p) = C[p] intersect C[t]_{<=4}.

There are exactly two smooth simple critical points of p on C.

Thus the implication 'canonical R1 implies that all finite p-ramification is supported at bad unibranch points' is FALSE as a statement about polynomial curves. No polynomial Keller map having C as its complete nonproper divisor is constructed. In particular this is neither a JC2 counterexample nor a falsifier of existential actual-source tube generation. The premise of being an actual Keller nonproper divisor is deliberately NOT asserted.

The definition of L0 is the one in C/canonical-parallel-slice-rigidity-20260921.md: impose the full completed local algebras at finite nonnodes, resolve the ordinary nodes, and intersect with polynomials of degree <=s-1. It is not replaced by a numerical conductor inequality.

## 2. Finite birational normalization

The equation p=t^4+t^3+t^2 makes t integral over C[p], hence over C[p,q]. Let e=[C(t):C(p,q)]. By the tower law e divides both [C(t):C(p)]=4 and [C(t):C(q)]=5. Hence e=1. The finite map A1 -> C is therefore its normalization. Irreducibility is immediate from the integral image of A1.

The derivatives are

    p'=t(4t^2+3t+2),       q'=t^3(5t+2),       gcd(p',q')=t.

Only t=0 can be a nonimmersive normalization point. It has no other preimage in C: q(t)=0 gives t=0 or t=-1/2, whereas p(-1/2)=3/16 != p(0).

## 3. The full A6 local algebra and canonical rigidity

Set u=t sqrt(1+t+t^2), with square root having constant term 1. This is a convergent invertible local parameter, and p=u^2. Direct expansion gives

    q - p^2/2 + 3p^3/2 = (7/2)t^7 + O(t^8).

Thus, in the parameter u, after subtracting its even part (a convergent power series in p), q has first odd term of order 7, with nonzero coefficient. Write it as u^7 v(u^2), with v(0) != 0. Dividing by the unit v(p) proves that the completed local algebra is exactly

    A = C[[u^2,u^7]].

Its value semigroup is <2,7>. The gaps are 1,3,5 and the conductor is u^6 C[[u]]=t^6 C[[t]]. This is the A6 branch; no higher-type assumption is being made from a finite jet alone. The parity/unit argument proves equality of the entire completed algebra.

Modulo t^6, its image is the three-dimensional space spanned by 1,p,p^2. Indeed q=p^2/2 modulo t^6, and every monomial in p,q of order below 6 is in this span. Conversely the conductor contains every series of order >=6, so these three residue classes characterize membership in A.

For a polynomial m of degree <=4, membership requires

    m = a + b p + c p^2  (mod t^6).

But p^2=t^4+2t^5 modulo t^6. The t^5 coefficient of m is zero, and those of 1,p are zero, so 2c=0. Thus m=a+bp. Once Section 4 has excluded every other nonnodal finite singularity, this proves the FULL canonical condition L0=span(1,p), not only a local necessary condition. The shear space in degree <=4 is also span(1,p).

The conductor t^5 row is essential: deleting it would admit an erroneous extra direction. This is one of the executed mutations in the checker.

## 4. Exact exhaustion and ordinary transversality of the other singularities

Let

    P(t,u)=(p(t)-p(u))/(t-u),
    Q(t,u)=(q(t)-q(u))/(t-u).

These are polynomials. Exact elimination gives

    Res_u(P,Q) = t^6 D(t)/8,
    D=8t^6+24t^5+44t^4+60t^3+62t^2+42t+21.

The polynomial D is squarefree and D(0)=21. For its roots put

    A(t)=2t^4+2t^3+2t^2+3,
    B(t)=4t^4+5t^3+3t^2+3t,
    u=-B(t)/A(t).

The exact subresultant/lexicographic elimination computation gives a unique partner at each root of D. It can be checked without approximating a root: A is a unit modulo D; substitution of -B/A makes both P and Q zero modulo D; the lexicographic Groebner basis of (P,Q), with u first, has two elements, one linear in u and the other a nonzero scalar multiple of t^6 D. Further,

    gcd(D,A)=gcd(D,tA+B)=1.

Thus the six roots of D have distinct partners, different from themselves. For transversality substitute u=-B/A in

    J(t,u)=p'(t)q'(u)-q'(t)p'(u).

Both the resulting denominator and numerator are coprime to D. Therefore all these pairs are transverse immersed branches. Uniqueness of the partner excludes triple or higher multiple-image points. The six nonzero normalization parameters form three pairs and yield exactly three distinct ordinary nodes.

Every multiple-image point must occur in the divided-difference resultant, and every nonimmersive point was already found by gcd(p',q'). Hence the list A6 + three nodes exhausts all finite singularities. This is an exact finite elimination for this specified curve, not a finite enumeration claimed to exhaust all R1 degrees.

## 5. The two genuinely smooth folds

Let E(t)=4t^2+3t+2. Its discriminant is -23, so it has two distinct nonzero roots. Exact gcd tests give

    gcd(E,q')=gcd(E,D)=gcd(E,p'')=1.

At each root of E the image is therefore smooth, there is no second normalization preimage, and p has nondegenerate ramification. In the local coordinate given by q-q(t0), the first nonzero term of p-p(t0) is quadratic. These are actual simple smooth projection tangencies, not singular local groups.

The p-ramification carried by the A6 parameter has multiplicity 1, while the total finite p-ramification has multiplicity r-1=3. This proves the claim of Section 1.

## 6. Serious repair target, without a false promotion

The other coordinate has the special shape

    q=t^4(t+1/2),       q'=t^3(5t+2).

There is one cluster of four normalization roots over q=0 and a single other critical point t=-2/5, with q=8/3125. After scaling t, this is Q_n=t^(n-1)(t+1), n=5. The repair is to exploit this actual polynomial projection rather than infer ramification saturation from R1.

The proposed all-degree class consists of (p,Q_n), with monic 2<=deg(p)<n, gcd(deg(p),n)=1, one bad unibranch point at t=0 and only ordinary nodes elsewhere, with the other Q_n-critical point smooth. The intended proof first constructs a real member in each fixed Puiseux-characteristic coefficient stratum, preserving infinity and the marked complement pair, then proves actual local generation through the single outside-root fold. Neither of those steps follows just from the count of critical points.

C/280 section 5 supplies the disk-overlap consumer only when its vanishing arc, based stems and actual overlap are established. C/295 forbids replacing this with an arbitrary ramification tree. The real/complex transport and the actual based generation proof must be written and checked separately; this file does not claim them.

## 7. Reproducibility and review boundary

The accompanying `check_r1_smooth_folds.py` uses exact QQ arithmetic, resultants, gcds, ranks and a lexicographic Groebner basis. It has been executed with Python 3.13.5 and SymPy 1.14.0, followed by py_compile. Its successful revision has SHA-256 702c7e1d386e65559db0ed9bdadd07a92cb0c78ba451c41d9f76390bbf87d1ec.

Five negative mutations were detected: changed D constant; false vanishing of q' on E; dropped conductor t^5 row; added t^3 to q while retaining the A6 assertion; admitted t^4 as a canonical direction. The checker does not certify topology, source realization or universal tube generation.

Repository definition dependencies were read at 41532917e118acf92b36458a76da0586e16f6b2e / 9bb6e5951cd4a5c24a2dcc872dfa319e6d46c697. Their unchanged status through 1152a77be530d514fde106d032ce84d59143a93a was checked by compare. Immediately before this file's write main was dcb0c686abcd36ac18d833fa73f86d7b2322b577; its intervening changes are disjoint T123/review work. Canonical source: blob 6e7760331372dcd0e8dad6c267271c5a9da167f2. C/284: 5b6ef6cfd829196cf6b0be27109cab67eb2967c1. C/285: 3a7fc90f2db6bde6ed054361d7d7de2bfe991e02. C/295: 3ba4fa73a42279f9e3b3f43ea5e2accc613d7151. C/296: 8b35f8c380f384b78824efeb5f50b0a66b847153.

No independent review has been performed in this session. AUTHOR-PROOF is not REVIEWED. The parent universal R1 producer and full JC2 stay OPEN.
