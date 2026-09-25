# Independent audit: strict-tail-control

**Verdict: PASS, scoped first-gap report.** The fixed-profile system and zero-J control are correctly stated after replacing the claimed queue snapshot by its current provenance caveat below. No claim of a nonzero-J solution or all-profile exclusion follows.

## Freeze and provenance

- Current checkout HEAD: `638e6689db33b17fec5a14e9947e5e32feec6b5d` (`Record reviewed W16 delta-one control`). The named downstream base `7c5a216578e7f41fe57226079e6d3c55d95c809a` exists, and the source base `a3342a3e4f415bdecdd76a2ff0a1a4e62521eaea` is an ancestor of it. The downstream candidate patch applies as a new-file patch and its SHA-256 is `7c8dcc5a934d5c7d30209328f8bdf5b7c6036ae9df437f2fc0d7dc169c4bbf87`.
- The result hash is `33f82685b03d9f3707cc9dc679ba0e946c23b1673f803ab5589ffbaf1636e675`; freeze hash is `2db6d21dc87db48a545c6f1e619fad8ac0e745621f398f15c85ca4e3ccdb687a`. Both match the packet freeze.
- The source result, source freeze, and referenced v2 review match their recorded hashes. The v2 review freeze says PASS, though the parent `nonpower-rigidity/freeze.json` still has `review_status: PENDING-INDEPENDENT-LUNA`; the downstream prose correctly relies on the separately frozen v2 review rather than treating that stale field as a theorem status.
- **Input mismatch:** this packet freeze claims `docs/queue/w16.yaml` hash `a17fdd6e0831925a218f25a974edc7506577a2c26c514f32b9fe33ccf728b63d`; current bytes hash to `cea8c5928ab9fbfe3e25e787adf155ebd77c321f2a170aa8ccb277c88d96f0f9`. Its `docs/proof-graph.yaml` hash `52f1c4a87b5632d6ad780af5321f7f888223c10362d14cb9870e442aca24c2f8` differs from current `cb909cb5148d7fd5f7fbb6981238849fe6083ff4c9b1b006e7032efbdc883c74`. Both current files are modified/uncommitted in this checkout; the recorded hashes are not the bytes now available. At the named downstream base, queue and graph hash to `b1ef7ec7e4201d2b11ef6cb4e182e44910d236f9d2dc05b714f79a26d35812af` and `bd5c6a3480e7b6be538e741b0e1b0e4177cdbe13c2fbd0c7702922809feabd01`, respectively, also not the freeze hashes. The queue entry’s task/state/result pointers are textually the same in source-base/current snapshots, but exact frozen context cannot be reproduced from the checkout. Source freeze’s `docs/queue/w16.yaml` hash (`1da8a0aa...`) likewise differs from bytes at its stated base; its `docs/proof-graph.yaml` is consistent with its base (`bd5c...`).
- Freeze patch hash equals the candidate patch bytes. `proof_context.py status` cannot be run in this shared state: YAML parsing fails at `docs/proof-graph.yaml:1171` on an unquoted colon. No shared files were altered by the audit.

## Reconstruction

Use `d=2`, `R=s^3(s-1)`, `h=2`, `k=3`, `p=dh=4`, `q=dk=6`, `w=6`, `D=6`, `delta=3`. The relation `D+delta=d(h+k)-1` holds. The Kummer criterion has `e=2,S=R`; `g=2/s^2` gives `R g' +(R'/2)g=1`. Equivalently, with `T^2=R`, `d(2T/s^2)=ds/T`. Thus the forced exactness test passes and supplies no contradiction.

Write `A=Σ_{i=0}^4 a_i z^i`, `B=Σ_{j=0}^6 b_j z^j`, with `a_i=p_{4-i}`, `b_j=q_{6-j}`. The full power equation is all six zero coefficients of `z^0..z^5` in `B^2-A^3`, with `g_j=[z^{j+6}](B^2-A^3)` for `j=0..6`; `g_0=gamma R^3`, `gamma≠0`. The coefficient of `s` in the Jacobian rows is `Σ_{i+j=r}((6-j)a_i'b_j-(4-i)a_i b_j')=kappa 1_{r=9}` for all `r=0..10`. Differentiating the residual equation yields the listed 11 rows `Σ((6-j)a_i'g_j-(4-i)a_i g_j')=2kappa b_{r-3}`, with out-of-range `b` zero. These index ranges and derivative coefficients are correct.

For membership, expansion in the fixed chart gives `H_j(F;u)=Σ_{i=j}^m(-1)^{i-j} binom(i,j)u^{2i+j}f_i(1/u)`. Taking `m=4,6` gives all five P and seven Q rows. The degree bound follows by expanding a source monomial `s^a t^i` at `s=1/u,t=u^3c-u^2`: its `c^j` contribution has `u` exponent `3j-2(i-j)-a=2i+j-a`, so polynomiality requires `a≤2i+j≤2i+m`.

For the control `P=R^2t^4+eta`, `Q=R^3t^6+(3/2)eta R t^2+1/2`, direct expansion gives

`Q^2-P^3=t^6(R^3-(3/4)eta^2R^2z^2+(3/2)eta Rz^4+(1/4-eta^3)z^6)`

under `z=t^{-1}`. Every H-row is polynomial: the top terms have factors `(1-u)^2` and `(1-u)^3`; the `t^2` term contributes only for `j≤2` with factor `(1-u)`, and the constants only at `j=0`. Direct differentiation gives both mixed products equal to `12R^4R't^9+6eta R^2R't^5`, hence `J=0`. The control is not a Keller pair. It verifies compatibility only after dropping `kappa≠0`.

## Scope and first gap

The first unresolved bridge is same-pair compatibility of all power, Jacobian, and membership rows with `kappa gamma≠0`. The exactness primitive and zero-J example leave that bridge open. The finite-profile discriminator is correctly scoped: even an exact empty solution set for this coefficient system would exclude only `d=2,R=s^3(s-1)` and this degree tuple in the selected carrier, not other strict profiles, chart admission, `q_chart>1`, W16, or JC2. Preserve all rows and leading nonzero parameters in any elimination.
