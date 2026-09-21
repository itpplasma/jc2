# Independent review: infinity-protected cyclicity

21 September 2026. Frozen `main@09a9dcc0f676ead3d07b7465e78f2243a6c2c343`.
Candidate SHA-256 `2be36aa2028f3e74d352cc84a0d96a8e0bd9207c8aab70e223a07a0b1ff62583`;
integration YAML SHA-256
`f39e7c326340f5f5681317626adef97f52d5d6f5ad3c138a7e3deb3b091d643d`.

**VERDICT: PASS WITH SCOPE.** The infinity checker passed 15/15, the parallel
profile checker 12/12, and compilation/diff controls passed.

For monic primitive `p,q`, `1<=deg p<deg q`, let `W` impose the finite-local
and literal-infinity protected conditions of C/298. If

    m in W \ C[p],

then the reviewed C/290 marked parallel-slice argument applies after replacing
its two coprime inputs by C/298's all-parameter birationality and fixed
infinity/finite profile. No other hidden coprime step remains. Consequently
`pi1(Y_(q+W))=Z` and `pi1(A2\Gamma)=Z`; the reviewed cyclic-complement source
consumer excludes the complete irreducible member for `mu>1`.

The sufficient dimension test `delta_bad < h_inf-h_R` correctly produces a
non-shear protected direction. The positive `(t^4+t,t^6+t^5)` family and the
deepest shear-only `(t^4+t,t^6+(3/2)t^3)` family are controls, not new closure
nodes.

The theorem is silent when `W subset C[p]`. It does not close deepest special
infinity, arbitrary `m'>1`, reducible supports, multibranch points or JC2.
