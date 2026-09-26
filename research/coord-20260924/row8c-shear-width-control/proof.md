# Marked source shears inflate entire width while preserving the split source

2026-09-24. AUTHOR-PROOF; fresh independent review required.
Owner: row8c_actual_adapter. Conditional orbit control; no split Keller
source is asserted to exist.

## 1. Exact implication retired

ASSUME one actual polynomial Keller pair F=(P,Q) on the original plane
satisfies the reviewed literal first-free split chart

    t=xy, B=x^3y^2, E: B=1+ts,
    M0: s=tw, M1: s=1+tw,

with exact E poles (2,3), leading P coefficient [s(s-1)]^2, and the complete
same-target-coordinate active projection hypothesis n_P>=2. Thus the two
actual primes are e=3,f=1 with their reviewed (2,3) restrictions. Retain
any stated exact D0 pole/leading data as well, when present.

For every integer N>=1 precompose by the polynomial source automorphism

    sigma_N(x,y)=(x+y^N,y), F_N=F composed with sigma_N.

Then F_N is an actual polynomial Keller pair with the SAME complete target
nonproper divisor and active support, the same finite cover up to the
source isomorphism, and the same two marked split primes and restrictions.
All fixed finite D0/E/M0/M1 jets agree for sufficiently large N.
Nevertheless the entire original-coordinate width W(P_N) tends to infinity.
The width of Q_N does so too.

Consequently, conditional on existence of one such source, no finite upper
bound on W(P) in ARBITRARY marked source coordinates follows from the
literal split carrier, the two primes, their target/cover data, full
polynomiality and J, even supplemented by any fixed finite jets in those
charts. This does not refute a bound after a justified reduced-coordinate
normalization, or show the hypothetical class is nonempty.

The exact width/capacity formulas are in Section 4. Capacity stabilizes;
it is not claimed to grow. Other primes' xy-sign sectors can change.

## 2. Polynomial source and finite-normalizer preservation

sigma_N has inverse (x-y^N,y) and Jacobian one. Thus P_N,Q_N are polynomials
on the ENTIRE source plane and J(P_N,Q_N)=J(P,Q). This is an all-order
identity, not a finite-jet repair. It supplies an actual mate whenever the
assumed pair has one.

The source automorphism induces an isomorphism between the function fields
of F_N and F over the SAME target field. Integral closure is preserved by
this field isomorphism, giving an isomorphism Y_N->Y of their finite target
normalizers. On their original affine-plane opens it is sigma_N. It follows
that every retained/missing prime, residue degree, ramification index,
complete target component, target monodromy action and active/inactive
marking is preserved. In particular the complete n_P>=2 premise is unchanged:
P here labels the same target coordinate, not a changed projection.
The correspondence preserves whether M0,M1 have the same or distinct image.

We next verify that it is precisely the REQUIRED split-prime correspondence,
not an unmarked isomorphism followed by a relabeling.

## 3. Exact boundary lift and first-exceptional identity

Let L=3N+2 and epsilon=t^L/B^(N+1). Pulling the OLD original coordinates
back by sigma_N gives

    t'=t(1+epsilon),
    B'=B(1+epsilon)^3.                                  (1)

These are regular near every finite nonzero B point of D0={t=0}.
Their inverse is furnished by the inverse polynomial shear, so they give
an actual local isomorphism across D0. On D0 they are the identity,
including its residue coordinate B and leading normal parameter t.
In particular the centre B=1 is fixed and the lift to its blowup exists.

In the E chart put s'=(B'-1)/t'. From B=1+ts, (1) gives

    t'-t=O(t^(L+1)),
    s'-s=O(t^(L-1)).                                   (2)

Because L>=5, this is the identity on E, fixes BOTH s=0 and s=1, and lifts
to their ordinary first blowups. In either chart s=i+tw, i=0,1, define
w'=(s'-i)/t'. Then

    w'-w=O(t^(L-2))=O(t^(3N)).                         (3)

Thus each first exceptional is fixed POINTWISE with its actual parameter
w, and t'/t has residue one. The actual split restrictions of BOTH outputs
are identical, as are the valuations selecting these two primes. Their
identification with the same finite-normalizer primes is therefore
source-preserving; no additional prime is substituted for either one.
The inverse shear has the same identity properties.

For finite jets this argument includes the entire outputs, not just their
leading faces. If an output T has D0 pole r, write H=t^r T regular locally.
Then t^r(T composed with sigma_N)=(1+epsilon)^(-r)H(t',B'), so

    v_D0(T composed with sigma_N-T)>=L-r.

For E pole p, (2) similarly gives difference order at least L-1-p.
On Mi both outputs are regular, and (3) gives difference order at least
L-2. Hence any specified finite orders in all four named charts are
preserved by sufficiently large N. Exact pole orders and leading
coefficients are preserved already by the induced residue identities.
The local two-form is also preserved, because sigma_N has Jacobian one.

## 4. Exact entire-support width and capacity

For a nonzero polynomial T write

    T(x,y)=sum_(i=0)^m x^i p_i(y), p_m!=0,
    D=deg_y T, d_m=deg p_m.

For the assumed split outputs, m>0: any polynomial in y alone has no pole
on E, where y=t^3/B has positive order. For N>D, expand each monomial:

    x^i y^j -> sum_(k=0)^i binom(i,k) x^k y^(N(i-k)+j).

Its new diagonal exponent is

    k-[N(i-k)+j]=(i-j)-(N+1)(i-k).                      (4)

Define n_+(T)=max(0, all i-j), n_-(T)=min(0, all i-j), as in CAP.
Equation (4) proves n_+(T composed with sigma_N)=n_+(T). Every k<i term
has strictly smaller exponent than its originating term; consequently it
cannot cancel any term at the old largest exponent. Including zero in the
width definition does not alter this conclusion.

For N>D, the unique highest y degree after setting x=0 is Nm+d_m:
for i<m, Nm+d_m-(Ni+deg p_i)>=N-D>0. Its nonzero coefficient comes from
x^m times the leading term of p_m. For any k>0, (4) is strictly greater
than the k=0 exponent of its originating monomial. Hence

    n_-(T composed with sigma_N)=-Nm-d_m,
    W(T composed with sigma_N)=n_+(T)+Nm+d_m.            (5)

This is an exact polynomial expansion, with all cancellations accounted
for. In particular W grows linearly and unboundedly, for both P and Q
once N exceeds their y-degrees.

The axis restrictions give, for N>=1,

    (T composed with sigma_N)(x,0)=T(x,0),
    deg (T composed with sigma_N)(0,y)=Nm+d_m  (N>D).

Therefore

    C(T composed with sigma_N)=n_+(T)-deg T(x,0).        (6)

Capacity stabilizes at this value; it need not equal C(T). Indeed

    C(T)-C(T composed with sigma_N)
      =-n_-(T)-deg T(0,y)>=0.

For an actual split source, the stabilized P capacity is still at least
four by reviewed CAP and the two preserved primes. Formula (6) does not
assert that other primes keep their original xy valuations.

## 5. Other primes and the global-polar consumer

Under Y_N->Y, the NEW coordinate xy corresponds to OLD xy-y^(N+1).
Thus a general prime Z corresponds to one whose new t valuation is

    v_Z(xy-y^(N+1)),                                   (7)

not necessarily v_Z(xy). The minus sign reflects inverse coordinate
transport; (1) instead describes pullback of OLD coordinates to the new
source. Both statements are consistent. At the two split primes the
second term has higher valuation and the sign/valuation is unchanged.
Other primes can move between positive, zero and negative sectors.

The reviewed global-polar theorem with W(P)<=11,C(P)>4 remains valid in
coordinates satisfying those ENTIRE-support conditions. The present
control shows why its width hypothesis cannot be supplied uniformly in
all marked coordinates from the split data alone. Width inflation can
also change the signed sectors and polar contributions; keeping their
old numbers while changing W would not describe the same marked ledger.
No contradiction with the reviewed capacity or polar inequalities follows.

## 6. The reduced-coordinate hypothesis that would be needed

A possible normalization must be imposed on the SOURCE automorphism orbit
while retaining the actual boundary valuations, residue parameters, two
split-prime labels, and target coordinate frame. Merely fixing polynomiality,
J, their leading faces, or finitely many boundary jets leaves all sufficiently
large sigma_N available and does not normalize the width.

For example, one could require (W(P),W(Q)) to be lexicographically minimal
among polynomial source-coordinate changes preserving those stated marked
data (and the specified finite jets, if any). Such a minimum exists as a
pair of nonnegative integers in a nonempty orbit. This is only a definition
of a reduced representative. A theorem must still prove a useful numerical
bound, such as W(P)<=11, for that reduced representative and verify that
all downstream hypotheses including capacity and residue identifications
survive the reduction. Nothing here proves or refutes that minimum-width
bound, nor supplies a constructive reduction algorithm.

## 7. Verification and closest controls

Unlike the earlier support-only high-degree examples, this construction
preserves the COMPLETE polynomial mate and full J, conditional on the
assumed actual split source. Unlike the rational negative-sector example,
it changes no source-open topology and introduces no extra target component.
It is nevertheless conditional, since no initial split Keller source is
known or produced.

The exact checker tests the first-exceptional lift in both charts, the
width/axis formulas on the explicit original-polynomial split SUPPORT
control, and the full-J source composition on a completed polynomial
automorphism. The support control is not relabeled as a Keller pair;
the automorphism is not claimed to satisfy the split carrier.
check.py ran under timeout 120 and exited zero; exact outputs are retained
in check-results.json.

Inputs: research/autonomous-20260923/row8c-index-placement-max/
application.md and review-astra/review.md; research/autonomous-20260923/
row8c-multichart-support-low/proof.md and review-luna/review.md;
research/coord-20260924/row8c-global-active-support/proof.md;
research/coord-20260924/row8c-global-polar/proof.md.
No new literature or finite-jet inference is used. Source and candidate
hashes are frozen in this directory. No authoritative files are edited.
