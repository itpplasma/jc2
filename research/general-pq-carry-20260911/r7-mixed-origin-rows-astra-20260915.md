R7-2, Route B: higher origin rows for mixed divisors.
GPT-6 Astra Pro, 15 September 2026. AUTHOR PROOF, not independently reviewed.

## Scope and working packet

Assume the corrected normalized scalar GGV system over C, c=0, b!=0,
q monic of degree d>=3, deg A=2d, q(0)=m, q'(0)=0,
A(0)=-m^2/4, A'(0)=b, [y^2]A=0. Both leading roots and both m strata
are retained unless a theorem explicitly says m=0. A statement about a
reconstruction germ is not a claim that A is globally polynomial or E=0.

```
TERMINAL: exclude all arbitrary complex mixed divisors, all d, both m strata.
ESTABLISHED AT THIS COMMIT: exact root-location formula for every origin
  row, and a linear window of genuinely higher rows when m=0; the required
  degree-48 control fails at y^6. This commit is row calculus, not emptiness.
FIRST GAP: incompatibility of these rows for arbitrary complex profiles.
FALSIFIER: an incorrect coefficient identity or a control erroneously passed.
FORBIDDEN: E=0 from local principal parts or polynomiality alone; real root
  assumptions without proof; dropping regular roots, multiplicities, m=0,
  m!=0, either leading root, or a coefficient-zero stratum.
CHECK: check_r7_mixed_origin_rows.py, standalone SymPy, no Groebner basis.
```

Branch worker/r7-mixed-origin-rows-astra-20260915 starts at
54288752542adb0e98e60ea2b712bc37be015329 (main when the branch was created).
The requested base c86786a had advanced. No write to main or max is made.
Read AGENTS.md, packets/preamble.md, PLAN.md, docs/target.md, the Route B
parent and C1--C5 chain, the two R5 mixed-divisor notes, and the R6 note and
full-bounds continuation. Paths below are relative to
research/general-pq-carry-20260911/.

Inputs [C1] r3-resj-uniform-astra-c1-20260914.md, sections 3--4;
[C2] r3-resj-uniform-astra-c2-20260914.md, section 1;
[R5a] r5-mixed-contact-divisor-gpt-6-astra-pro-20260914.md;
[R5b] r5-mixed-contact-divisor-astra-20260914.md, especially section 6;
[R6] r6-mixed-moment-gpt-6-astra-pro-20260915.md and its full-bounds
continuation. The R6 review controller-uniform/reviews/
r6-mixed-moment-astra-opus.md, blob 57cce0dff6ac7a46db74c03fc3ed0a1cba0d3d6e,
is CONDITIONAL-PASS at its stated scopes. Its FIRST GAP is the full residual
for unbounded h,s; identities E<->F_T and uniqueness do not close it.
The announced t9-mixed-three-location-20260915.md returned 404 on main.
T1--T3 of the packet are retained: in particular no fixed b-exponent
certificate is attempted, finite primaryness is not promoted to all d,
and the degree-48 polynomiality-only control must fail a higher row.

## 1. Exact root moments and the higher origin window

Put

 B0=mq/4-by/6,
 E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2,
 C=q^2-2mq+4by, L=3q^2-3mq+2by,
 T=-(2b/3)[1/q^2]_H+m[1/(yq)]_H-2H'/H+S'/S,
 R=1-2yT, 4AR=C.                                           (1)

Here H contains contacts with full q multiplicities; J contains every
noncontact with full multiplicities; S is the squarefree subfactor for
simple-A noncontacts. There is no gcd(S,J/S)=1 hypothesis. Write
q=y^k HJ; k=0 when m!=0 and k>=2 when m=0. The projection [ ]_H means
only principal parts at nonzero contact roots. The reviewed pole theorem,
not a reality assumption, gives (1).

### Lemma 1 (all rows, both m strata)

Let the distinct nonzero roots of q be alpha_i with multiplicities e_i.
Define Q_r=sum_i e_i alpha_i^(-r). If q=y^k sum_{n>=0}v_n y^n, then

 v_0=product_i(-alpha_i)^(e_i),
 n v_n=-sum_{r=1}^n Q_r v_{n-r}.                            (2)

For a contact alpha of multiplicity e write
q=(y-alpha)^e q_alpha(y), q_alpha(alpha)!=0, and define

 d_{alpha,j}=[z^j]q_alpha(alpha+z)^(-2),
 g_{alpha,j}=[z^j]((alpha+z)q_alpha(alpha+z))^(-1).

For 1<=r<=2e put

 tau_{alpha,r}=-(2b/3)d_{alpha,2e-r}
                +m g_{alpha,e-r}*1_{r<=e}-2e*1_{r=1}.

The complete origin moments of T are

 T_n=sum_contacts sum_{r=1}^{2e}
       tau_{alpha,r}(-1)^r binom(n+r-1,n)alpha^(-n-r)
       -sum_{beta in S} beta^(-n-1).                       (3)

Let t=yT, t_0=0, and let C_n,L_n,A_n denote Taylor coefficients. Then

 A_n=C_n/4+2 sum_{i=1}^n t_i A_{n-i},                       (4)
 E_n=(6-2n)sum_{i=0}^n A_i A_{n-i}
       -sum_{i=0}^n A_i L_{n-i}+(3/8)[y^n](q^2 C).         (5)

Thus (2)--(5) write every requested row y^0,...,y^(2d), and indeed every
row, as explicit rational functions of locations, multiplicities, b,m.
All denominators are units specified by the profile, or positive integers;
there is no division by m, A(0), q''(0), a contact residue, or a lower jet.

Proof. Logarithmic differentiation of q/y^k gives (2). Expand each
principal part at zero using
[y^n](y-alpha)^(-r)=(-1)^r binom(n+r-1,n)alpha^(-n-r); this proves (3),
including every repeated contact and the residue-one S roots. Invert only
the unit 1-2t in 4A(1-2t)=C to obtain (4). Expansion of the original
square gives E=6A^2-4yAA'-AL+(3/8)q^2 C. Symmetrizing
sum_{i+j=n}j A_i A_j=(n/2)sum_{i+j=n}A_i A_j proves (5). QED.

### Lemma 2 (a linear window beyond the first contact/origin jet)

Suppose m=0, q=y^k v, v(0)=eta!=0, k>=2, and T=O(y^(2k-2)).
Set N=2k-1. On reconstruction (1), without assuming E=0 or global
polynomiality of A, the exact rows for N<=r<=2N-1 are

 [y^(r+2)]E=-b{(r+1)[y^(r+1)]q^2
                         +4b(2r-1)T_{r-1}}.               (6)

In particular E=0 requires

 T_j=-(j+2)[y^(j+2)]q^2/[4b(2j+1)],
                    2k-2<=j<=4k-4.                       (7)

These are the rows y^(2k+1),...,y^(4k-1), not just the source-order
condition T=O(y^(2k-2)). Their count grows with k; no uniform nilpotence
exponent or all-degree ideal conclusion is inferred.

Proof. Put w=q^2/(4by), t=yT and u=A/(by)=(1+w)/(1-2t).
Then w,t=O(y^N), u=1+w+2t+O(y^(2N)). Direct substitution into (1)'s
original square, or the checked polynomial square identity, gives

 E=-4b^2 y^2 u {u+y u'-1-3t-6t^2 u}.

The braces are (D+1)w+(2D-1)t+O(y^(2N)), D=y d/dy.
Multiplication by u does not affect orders below 2N. Taking its r-th
coefficient yields (6). All differentiations here use D, so they preserve
valuation. Division only by b and positive 2r-1 yields (7). QED.

### Required degree-48 calibration

The actual [R5b] section 6 control has

 b=-3, m=0, k=2,
 T=4y^2/((y-1)^2(y+1)),
 q=2sqrt(15)y^2+q_3 y^3+O(y^4), q_3=0.

It has polynomial A of degree 96 and all specified local data. Formula
(6) at r=4 gives, independently of every higher q coefficient,

 [y^6]E=60sqrt(15)q_3-1008=-1008.                          (8)

The checker also obtains (8) directly from the original square using
reconstructed jets. It does not invent the remaining CRT coefficients,
nor call the control a full GGV solution. The row y^5 is the already
matched first source coefficient; y^6 is genuinely additional.

### Verification record and scope

Frozen verification predictions: (5), the window (6) including its upper
endpoint, and the exact coefficient (8). The standalone checker gives
113 PASS, 0 FAIL in 1.973 s. It constructs principal-part moments with
complex and repeated locations, checks reconstruction in both m strata,
and derives the rows independently from the original square. Finite k
regressions are not the proof of the valuation window. Homogeneous b=0
controls survive at both leading roots; a divisibility-only nonsolution
fails E. Abhyankar, triangular, and zero-Jacobian checks are explicitly
out-of-class scalar controls, not alleged images of chart families.
The completion, finite-row, (32,48), and extreme-row chart controls have
no new chart-to-scalar map in this note. No repository-wide gate,
independent referee, heavy CAS, or all-profile emptiness is claimed.
