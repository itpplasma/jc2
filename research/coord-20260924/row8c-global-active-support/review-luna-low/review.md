PASS WITH SCOPE — no invalid bridge found in the frozen CAP proof.

- All freeze hashes match exactly, including base `0df867a1…`, proof, checker, and pinned dependencies.
- `check.py` exits 0. Its automorphism calibration independently gives \(W=9\), axis contributions \(3+6\), nine simple affine zeros, and no boundary zeros; the support controls all give \(C=8\).
- The CAP identity is valid for an actual polynomial Keller pair:
  \[
  C(P)=W(P)-\deg P(x,0)-\deg P(0,y)
      =\sum_{a_Z>0}a_Z f_Z n_P(W_Z).
  \]
  The Laurent degree computation, axis terms, and residue factors are correctly included.
- The boundary argument correctly excludes a \(Q\)-pole on every positive-\(t\) \(P\)-dicritical using
  \(dx\wedge dy=-dt\wedge dB/B\), and the finite-normalizer correspondence retains index-one and residue-degree contributions. No hidden vertical or isolated terms remain after choosing a generic fibre.
- The split-face application is correct under its stated complete-active-projection hypothesis: the two index-three primes contribute \(4\), while all further positive-\(t\) active/ramified primes contribute at least \(2\). Unramified omissions remain included.
- The D0 conclusion is only local: with the full stated leading data, any additional \(a_Z>0\), \(v_Z(B)=0\) prime must lie over \(B=1\), so the D0 centre is exhausted. It does not exhaust other boundary centres.

Scope limits are essential: active primes with \(v_Z(xy)\le0\), additional centres, coincident split images, and arbitrary active components survive. Thus row8c and JC2 remain OPEN; no global exhaustion or Q54 exclusion follows.