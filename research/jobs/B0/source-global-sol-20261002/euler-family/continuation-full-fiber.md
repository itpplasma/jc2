# Actual primitive Keller pencil: complete geometry and remaining one-zero bridge

2 October 2026. Bounded continuation. Peer primitivity consumed; no
further source-extension producer found. No inverse or graph promotion.

## Frozen actual inputs

Observed base HEAD: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full `git diff --binary HEAD` SHA-256, including staged changes:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(empty), measured before the candidate.

Untracked/input SHA-256 hashes frozen before this candidate:

* continuation-primitive-audit:
  `33f4d9d1d191951ab983b7fc34c76a342ee26a217c5fe8a255f8be01b0c6ebaf`.
* orbifold-fibers:
  `c8fd4a9c6ed2422778d1c76f15d0ccd5a3eab6c1faa6598a9f0b0048bbcabe5d`.
* whole-multiple-fibers:
  `e56eaab133272ce3d52b139c4b4cd9f3998669159735e0ca08d8ac31764dbb39`.
* all-positive-proof:
  `fb0a52c7a3b99c501a957bb1b33c00f968e7783e4b7712a59003a8903659a383`.
* weighted-euler-globalization/result:
  `3c4535b370b39bb371d4a110cdd995cf90ec137369e1a572e5d140eac16f3928`.
* mathematical-contract:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
* agent/rules:
  `d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2`.

Use EVERY actual P,Q in S=C[x,y], J(P,Q)=kappa!=0, centered at a target
point in the finite-etale open. Thus P=Q=0 has exactly mu retained points,
where mu=[C(x,y):C(P,Q)]. Let coprime integers 1<r<s and

    E=rP D_P+sQ D_Q, I=Q^r/P^s.

There are no source degree bounds, RNS restrictions, or additional source
genericity assumptions. Generic-fiber analysis below uses an auxiliary
parameter; it does not discard any actual Keller source.

## 1. Consume, do not re-audit, the new primitive adapter

The independent primitive audit establishes

    ker(E:C(x,y)→C(x,y))=C(I),
    C(I) relatively algebraically closed in C(x,y).

Its carrier is the convergent meromorphic germ at an actual retained
zero, where u=P,v=Q and I=v^r/u^s literally. This gives geometric generic
integrality of the ORIGINAL I-pencil. I itself is retained as the
primitive coordinate. The complete 0 and infinity members retain their
original source labels; no unrecorded Möbius relabeling occurs.

This removes the old connected-generic-fiber / primitive-marking adapter.
It does not assert irreducibility or affine connectedness of every
special nonzero member.

## 2. Complete whole-member geometry is already exhausted

P and Q are squarefree because their gradients never vanish. Coprimality
follows from the finite zero fiber. Therefore the complete I members
at 0 and infinity have multiplicity gcds EXACTLY r and s.

For EVERY t in C*, the complete polynomial T_t=Q^r-tP^s is reduced.
Away from P=Q=0, independence of dP,dQ makes dT_t nonzero on T_t=0.
At each retained base point, actual analytic coordinates P,Q give the
irreducible reduced cusp Q^r=tP^s. Hence every component multiplicity
is one, including in exceptional reducible members. No partial multiple
component exists at another value. Distinct affine components cannot
meet: intersections away from the base contradict smoothness, and a
base cusp has only one local branch.

Thus the whole-fiber orbifold restriction is satisfied exactly by the
original pair of coprime multiplicities r,s. It has no unused third
multiple value to contradict. Saturation d=P^(s-1)Q^(r-1) is already
assembled completely into these two members. Looking for another
repeated fiber or re-extracting a polynomial eigenpair adds no source
condition here: the actual P,Q already provide all of that data.

## 3. The source-faithful connected curve still has the exact missing boundary

Work over the geometric generic parameter beta (equivalently the
extension t=beta^r of the pencil base), and use the ORIGINAL normalization

    C=Spec S[z]/(P-z^r, Q-beta*z^s).

This ring is the finite normalization of the cusp pullback in its curve
field; it is not asserted finite over C[z]. The actual base-change map
z:C→A1_z is etale and quasi-finite, and the primitive adapter makes C
geometrically integral. Its function-field degree over z is mu.
At z=0 it has all mu retained points, unramified, with E(z)=z.
There is one local cusp branch per retained zero; no abstract b_z>1
issue remains in this literal carrier.

Let Cbar be its complete smooth projective model. Every point over
z=infinity is omitted. No point over z=0 is omitted: its mu simple
retained points already exhaust the degree-mu fiber. The only other
omitted points are the COMPLETE B_fin with z(p) in C*. Put

    e_p=ord_p(z-z(p)),
    I_fin=sum_(p in B_fin)(e_p-1),
    k_infty=# {p in Cbar:z(p)=infinity}.

Since z is etale on C, every finite ramification point lies in B_fin.
Complete Riemann-Hurwitz yields

    I_fin=2g(Cbar)-2+mu+k_infty >= mu-1.

This identity is recalled ONLY to state the first remaining bridge,
not promoted as a new source inequality. In particular, to force ONE
zero it would suffice to prove e_p=1 for EVERY p in B_fin. For that
consumer, excluding unramified finite-z holes is unnecessary. By contrast
analytic completeness of E would have to exclude those holes as well:
its time form is dz/z, which has finite-time exit at any omitted finite
nonzero z point, whether ramified or unramified.

## 4. Separate polynomiality is precisely the unused source-extension row

At every omitted finite-z point, P=z^r and Q=beta*z^s are regular units,
but at least one of the ORIGINAL x,y has a pole. If both were finite,
the equations would extend to a point of the actual closed affine curve
C, contradicting omission. Thus the required new mechanism is:

    P,Q in C[x,y], J=kappa, on the complete actual curve
      => no ramification at any boundary point where P,Q are units.

The extra primitivity/local-branch/aligned-member data do not prove this.
The SAME named Laurent control already satisfies them:

    P=1+x^(-n), Q=-x^(n+1)y/n, n>=2.

Its actual normalized cusp is t^n=z^r-1 with t=1/x. It is connected
and irreducible. At each finite missing point t=0,z^r=1,
ord_t(z-z0)=n. It has the original aligned 0/infinity marks and one
local branch at every retained center-zero. Its exact failed original
source row is P's pole at x=0. This is not a polynomial Keller source.
It falsifies no stronger claim that uses separate polynomiality of
BOTH original outputs to eliminate the displayed ramification.

No additional polynomial-source effect excluding those points was
derived in this bounded continuation. The complete-fiber result above
already leaves them untouched. A selected infinity chart, a monomial
leading corner, or a generic-fiber connectedness statement cannot remove
one of these actual missing places without a new source extension proof.

## Outcome and surviving suffix

Quantified gain consumed: the ORIGINAL actual I is primitive, so the
normalization of its geometric generic cusp pullback is connected and
has all mu retained local branches on ONE component. Original target
marks are preserved; the old Stein/marking obligation is removed.

No further zero-bound obligation was removed by the full-fiber geometry.
The first precise producer is the ramification-exclusion statement in
section 4. If proved, I_fin=0 => mu=1 => the existing polynomial inverse
consumer. Completeness requires a stronger boundary exclusion and is
not equated with local finiteness. Exceptional fixed pencil members
retain their complete factors; this generic analysis does not attach
its irreducibility to an exceptional literal RNS member.
