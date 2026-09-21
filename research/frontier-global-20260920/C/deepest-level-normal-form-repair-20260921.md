# Deepest-level normal form: correction and exact countercontrols

Author: GPT-6 Astra Pro, 21 September 2026.
Status: AUTHOR-REPAIR; independent review pending.
Consumer: Fable's deep-special-infinity lane. This additive assist preserves
its ownership and does not replace an actively edited source file.

Frozen source: research/unblock-round-20260920/torsion/42-deepest-special-infinity-normal-form.md
at c98bfa88725045a932c818320cd9f08effd9bd5b, blob
ce78345cbafd0d89a8bed18c66809bf59f3c750d. Refreshed through
651d7cc3b46334b8b75f4071493475db98a9459f; that source is unchanged.

## 1. Correct normalized theorem

Keep r>=2, s>r, gcd(r,s)=1, m'>=2, N=m'*r, M=m'*s, monic p of degree N,
and the formal monic branch w=p^(1/r) at parameter infinity. The deepest
level is exactly

    q=Pol_(>=1)(Q(w))+c,
    Q(w)=w^s+sum_(j=1)^(s-1) a_j*w^j,  Q(0)=0.             (NF)

The normalized pair (Q,c) is unique. For fixed p and monic q the affine
dimension is s, NOT s+1.

Proof: in z=p^(1/N), the allowed positive exponents are precisely m'*j,
1<=j<=s, with coefficient one at M. They give Q(w), with Q(0)=0. The
remaining Laurent series has degree <=0 in z and in xi, because
z=xi+O(1). Taking positive xi-parts proves (NF). Conversely the discarded
nonpositive xi-part remains nonpositive in z, proving the level equations.
The directions Pol_(>=1)(w^j), 1<=j<=s-1, have distinct positive degrees
m'*j. Along with the constant direction they are C-linearly independent.
This proves uniqueness and dimension s. Without Q(0)=0, replacing Q by
Q+lambda leaves its positive part unchanged, refuting unnormalized
uniqueness. The codimension M-s agrees with the number of linear equations
in the M-dimensional space of MONIC q.

## 2. A non-birational member with p not an exact power

Set r=2, s=3, m'=2 and

    p=t^4+t^2,
    q=t^6+(3/2)t^4+(3/8)t^2.

The monic formal expansion is

    p^(3/2)=t^6+(3/2)t^4+(3/8)t^2-1/16+(3/128)t^(-2)+... .

Thus (NF) holds with Q(w)=w^3 and c=0. But p is not a square: its factors
are t^2*(t^2+1), with simple roots +/-i. Nevertheless both p and q factor
through g=t^2, and exactly

    gcd_(C(t)[T])(p(T)-p(t),q(T)-q(t))=T^2-t^2.

Hence [C(t):C(p,q)]=2. This disproves the claimed non-birational-locus
classification {p=g^r}, and the inference that p not an exact r-th power
makes every deepest-level member birational. The sufficient condition
p=g^r remains valid, but the asserted codimension of the WHOLE locus is
not established by it.

A correct exact test is

    [C(t):C(p,q)]
      =deg_T gcd_(C(t)[T])(p(T)-p(t),q(T)-q(t)).              (BF)

Indeed every common root defines a C(p,q)-embedding of C(t), and conversely
every embedding sends t to a common root. Such a root is transcendental
over C since its p-value is p(t). Characteristic-zero separability gives
exactly the extension-degree number of roots. This proves (BF), not a
classification of all possible polynomial common right factors.

## 3. Correct contact degree, with a strict birational control

Define F_Q(u,v)=prod_(zeta^r=1)(v-Q(zeta*u^(1/r))). Put R=q-Q(w).
If R!=0 has Laurent degree delta<=0 in xi, coprimality of r and s makes
every other factor have degree M with nonzero leading coefficient. Thus

    deg_xi F_Q(p,q)=(r-1)*M+delta <= (r-1)*M.               (CD)

Equality requires delta=0. If R=0 identically, F_Q(p,q)=0 and its finite
polynomial degree cannot be substituted. Cancelling the Laurent constant
by choosing c can make (CD) strict. The printed fixed contact-deficit
equality does not follow from an upper bound on the first factor's degree.

A birational, indecomposable-p control is

    p=t^4+t,
    q=t^6+(3/2)t^3+3/8,
    p^(3/2)=t^6+(3/2)t^3+3/8-(1/16)t^(-3)+...,
    q^2-p^3=(1/8)t^3+9/64.

The contact degree is 3, not (r-1)*M=6. The exact generic-fibre gcd has
degree one. The quartic p is indecomposable: after normalizing the inner
quadratic to t^2+a*t+b in a putative quadratic composition, its cubic
coefficient forces a=0, making the composition even, contrary to the
linear term of t^4+t. Thus neither birationality nor indecomposable p
repairs the stated contact equality.

## 4. The actual projection degree is N=m'*r, not r

C(t) has degree N over K=C(p). The r directions

    1, Pol_(>=1)(w), ..., Pol_(>=1)(w^(r-1))

are K-independent: after clearing denominators their leading degrees are
distinct modulo N. This proves rank AT LEAST r, not full rank N, and not
an upper bound r. It cannot by itself establish the N-sheet pair/triple
certificate. More directions may increase that rank.

Use p=t^4+t and q0=t^6+(3/2)t^3. The monic fixed-p deepest direction
space is L0=span_C(1,t^2,p), whose K-span has rank 2 while N=4. On the
squarefree fibre p=0, the three nonzero roots satisfy t^3=-1. Each has
p=0 and q0=-1/2. Evaluation of L=q0+L0 on this triple therefore has rank
exactly 2, not 3. The fibre is squarefree since gcd(p,p')=1. This refutes
the every-squarefree-fibre triple claim even for indecomposable p.

That fibre is special for the curve projection. This control does NOT
refute a correctly formulated GENERIC-fibre certificate or generic
cyclicity theorem. It refutes the given deduction and universal fibre
claim. In particular r=2 does not remove triple conditions on an actual
N=2m'>=4 point fibre. A two-line argument is not an N-puncture argument.

## 5. Required consumer boundary

Retain normalized (NF), dimension s, and corrected (CD). Remove the false
exact-power classification. Establish (P) and (T) on the actual N conjugates
at a generic p-fibre, and independently retain the universal-family to
actual-member adapter. Special finite-singularity strata do not inherit a
generic group's conclusion merely by lying in this affine family.

C/267's reviewed one-fibre source theorem is available whenever a genuine
rank-two argument supplies a nonconstant POLYNOMIAL twist for the actual
complete member. Use that direct consumer rather than an unsupported
cyclicity/filling invariant. It has not been shown that all deepest-level
members supply such a twist. General special affine strata and decomposable
p remain outside the corrected result. This is not a JC2 closure.

## 6. Executed controls

The companion check_deepest_level_repairs_20260921.py was executed locally:

    python /mnt/data/jc2-r2-source/check_deepest_level_repairs_20260921.py

Exit zero:

    PASS: 19 exact assertions
    Python 3.13.5; SymPy 1.14.0
    checker_sha256=ae6a81df05e32311ca068dd677570b5f09b7210999794df86a3f09d41d55dde8
    Scope: exact algebraic falsifiers and normal-form controls; no universal group conclusion.

The elementary proofs above supply the general repaired statements; the
script checks the named controls, not universal topology. No independent
review, repository-wide gate, or Lean execution is claimed for this packet.
It must accompany use of the frozen torsion/42 assertions. Proposed intake:
C_20260921_DEEPEST_LEVEL_EXACT_CONTROLS, AUTHOR-REPAIR, review pending;
keep the universal deep-special-infinity node OPEN.
