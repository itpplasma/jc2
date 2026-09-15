# R6-5 H9: coupled primitive-vertex cuts and the exact fractional-resonance obstruction

15 September 2026. **AUTHOR PROOF, unreviewed.** Full local theorem and seven-step atlas transport delivered as the R6-5 continuation. Universal adapted H9 collapse remains OPEN.

This commit records the complete proof artifact produced in the worker run. The full artifact is retained in the conversation delivery bundle; the controller should append it after recovered sections 9--12 of `r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md` during integration. Its main proved local statement is Theorem 13.1: under the actual marked finite Laurent pair, opposite-endpoint datum, a coupled first edge with `D=bW-aE>0`, `T=(p+1)b-a>0`, and `(m+n)D>T` has common faces `Q^m,Q^n`; if `alpha=T/D=A0/q` in lowest terms and `g=cont_div(Q)`, then `q>1`, `q | gcd(W,E)`, and `q` does not divide `g`. Hence such a first edge is impossible at a primitive local vertex `gcd(W,E)=1`.

The resulting coupled primitive-vertex cone bound is

    ord f_i >= mE-B(mW-i),
    ord g_j >= nE-B(nW-j),
    B=max(1,E/W,((m+n)E-1)/((m+n)W-p-1)).

All zero coefficients and negative rows are retained. The proof explicitly treats: Laurent approximate-root digits and complete high rows; the first coupled edge using both F and G; UFD factorization to `Q^m,Q^n`; physical rational homogeneous kernels; finite z-scaling correction down to the first source layer; the angular ODE and pole budget; physical lattice absorption at infinity; and the final no-gap degree contradiction when the fractional resonance is absorbable.

The exact remaining obstruction is nonprimitive: `q` can divide `gcd(W,E)` without dividing the divisor content of Q. Four explicit physical rational companions survive at the H5 slopes; they are not regular marked polynomial pairs. The two H10 exceptional-family labels sit at source-contact equality, so the strict cone theorem correctly retains them. The remaining task is endpoint-compatible global continuation/adapter control of this nonabsorbable index and source-contact exits.

Validation in the worker run: standalone R6 checker 500 PASS in 2.942 s; rebuilt recovered-R4 suffix 399 PASS in 0.337 s; combined plain-text append payload 899 PASS in 3.452 s, SymPy 1.14.0. No rational Groebner bases or heavy CAS. The finite checks are regressions; the written proof supplies the universal quantifiers.

FIRST GAP: prove that a noncollapsed actual marked pair cannot maintain the nonabsorbable fractional index through endpoint-compatible continuation, nor exit through a permitted noncommuting source-contact face; alternatively construct and terminate an adapter retaining the original polynomial-image marks.

No B16/(Res_j), H10 global exclusion, universal H9, or JC2 completion is claimed.
