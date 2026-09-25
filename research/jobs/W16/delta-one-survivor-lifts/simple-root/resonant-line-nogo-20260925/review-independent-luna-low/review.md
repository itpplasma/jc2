# Independent review: resonant simple-root line no-go

**Disposition: both scoped claims verified.** Claim 1 is an exact obstruction for the actual source line under the stated resonant degree profile. Claim 2 is a valid symbolic control of the fibre identity, literal chart membership and Jacobian on `s=0`; its global power and Jacobian failures correctly prevent it from being a full-system pair. No full resonant-array exclusion follows.

## Claim 1: source-line injectivity is impossible

The frozen simple-root result supplies `p=dh`, `q=dk`, `r_A=hn`, `r_B=kn`, and `1<=n<=d-1` in the resonant alternative. Hence on the actual source line `L_a=V(s-a)`:

```text
deg(P|L_a)=p-r_A=h(d-n)=hN,
deg(Q|L_a)=q-r_B=k(d-n)=kN,
N=d-n>=1.
```

These are positive, and neither divides the other. For example, `hN | kN` implies `h | k`; since `gcd(h,k)=1`, this would force `h=1`, contrary to `h>=2`. The reverse divisibility similarly forces `k=1`.

The primary Gwozdziewicz PDF was checked directly: Theorem 1.1, printed p. 1, assumes an algebraically closed characteristic-zero field, a polynomial plane map with nonzero constant Jacobian, and injectivity on an actual source line; it concludes polynomial automorphism. Those hypotheses match the fixed pair `(P,Q)` over `C` and `L_a`. If the restriction were injective, the ambient automorphism inverse, restricted to the image curve, gives a polynomial left inverse for the line parametrization, so it is a polynomial embedding. García Barroso–Ploski, arXiv:1208.0913v1, Theorem 6.9, printed p. 24, states that for an embedding `(P,Q): K -> K^2` with both degrees positive and `gcd(m,n) not 0 mod char(K)`, one degree divides the other. In characteristic zero its extra condition is automatic. This contradicts the two degrees above.

Thus every hypothetical full resonant source solution with the frozen degree profile has a noninjective restriction on this same line. Further global rows could eliminate such solutions, but cannot make this line restriction injective while those degrees hold.

## Claim 2: exact control and its scope

The supplied exact checker passes. I separately expanded the fibre polynomials and checked `B0^2-A0^3=z^28 G0`, that `G0` is polynomial of order one, and the degrees and leading coefficients of the displayed two-variable `P,Q`. The stated factorizations are literal witnesses in `I=C[t,st,s^2t,c]`: `p0,q0` use `t`; `cR,cS1` use `c`; `s^6t^12=(s^2t)^3t^9`; and `s^9t^18=(s^2t)^4(st)t^13`. The checker's exact Jacobian calculation gives `J|s=0=1`; its collision values at `t=1,-1` agree coordinatewise.

The global assertions also check exactly: `Q^2-P^3` has `t`-degree 28 and coefficient `-3s^12` at `t^28`, while the coefficients of `t^29,...,t^36` vanish. Since the required power row has `deg_t(Q^2-P^3)<=8`, this is a forbidden coefficient. The coefficient of `s*t^0` in `J-1` is `6852/2641`, so the determinant is not globally constant. The example is therefore only a scoped control (with Jacobian specified on `s=0`); it is neither a Keller pair nor a full-array solution.

## Freeze and provenance audit

The freeze base is the current `HEAD` (`117ed60745402fe6964669866bd2287c9da192d9`). The SHA-256 values for the frozen result, verifier and candidate patch all match `freeze.json`; all five source paths in `input-hashes.txt` pass `sha256sum -c`. The compact verifier prints its success line. The repository has substantial unrelated worktree changes; I did not alter or stage them, nor did I edit graph, queue or plan state.

Independent literature read: Gwozdziewicz, *Injectivity on One Line*, arXiv:alg-geom/9305008v1, local PDF, Theorem 1.1 p. 1 and proof p. 2; García Barroso–Ploski, *An approach to plane algebroid branches*, arXiv:1208.0913v1, Theorem 6.9 p. 24, primary PDF version opened from arXiv. The latter explicitly includes the positive-degree and characteristic condition used here.
