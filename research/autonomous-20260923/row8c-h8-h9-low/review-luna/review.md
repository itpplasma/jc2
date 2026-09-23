# Independent Luna review: row 8c at h_N=8 and 9

## Verdict

`INDEPENDENT-PASS-WITH-SCOPE` for the exclusion of h_N=8 and h_N=9 under the exact original-plane NQ/TD contract stated in the proof. The calculation needs only the NQ twig pole identities and Q1, TD proportionality, and the two actual monomial valuations v_N(f^i u^j)=4i-19j and v_E3(f^i u^j)=i-5j. It uses no E2 degree identity, no ordinary-degree bound, and no further Keller/Jacobian calculation after those reviewed consequences are assumed.

Combining this result with the separately Luna-reviewed K7 exclusion h_N=7 and TD's h_N>=7 gives h_N>=10 at this NQ/TD contract. This does not produce the contract for arbitrary row 8c sources or exclude the remaining h_N>=10 cases.

## Frozen inputs

Review inputs: base commit `3fcdf682a9dc44354add31e8e93e6eebc149a32c`; candidate patch SHA-256 `50c8a2a15606611f2d1f0c34608633949d75249f2d56c2e439cefbdf31aafa4e`. The proof, checker, check output, and cited dependency hashes in `freeze.json` match. I read the exact NQ and TD proofs and scoped Opus reviews, the full K7 proof and both existing scoped reviews, and the explicit Morrow/Ramanujam source control.

The NQ/TD contract is the actual plane source X=A^2_{f,u}, with the (N) twig Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N, chart data p_1=2 and q_1=3, nonzero constant Jacobian, and the reviewed NQ monomial valuations. NQ Q1 is that P(0,u), Q(0,u) are not both constant, since the Keller map is etale/quasi-finite and cannot contract L0={f=0}. TD supplies z_i=2m_i, z'_i=3m_i, and p_N=2h_N, q_N=3h_N. The prior NQ and TD reviews explicitly retain this scope and leave the proportional residual open.

## Independent arithmetic reconstruction

For h=h_N in {8,9}, the twig equation is

    7m1 + 4m2 + m3 = h - 3.

At h=8 its complete nonnegative solutions are (0,0,5) and (0,1,1); at h=9 they are (0,0,6) and (0,1,2). This follows directly since h-3 is 5 or 6, so m1=0 and m2 is 0 or 1, with m3 determined. The pole formulas give

    p3 = 2 + 4m1 + 2m2,    q3 = 3 + 6m1 + 3m2.

For m2=0, (p3,q3)=(2,3). If P(0,u) or Q(0,u) is nonconstant, it contains a collected monomial u^d, d>=1. Its E3 weight is -5d, so the monomial valuation gives p3>=5d or q3>=5d, respectively. Thus both restrictions would have to be constant, contrary to Q1. This branch is excluded.

For m2=1, p3=4 and p_N=2h. Since v_N(P)=-2h and v_N is monomial, the nonempty N-initial support of P contains at least one monomial f^i u^j with

    4i - 19j = -2h,    i>=0, j>=0.

The equality v_E3(P)=-4 and monomiality imply that every exponent in P, in particular this initial monomial, has i-5j>=-4. Subtracting four times the latter weight from the former gives

    j = -2h - 4(i-5j) <= 16 - 2h.

At h=9 this says j<=-2. At h=8 it says j<=0, hence j=0, and the N-weight equation gives i=-4. Both are impossible. The same result is seen from the explicit unrestricted N supports: weight -16 has (i,j)=(15+19k,4+4k), and weight -18 has (i,j)=(5+19k,2+4k), k>=0; every such monomial has E3 weight -5-k, below the allowed -4. The displayed bound is the concise general check.

There is no hidden cancellation issue. A monomial valuation on C[f,u] takes the minimum over the collected exponents; distinct equal-weight monomials remain distinct in the associated graded polynomial ring. The nonzero initial form therefore has actual support, and higher N-weight terms cannot erase it. Likewise, a nonconstant restriction at f=0 has a nonzero u^d term which cannot be cancelled by terms with positive f-exponent in either monomial valuation.

## Dependencies and closest control

The h=8/9 proof is independent of K7; K7 only supplies the adjacent h=7 exclusion. I reconstructed its h=7 mechanism from the full proof: its (0,0,4) twig datum fails Q1 via the E3 bounds, and its (0,1,0) datum uses a nonzero u^2 term of R(0,u), the Keller identity for J(P,R), and TD's valuation window. The new argument is a separate two-value support contradiction and does not extend K7's Jacobian argument to general h.

The closest Morrow/Ramanujam pair has P=f^2(f^3u-l_0)^2 and Q=f^3(f^3u-l_0)^3 (equivalently a pair of functions of g=f^3u-l_0 f). It realizes the source twig data with z=z'=0, contracts L0 (both restrictions to f=0 are constant), and has J=0. Thus it fails Q1 and is not a Keller source. It does not contradict this result; it confirms why Q1 must be retained in the m2=0 branch. As the proof correctly says, the Morrow control supplies no NQ/TD Keller contract and no implication about JC2.

## Scope recommendation

Promote the two-value exclusion to `INDEPENDENT-PASS-WITH-SCOPE` at the stated NQ/TD carrier. Record only h_N=8,9 as excluded there; with reviewed K7 and TD's floor, the residual integer range is h_N>=10. The arbitrary row-8c contract producer and all h_N>=10 cases remain open.
