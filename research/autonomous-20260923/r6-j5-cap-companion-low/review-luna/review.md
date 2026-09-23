# Independent review: literal j=5 (4,10) cap, indices not divisible by four

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** I find no invalid bridge in the frozen proof. Under the reviewed actual-source marked-cap contract, its symbolic cable and companion argument excludes every actual (4,10), I=1, finite-multibranch source with literal first odd exponent j=5 whenever 4 does not divide e. This includes the first residual indices e=5,6, and does not use the author-only C410 ceiling. The conclusion is specific to this marked end and these indices.

## Frozen inputs

Review base: 449cc90a950189edc0ea7d86792fc857dd7a512b. Candidate patch SHA-256: aee667eb3567f0ccc1df18f7a1a67ea3b9d4df049a1f03c8eaff3eb408217139. Candidate proof SHA-256: 2c56cc1e0931f2f8388947ab6460d52ade295b10ae9b4ef95fe4f07e2c2c6f9b. I checked the freeze manifest: its candidate and every listed dependency hash match the reviewed bytes.

I read the live frontier and queue, the scoped proof context, the mathematical contract for source/carrier transfer, and the closest task dependencies. Relevant reviewed inputs are the I=1 SP1/SP3 source producer, the CAP-SI literal cap and two-pair cable recognition, Bridge B's signed cap equations, and the Luna-reviewed j=3 source-star, integral-homology, companion-bound, and ordinary one-boundary-cover arguments. I re-derived the companion Euler equation below with the new j=5 cap data.

## Reconstruction of the j=5 data and cable equation

For m=2, (r,s)=(2,5), and a=20-j=15, Bridge B gives:

- c_inf = 2(2-1)(5-1)+(15-1) = 22;
- B = ma-c_inf = 30-22 = 8;
- pi_*(lambda) = -ell_1-22m_1 and pi_*(m_M)=e m_1.

The literal CAP-SI cable is C_(2,15)(T(2,5)). Since j=5 is odd, gcd(2,j)=1, so the reviewed two-pair recognition applies to this actual end. The source producer is degree-frame independent at I=1, so the (4,10) entrance and mu=2e apply without needing C410.

Set G=gcd(e,8), N=e/G, and A=8/G. Bridge B yields h_*=A m_M-N lambda. The distinguished cable orbit has fibre-cycle length N. Its G meridian orbits each contribute N sheets. If k retained boundary orbits lie on C_*, its degree is N(G+k), with 0<=k<=G.

The raw cable base is an annulus with one order-two cone, of orbifold Euler characteristic -1/2. Its base-cover degree is G+k. Capping the k retained boundaries adds k disks, giving

    1-2b-t-v/2 = -(G+k)/2+k,
    4b+2(t-1)+v = G-k.

The missing filling has cone order A. For G=1,2, A=8,4. The connected filled cable piece embeds in the source S3, has t>0, and has the additional order-A cone. Its integral first homology is torsion-free of rank t. The Seifert presentation forces b=0; any inherited order-two cone shares the prime 2 with the new order-A cone and creates torsion or a rank defect, so v=0. Thus 2(t-1)=G-k.

## Companion transfer and source-star check

The splice-torus incidence graph in the filled source S3 is a tree. Each non-distinguished cable component becomes an unbranched connected cover of the companion solid torus after its retained meridional fillings, hence is a solid-torus leaf with one outer boundary. Each companion component therefore meets C_* along one edge. Filling all pure retained leaves gives a connected one-boundary Q_i inside the same S3. This is why all leaf sheets must remain in the degree count.

Let L_i be the degree at the distinguished boundary, n_i the companion fibre degree, q_i=L_i/n_i, and r_i the number of retained leaves. Each leaf has degree n_i and its filling is regular for h_0=10m_0+ell_0, since it is filled along the companion meridian. Therefore

    D_i=n_i(q_i+r_i), sum L_i=N(G+k), sum D_i=2e.

The latter sum is the full degree mu=2e.

Each Q_i remains embedded in that S3, with one torus boundary. Integral homology forces genus zero and at most one cone of each order 2 and 5. For a2,a5 in {0,1}, its orbifold Euler characteristic is 1-a2/2-4a5/5. The unfilled companion is T(2,5), whose base orbifold Euler characteristic is -3/10; its cover has base degree q_i+r_i, and filling the r_i regular leaf disks gives

    1-a2/2-4a5/5 = -3(q_i+r_i)/10+r_i,

or

    7r_i=3q_i+E_i, E_i=10-5a2-8a5 in {10,5,2,-3}.

This derivation uses the companion T(2,5) and its ordinary meridional fillings only; it does not import the old j=3 cable slope.

The uniform estimate checks directly. For q>=6,

    r/q=3/7+E/(7q)<=3/7+10/42=2/3.

For q=1,...,5, substituting the four E-values and requiring integral r>=0 leaves exactly (q,r,E)=(1,0,-3),(3,2,5),(4,2,2), each with r/q<=2/3. Therefore D_i/L_i=(q_i+r_i)/q_i<=5/3.

For the ordinary one-boundary obstruction, a connected unbranched degree-D cover of the raw companion exterior has positive base-cover degree d, so the covered base has orbifold Euler characteristic -3d/10. The embedded one-boundary homology restriction allows only base values 1, 1/2, 1/5, and -3/10; hence d=1. The full degree is then in the regular fibre, so h_0 is a full D-cycle. In the torus-knot group <x,y | x^2=y^5=h_0>, x and y commute with this cycle, whose centralizer is cyclic. Both 2 and 5 must be invertible modulo D, giving gcd(D,10)=1. In particular, an even-degree one-boundary cover is impossible.

## Exhaustion for G=1,2

- G=1: 2(t-1)=1-k and 0<=k<=1 force k=1,t=1. Then D_*=2N=2e, and the full source degree is on the sole companion edge. The sum equations give one companion with D=L=2e and no retained leaves. Its ordinary one-boundary cover has even degree, contradicting gcd(D,10)=1.
- G=2: 2(t-1)=2-k, with k=0,1,2, leaves only (k,t)=(2,1) or (0,2). In the first case the sole edge again has D=L=2e, impossible by the same obstruction. In the second case sum L_i=N(2)=2N=e while sum D_i=2e. Summing D_i<=5L_i/3 gives 2e<=5e/3, impossible for e>0.

Finally, 4 does not divide e is equivalent to G=gcd(e,8) being 1 or 2: odd e gives G=1, and even e not divisible by four gives G=2. This proves exactly the claim. The j=3 extension's e=40, G=10 surviving necessary-diagram control cautions against extrapolating this to indices divisible by four; the candidate correctly makes no such extrapolation. The three-dimensional control in docs/control-normalization.md lacks a plane-curve end and an S3 source boundary, so it does not meet the specific source hypotheses used here.

## Exact scope

The review supports an actual plane Keller source with complete irreducible nonproper divisor, birational normalization degree frame (4,10), intrinsic finite excess I=1, a finite multibranch point, literal special exponent j=5, and the reviewed smooth, residue-one one-missing-prime CAP-SI/Bridge-B contract: no such source can have 4 not dividing e. It covers every such index symbolically, including e=5,6. It does not address e divisible by four (except separately reviewed e<=4 cases), other j, other degree frames, I>=2, reducible support, generic infinity, or unrestricted JC2. No source-realization theorem for abstract covers is asserted.
