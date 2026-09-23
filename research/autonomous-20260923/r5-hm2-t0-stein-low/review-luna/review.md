# Independent Luna review — R5 two primes, one singular

23 September 2026. Fresh independent mathematical review. No authority edits.

## Freeze

Reviewed the packet at base `cfc6e0915d2db4322cc1991bc7ce360f79e82db5`.

- `proof.md` SHA256: `94bab1a1192b63c66dd81ccdcd4bca1606b09b1212dd4177bca1f9625cd15093`
- `candidate.patch` SHA256: `b67903678917637bb7b005bce1fbd1b5ed54d70d926efa41d9016a2acee34074`
- All eleven proof/dependency file digests listed in `freeze.json` match.

I reviewed the new actual-source assembly against the exact Theorem R proof/review, BB1 Lemma S/H2 proof/review, the marked-collar repair, the simultaneous smooth-boundary adapter/review, the one-prime quotient/Stein proof/review, and the actual-source BGV/ADM chart material. The smooth-Y CAP_hM theorem is not used as a theorem for singular Y.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE. First bad bridge: none found.**

The candidate excludes every actual Keller source in the displayed sector: complete irreducible non-special coprime (r,s) end; exactly two disjoint missing primes of residue degree one; one singular prime with its single BGV/ADM quotient point 1/g(1,-e1), g>=2; and the other prime smooth. It covers all possible t, with no degree or ramification bound. It does not exclude two singular primes, more than two primes, special or reducible ends, or unrestricted JC2.

## Reconstruction of the actual-source adapter

Theorem R applies to this same finite normalizer because the complete curve is irreducible and its normalized end is the marked T(r,s) end. Its unit longitude coefficient identifies the same positive regular fibre h on both missing-prime corner tori. Since rho(h)=1 on every source sheet, the corner loop eta=u^k w^e closes exactly when e divides k. The marked collar keeps eta fixed, so this yields the corner class h=(k/e)m-d0 without an extra meridian twist. Theorem R also supplies residue degree one for each prime. Thus the specific row-8c premise needed by BB1 H2 is discharged at both corners; this is not an inference about arbitrary JSJ fibres.

At the finite singular point, the quotient chart has link S3/Z_g. Its invariant coordinate-torus split makes the complement of the missing-axis core a solid torus P1, with meridian distance g from m1. The smooth component supplies the ordinary solid-torus cap P2. Resolving the quotient point changes only the complement of the original open plane; the exceptional chain is disjoint from the outer marked collar and from the chosen smooth attaching disks. A common resolution with the source compactification therefore retains the full boundary of X=A2, whose plumbing is the original S3=partial B4. Cutting its two missing-prime collars gives the stated simultaneous V0 union P1 union P2 decomposition. The quotient cap slope is the reviewed Q-adjunction and orbifold-Euler calculation beta1=a1*m1-g*h, a1*e1=g*(r+s)-1; the smooth cap gives beta2=a2*m2-h, a2*e2=r+s-1. This replaces the smooth adjunction at the singular point and does not apply a smooth-Y formula there.

The two normal disks can be chosen at smooth, disjoint points of M1 and M2, so they give two actual handles on the same B4, away from the quotient point. Their capped surfaces may intersect each other, as allowed; the off-diagonal entry records that intersection. Resolving the singularity minimally leaves the collar and both handles unchanged. A slightly larger resolved normalizer domain has smooth strictly pseudoconvex boundary; every compact analytic curve in it is exceptional because its image in affine Y is a point, and minimal resolution has no exceptional (-1)-curve. The cited BdO deformation therefore applies to this larger domain. Its differentiable trivialization carries the whole inner trace and a collar margin into the Stein surface. Homotopy preserves the Chern pairings, so the actual trace, not a replacement filling, supports Stein adjunction for both handles. Adding the second disjoint handle does not alter any hypothesis of the deformation.

BB1's reviewed H2 formula then gives, on that same trace,

```
n2=(1-D*a1)/a2
Sigma1 dot Sigma2=-g*D
<c1,Sigma2>=1-e2
e2=(L-1)/a2, where L=r+s.
```

Since e2>=1, the adjunction left side is n2+e2-1. A nonzero n2 makes Sigma2 nontrivial in the ambient Stein surface; when t=0 and e2=1, the zero square is handled by Sigma1 dot Sigma2=-g, which is nonzero. This essentiality argument is valid in the open ambient surface as well as in the compact trace.

## The four Seifert patterns

I checked the case split forced by the S3 Seifert filling count t+[a1>1]+[a2>1]<=2, the values of L,n2,e2, and the smooth knot on the P2 cap.

1. **t=0.** D=1, L=a1+a2, and n2=1-e2. K2 is the unknot: filling the other end of V0=T2 times an interval by P1 leaves a solid torus, so P2's core has solid-torus complement. If e2>1, n2 is nonzero; if e2=1, the nonzero cross-pairing above proves essentiality. In either event n2+abs(c1 dot Sigma2)=0, whereas 2g(Sigma2)-2=-2.

2. **t=1, sole cone order A>=2, a2>1.** The count forces a1=1. K2 is an exceptional core in the Seifert S3, hence an unknot. Here L=2*A*a2-a2+A, n2=(1-A)/a2 is nonzero, and n2+e2-1=2*(A-1)>-2. The surface has genus zero.

3. **t=1, a2=1.** K2 is the regular fibre T(A,+/-a1), with a1=1 interpreted as the unknot. Its capped genus is (A-1)*(a1-1)/2. Here n2=1-A*a1 is nonzero and n2+e2-1=(A-1)*(a1+1), strictly larger than (A-1)*(a1-1)-2=2g(Sigma2)-2.

4. **t=2, cone orders A,B>=2.** The count forces a1=a2=1. K2=T(A,+/-B). Here n2=1-A*B is nonzero, e2=L-1, and n2+e2-1=3*A*B-A-B-1, strictly larger than A*B-A-B-1=2g(Sigma2)-2.

In the regular-fibre cases, the two orders are coprime because the total Seifert manifold is S3; thus these are knots and the stated torus-knot genus formula applies. The chirality choice does not change genus. Forstneric, Appendix Theorem II, applies to every non-null-homologous oriented embedded surface in a Stein surface, with the sole excluded case a null-homologous sphere. The proof establishes nontriviality in every case, so the quoted inequality has the stated direction and scope. I checked the primary statement in [Forstneric, “Stein Domains in Complex Surfaces,” Appendix Theorem II](https://users.fmf.uni-lj.si/forstneric/papers/2003J.Geom.Anal.pdf).

## Remaining dependency boundary

The result remains conditional on the stated BGV/ADM actual-normalizer inputs and the already scoped outer collar, Seifert pullback, quotient-cap, BB1 H2, and BdO results. This review verifies their composition for the displayed source sector; it does not promote those inputs beyond their reviewed scopes. No computation is used. The unrestricted JC2 target remains open.
