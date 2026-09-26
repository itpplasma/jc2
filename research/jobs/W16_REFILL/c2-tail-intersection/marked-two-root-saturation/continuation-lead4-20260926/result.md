# Marked-root saturation after the first tail cut

26 September 2026. This continuation keeps the two marked roots `a != b` in
the same source coordinate and retains one pair of coefficient arrays. It
does not obtain a later-tail incompatibility. The exact global degree budget
leaves no room for additional zeros of the prescribed leading coefficient,
but the later tail rows have not been shown to force such zeros.

## Frozen source and root budget

Keep the selected `[3,1]`, `delta=1`, `c2!=0`, even `d>=4` carrier, with

```text
P=sum_(i=0)^p a_i(s)t^i,   Q=sum_(i=0)^q b_i(s)t^i,
W=Q^h-P^k=sum_(i=0)^w g_i(s)t^i,
p=dh, q=dk, w=d(hk-h-k)+2,
S=sigma*(s-a)^3*(s-b), rho=gamma*S^(d/2), a!=b,
a_p=rho^h, b_q=rho^k, g_w=delta*rho^(hk-h-k)*S.
```

Write `L=hk-h-k`, so `w=dL+2`. Since `rho=gamma*S^(d/2)`, the last
identity gives

```text
g_w = c*S^(dL/2+1) = c*S^(w/2), c!=0.
ord_a(g_w)=3w/2,   ord_b(g_w)=w/2,
deg_s(g_w)=4*(w/2)=2w.
```

These are integers because `d` is even and `L` is odd. The complete literal
membership rows give `deg_s(g_w)<=2w`; hence equality holds and the two
marked factors exhaust the entire divisor of `g_w` (up to its scalar). If a
coupled all-row argument proved even one further order of vanishing of `g_w`
at either marked root, it would contradict this exact degree budget. No such
implication follows from the first zero-support row alone, as the reviewed
same-array `d=4` control passes that row with both distinct marked roots
present.

## Later tail system on the unchanged arrays

For every ordinary index `n>=1`, retain the common coefficients of the same
pair and put

```text
ell_n=[t^n](sum_(i<n)b_i*t^i)^h-[t^n](sum_(i<n)a_i*t^i)^k,
j_n=sum_(i=1)^(n-1)((n-i)*a_i'*b_(n-i)-i*a_i*b_(n-i)'),
tau_n=kappa*[n=1]-j_n,  r=b_0^h-a_0^k,  R_n=g_n-ell_n.
```

The exact power and Jacobian rows on `(a_n,b_n)` have determinant `n*r'`.
Since `r'` is a nonzero polynomial in this branch, their same-array
polynomial solvability conditions are

```text
r'*a_n = a_0'*R_n-(h/n)*b_0^(h-1)*tau_n,
r'*b_n = b_0'*R_n-(k/n)*a_0^(k-1)*tau_n.       (B_n)
```

For all `n>w`, `g_n=0`; thus every later row requires divisibility of the
two displayed numerators by this same `r'`. At `n>w+1`, these numerators
depend on the full preceding coefficients through `ell_n,j_n`. Evaluating
them at `a` and `b` is legitimate, but it supplies a divisibility condition
there only if `r'(a)=0` or `r'(b)=0`, respectively. Here `a,b` are the
marked roots of the *top* profile `S`; `r=b_0^h-a_0^k` is the unrelated
bottom residual. The current hypotheses do not identify either marked root
with a root of `r'`. Thus the first missing bridge for this proposed
root-saturation is a same-array consequence relating the top marked divisor
to the bottom `r'` divisor. Even if such a relation were established, the
numerator conditions involve the full preceding coefficients and do not
by themselves imply vanishing of `g_w`: `g_w` is not a free variable in
`(B_n)`. I find no derivation of an extra order on `g_w` or another
contradiction.

The degree drops must remain explicit. If `n>p`, set `a_n=0` in both rows;
if `n>q`, set `b_n=0`; for `n>max(p,q)`, the full pair of tail conditions is
`R_n=tau_n=0`. These constraints still involve the same lower arrays. A
rootwise calculation that divides by `r'`, `rho`, or a leading coefficient
would discard precisely the possible marked-root conditions and is not a
valid saturation argument.

## Chinese remainder and the remaining bridge

The ideals `(s-a)^A` and `(s-b)^B` are comaximal for every finite `A,B`,
without moving either root. Therefore finite prescribed jets at the two
roots can be interpolated by a polynomial of degree at most `A+B-1`. The
membership projections allow `deg_s(a_n)<=p+2n` and
`deg_s(b_n)<=q+2n`; these bounds alone do not prohibit simultaneous finite
jets. Conversely, interpolation of selected jets is not a polynomial
solution: it does not enforce all the coupled `(B_n)` rows, the full reversed
power identity, the full Jacobian identity, or every `H_j^P,H_j^Q` row.

Thus the attempted local-saturation route stops at a precise missing
implication: first derive, from the complete same-array power/J/H system, a
relation between the marked top divisor `(s-a)^3(s-b)` and the bottom
divisor of `r'`; then derive an extra marked-root order or a nonzero joint
cokernel class whose degree exceeds the available coefficient budget. The existing `n=w+1`
control is a hostile falsifier to any argument using that row or finite
two-root jets alone. A full-source falsifier to a later exclusion would be
one fixed `P,Q in I` satisfying the exact power identity, every Jacobian row,
all membership rows, prescribed top data, and `kappa!=0`.

**Scope:** conditional on the reviewed selected `q_chart=1,n=3,beta=s`
carrier, `[3,1]`, even `d>=4`, `c2!=0`, and the same exact-J pair. This is a
scoped mechanism block, not a full-array no-go, source-admission result,
integrality proof, W16 closure, or JC2 conclusion. No independent behavioral
oracle applies; no computation or verifier was run.
