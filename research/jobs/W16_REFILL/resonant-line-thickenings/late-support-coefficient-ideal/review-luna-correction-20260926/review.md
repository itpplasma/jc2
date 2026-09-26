# Independent Luna audit of the late-support correction

**Outcome: PASS WITH SCOPE.** The corrected high-ν support argument closes the omitted-support bridge for the full finite arrays. Under the stated same-pair identities, nonzero endpoint orders, and κ ≠ 0, the Newton/residue argument gives a conditional exclusion of the resonant simple-root coefficient system. It does not establish actual chart admission, universal source coverage, or W16/JC2.

## Frozen inputs

The review checkout is at base `b4a3da812af20f519c470e4c6edd3c67e8cf3e15`. The revised capsule freeze records worktree-patch SHA-256 `c24bc0642d9b32b82f6bec060084486a6acc3b1b77151cb27a43685c5eb3ac98`; recomputing `git diff --binary <base>` gives that value. The revised candidate `result.md` SHA-256 is `a60d77f1c163f11e6600108898d2dd50c66795bee97e455859faba187a69b2f1`. All three hashes of cited inputs in `freeze.json` also match.

## Audit

For an array with endpoint order e, its z^0 terms have no x^v with v<e, and the coefficient at x^e is nonzero; higher endpoint terms x^v with v>e are allowed. For i>0 and v<=e, the maximum definition gives v+ri>=e; for v>e, r>=0 gives v+ri>e. Thus all full-array supports lie on or above the weight-e face, and every high-v term is strictly above it. If r>1/2, a term attaining r lies on the face and is an extra monomial. This proves the required initial-form extraction without an omitted-coefficient lemma.

The two printed identities are the full same-pair identities: the first is (W=Q^h-\lambda P^k), and the second is (J(P,W)=h\kappa Q^{h-1}), after (P=t^pA,Q=t^qB,W=t^wG,z=1/t). The powers agree because (qh=pk), (qh-w=D=p+q-2), and (q(h-1)-(p+w-1)=-1). No mate pair is introduced. The RHS of the Jacobian identity has weight ((h-1)mk+r), strictly above the possible left weight (mh+\rho-1); the power-identity remainder has excess (D(r-1/2)>0). Weighted Euler then gives the displayed factor (2-1/r), which is nonzero precisely in the branch (r>1/2). At (r=1/2) that inference is unavailable and unnecessary: the desired support inequality already follows from the maximum bound.

The power relation first yields (F/\alpha=M^h,V/\beta=M^k) by gcd(h,k)=1; then (M^\rho=(H/\gamma)^m), and gcd(m,\rho)=1 yields the common monic degree-one (T=x+f(z)). The coefficient of (x^{mh-1}) forces (f=bz^n), (nr=1); (r>1/2) forces (n=1), so (r=1). The single shear (A'(y,z)=A(y-bz,z)) preserves both full identities: the added −b terms in (A'_z,G'_z) cancel in the Jacobian expression. Its least total-degree forms are the pure (y^e) terms. Recomputing the maximum over every translated support is valid by the same termwise argument; if the new maximum exceeded (1/2), the same proof would force a non-monomial term on the degree-(e) face at maximum (1), contradicting those pure least-degree forms. Therefore (2v+i\ge2e) holds for every translated monomial.

Substitution (y=Yz^2) makes each term (t^{2e}y^vz^i) have exponent (2v+i-2e\ge0), so the unchanged source pair extends polynomially in ((Y,z)). Since the original (P,Q\in\mathbb C[s,t]) have (J=\kappa\ne0), (P\,dQ-\kappa s\,dt) is a closed polynomial one-form and has a polynomial primitive. On (Y=0), its (P\,dQ) contribution has zero residue, as does the derivative of the pulled-back primitive (a Laurent polynomial). The residue of (s\,dt=(-a z^{-2}+b z^{-1})dz) forces (\kappa b=0), hence (b=0). At (s=a), the boundary values of (P,Q) are simultaneously polynomials in (z) and in (z^{-1}), hence constants. Their (t)-derivatives vanish there, contradicting (J=\kappa\ne0).

The literal membership rows are retained on the original same (P,Q\in I); the contradiction uses only their consequence (P,Q\in\mathbb C[s,t]), so no translated pair is claimed to satisfy new membership conditions. The finite second-row calculation is also correctly scoped: it rejects only the displayed (d=6,h=2,k=3) second jet and supplies no uniform elimination.

The revised wording now states only the reviewed endpoint orders: A(x,0)=alpha*x^e+O(x^(e+1)) and analogously for B and G. This is exactly enough. At z=0, higher powers have v>e and lie strictly above the face; after the shear their terms still have ordinary total degree greater than e. Thus they do not enter the pure least-degree initial forms or obstruct the recomputed-maximum argument.

## Scope boundary

Conditional result only for the reviewed selected (q_{chart}=1,n=3,\beta=s) resonant simple-root profile, with even (d=2m\ge6), coprime (h,k\ge2), the actual same polynomial pair and its full arrays, the reviewed endpoint orders, and (\kappa\ne0). The remaining W16 boundary includes actual chart admission, other root profiles (including separate constant/quartic cases), (q>1) source/cover cases, literal-ring integrality production, and universal W16/JC2 closure. The candidate does not resolve these.
