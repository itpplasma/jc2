# Independent Luna review: six-generator HK presentation

**Frozen base:** `main@8ebf503e91b2e943ae95efdcc45eb56feef6d344`
**Verdict:** PASS WITH SCOPE.

The exact Singular replay returns `PASS_EXACT_SIX_GENERATOR_KERNEL`. The
elimination ideal has 46 generators; reducing all of them modulo the eight
displayed relations, and all eight relations modulo the elimination ideal,
gives zero.

The boundary consequences also replay:

* modulo `(H,K)`, `L=V^2`, `U=V^3`, `VW=W^2=0`, so
  `S/(H,K)=C[V,W]/(W^2,VW)`;
* with `HA=W^2` and `KA=VW`, `A(0,0)=1`, the completed `HK` quotient in
  regular parameters is `C[[t,s]]/(t*s^3)`;
* the residual `K=0` curve has `W^2=H(1+H^2)^2` and normalization
  `H=z^2`, `W=z(1+z^4)`;
* the `H=0,K=-1` curve has `U^2=L^3+2L` and is disjoint from `E`.

The completed collision calculation applies to `S/(HK)`, not to the regular
local ring of `S` or to `E` itself. The first unsupported bridge is global:
the presentation does not yet provide a `C[V]` coefficient adapter,
conductor/infinity restriction lattice, or source-global boundary-constancy
theorem. No JC2 conclusion follows.

Reviewed note SHA-256:
`8629a41c4aed8ddc12ee802b55f1c2d652eac3a8b681bccffc992994b0f141f0`.
Reviewed checker SHA-256:
`38fef684616be8df863404adf21df56f84f0e8e9c29af5f1f09451fbc37e3945`.
