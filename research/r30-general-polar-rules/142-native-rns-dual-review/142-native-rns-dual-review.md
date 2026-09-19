# Independent review 142: native mixed-chart cyclic dual

19 September 2026. This is an independent proof audit of
`140-native-rns-dual-discovery`. It reviews only the finite weighted local
certificate, its cutoff, and its declared adapter boundary. It does not edit
`PLAN.md`, the proof graph, the route ledger, or any authoritative status.

## Frozen candidate

The review was run at

```text
HEAD = 0ca03b08843e412bdc70a41ecd61c859d347e06f
```

The candidate inputs were frozen by these SHA-256 digests:

| input | SHA-256 |
|---|---|
| `140-native-rns-dual-discovery/140-native-rns-dual-discovery.md` | `551333e41a31a0a30c3a7e5ffc091373d6ea58cb27df44c480f70678dde73ee4` |
| `140-native-rns-dual-discovery/check_mixed_resonant_dual.py` | `ff1c8ce4595e088499357448c297c6a4ec7e01245bb1e29e62c990821d3de61c` |
| `resonant-terminal-compiler-20260919.md` | `57f5c6b560a4ecddd0d54d2a03c8c75dc4b9ba5f0ec1047a52d9953008e2ca4d` |
| `primitive-primary-mechanism-author-proof-20260919.md` | `52018048180c2276aad4da2feeca56e9e1e8f801ac94edbab7eda51c8d62c4c0` |
| `terminal-mate-resonance-20260919.md` | `a22c0e12c57a7117e83f5184a99a17efe0ae89f202aa24ad7630303da084070` |

The last hash is the frozen terminal-resonance input as recorded by the
candidate. The candidate itself and the checker are the load-bearing inputs
for this review.

## Checker replay and independent reconstruction

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/140-native-rns-dual-discovery/check_mixed_resonant_dual.py
```

Observed exact receipt:

```text
status = PASS_LOCAL_CYCLIC_DUAL_NOT_NATIVE_C_P
columns = 33
rows = 35
rank = 30
left_pairing = 1
ell_nonzero_entries = 9
checker_sha256 = ff1c8ce4595e088499357448c297c6a4ec7e01245bb1e29e62c990821d3de61c
```

I independently rebuilt the calculation without importing the checker. For

```text
B_c = (y*(x^2*y^3-1))^2 + t^3 + c*(x^4*y^4-x^2*y),
x=t^3, y=t^(-2)+v/3,
wt(t)=2, wt(v)=3,
```

the pullback is

```text
v^2+t^3+(4/3)t^2v^3+(20/27)t^4v^4+(2/9)t^6v^5
 +(28/729)t^8v^6+(8/2187)t^10v^7+(1/6561)t^12v^8
 +c*(t^6v+(2/3)t^8v^2+(4/27)t^10v^3+(1/81)t^12v^4).
```

The principal weight is `6`, every tail has larger weight, and the Jacobi
weight shift of the principal operator is `6-2-3=1`. Therefore a regular
series term of weight greater than `17` cannot affect target rows through
weight `18`. Enumeration gives exactly `33` source monomials of weight at
most `17`.

The independently reconstructed functional is

```text
ell_c(g) = [t^2]g
           -(27c/40)[v^3]g -(21c/20)[t^3v]g
           -(27/16)[tv^3]g -(9/10)[t^4v]g
           +(243/64)[v^6]g +(81/160)[t^3v^4]g
           +(9/20)[t^6v^2]g +(21/10)[t^9]g.
```

Direct symbolic expansion gives, for every `c` without inverting a
parameter,

```text
ell_c(J(B_c,t^i v^j)) = 0       whenever 2i+3j <= 17,
ell_c(t^2) = 1.
```

Thus the finite local equation `J(B_c,q)=t^2` is inconsistent for every
regular formal `q`. The chart determinant is `t^2`, so this is the correct
pullback of a unit original Jacobian. The no-negative-power step is also
properly scoped: `B_{c,v}(0,v)=2v` is nonzero as a polynomial, and the
finite-Laurent pole argument applies to a polynomial original mate.

## Scope audit

The certificate is a genuine finite weighted-jet left dual. It is not an
ambient cokernel-dimension argument and it does not depend on the displayed
generic rank. It proves a local obstruction on the explicit mixed slice

```text
(a,b,k,r)=(2,3,1,2),
Delta = c*x^2*y*(x^2*y^3-1),
mu = 0.
```

The candidate is correct to state that this does not classify the complete
canonical-kernel vanishing locus. It is also correct to avoid claiming that
the finite local matrix is the complete native finite-mate pencil.

## Verdict and first unsupported bridge

**VERDICT: PASS WITH SCOPE.** The finite weighted cutoff, the explicit
polynomial dual identities, the all-`c` parameter scope, and the local
no-mate consequence are correct.

The first unsupported global bridge is exactly the candidate's adapter:

```text
arbitrary globally minimal/RNS source
  => the exact canonical chart and the one-parameter residual slice.
```

Even after that chart is supplied, the following implication remains open:

```text
ell_c*C_loc(c)=0 and ell_c(e_loc)=1
  => ell*C_P=0 and ell(e_0)!=0
```

Here `C_loc` is a finite weighted local jet matrix, whereas `C_P` is the
complete native finite-mate matrix. No source-coordinate transport, cutoff
identification, or lifting of the local dual to `C_P` is supplied. The review
therefore certifies only the local exclusion and does not promote
`I_P != (1)` for arbitrary admissible RNS sources.

## Conditional suffix and nonclaims

If a source-faithful adapter supplies this exact chart, the local dual rules
out every polynomial Keller mate on the displayed residual slice. Nothing
here proves source-uniform coverage, complete native torsion, a Keller
counterexample, or JC2.

No repair is required within the reviewed local calculation. Reopening the
global claim requires a proved minimal/RNS-to-chart theorem and a separate
local-to-native-pencil dual adapter.
