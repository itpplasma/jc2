# RNS generator compression: exact failure boundary

**Evidence class:** AUTHOR-DERIVATION; independent Luna review PASS WITH
SCOPE. No RNS closure is claimed.

## Exact transition

Keep the complete state

```text
P = F_i + R_i,   Q = G_i + S_i,   K_i = 1 - J(F_i,G_i).
```

Then

```text
J(F_i,S_i) + J(R_i,G_i) + J(R_i,S_i) = K_i.
```

If exposed residual faces are `(R_i)_0=mu*B^p` and `(S_i)_0=nu*B^q`,
the exact face subtraction is

```text
F_(i+1)=F_i+mu*B^p,  R_(i+1)=R_i-mu*B^p,
G_(i+1)=G_i+nu*B^q,  S_(i+1)=S_i-nu*B^q,
```

and the defect changes by

```text
K_(i+1) = K_i - nu*q*B^(q-1)*J(F_i,B)
              - mu*p*B^(p-1)*J(B,G_i).
```

At the first step this retains the old `H` cross-brackets. Resetting the
defect to `1`, or replacing the accumulated generators by the new common root,
is not an identity-preserving descent.

## What is and is not proved

For one fixed weight, deleting finitely many exposed polynomial components
terminates as support bookkeeping. It does not imply that the terminal pair is
a legal target shear, a polynomial mate, or a state with `K_i=0`. Mixed
brackets between distinct generators remain. A sufficient extra hypothesis
would be global membership in one algebra `C[H,B]`; then the chain rule forces
`J(H,B)` to be a nonzero constant and the reviewed no-mate consumer applies.
That membership is precisely the missing adapter.

## Exact negative control

In `C[x,y]`, let `f=x+y`, `g=xy`, `h_n=x*y^n`, and `T=C[f,g,h_2]`.
The identity

```text
h_(n+1) = f*h_n - g*h_(n-1)
```

gives an infinite sequence of exact one-step upper-face cancellations for
`w(x)=2,w(y)=1`, while

```text
in_w(T) = C + x*C[x,y]
```

is not finitely generated. Its numerical semigroup is already `<2,3>` and
does not change. The axis identification `a(t,0)=a(0,t)` proves the stated
initial-algebra description. This is deliberately non-Keller: gradients of
`f,g,h_2` at the origin cannot yield a constant-Jacobian pair. It refutes
generic “local drops imply global generator termination” claims, not a
Keller-specific RNS theorem.

## Review verdict and first unsupported implication

Luna independently passed the transition and control, with the scope above.
The exact open implication is

```text
coupled RNS identity + native support
  => a polynomial compression removing all accumulated cross-brackets,
     preserving the literal rectangles, and decreasing one global rank.
```

The non-Keller control cannot be promoted to a universal counterexample. The
result retires numerical-semigroup stabilization and face-count termination as
standalone closers; a new rank must use the full Keller identity and a genuine
source adapter.
