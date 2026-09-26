# W16 source-degree terminal adapter across actual q charts

25 September 2026. Conditional source theorem for one hypothetical actual
Keller pair, in one fixed common linear source frame. The result includes a
singleton actual missing prime and charts with q_i>1. It narrows the source
degree profile; it does not transfer q=1 strict coefficient consumers.

## Scope and exact chart data

Fix one unchanged pair P,Q in C[x,y], with
`J_(x,y)(P,Q)=kappa in C*`. For every actual missing prime i in the
nonempty admitted finite set (which may be a singleton), use its actual
chart and the same source coordinates:

```text
x=w_i^(q_i),  u_i=w_i^(-1),
c_i=w_i^(n_i)y+beta_i(w_i),  n_i=q_i+e_i,
q_i,e_i>=1,  beta_i in w_i C[w_i],  T_i=C[u_i,c_i].
```

The chart morphism is the whole admitted chart, including u_i=0 and any
quotient point (in particular (u_i,c_i)=(0,0)); P,Q pull back to T_i.
For F(X,Y)=sum_(j=0)^D f_j(X)Y^j, its exact membership rows are

```text
H_(i,l,F)(w_i) = sum_(j=l)^D binom(j,l) f_j(w_i^(q_i))
                   (-beta_i(w_i))^(j-l) w_i^(n_i*(D-j)),
deg_w H_(i,l,F) <= n_i*D,     0 <= l <= D.
```

These are the reviewed source-image criterion for every row, not a
same-field q=1 intersection. Keep
`K_source=C(w_i^(q_i),y) subsetneq K_cover=C(w_i,y)` when q_i>1; no
identification of u_i with a source element is made. The chart Jacobian is
`J_(u_i,c_i)=-q_i*kappa*u_i^(e_i-1)`.

## Source-only terminal theorem

After finitely many lawful target shears, the same pair-generating ring,
all actual T_i memberships, and the nonzero constant source Jacobian are
preserved. In the resulting pair, write p=deg_y(P), s=deg_y(Q). Then

```text
p=d*h,  s=d*k,  gcd(h,k)=1,  h,k>=2,
lc_y(P)=alpha*rho(x)^h,  lc_y(Q)=gamma*rho(x)^k,
alpha,gamma in C*,  rho in C[x] nonzero.
```
Put R=deg_x(rho) and G=gcd(d,R), with gcd(d,0)=d. Every actual chart i
also gives the source-coordinate bound

```text
q_i*R <= n_i*d.
```
Moreover G>=3 for every hypothetical admitted source. Here G is the
Moskowicz source-degree invariant, distinct from any chart quotient order
g_i. These conclusions
use source degrees and source leading polynomials; q_i is never substituted
for a source degree.

### Proof of the leading form and finite shears

For an output F of y-degree D, the top row is
`H_(i,D,F)=f_D(w_i^(q_i))`. Hence
`q_i*deg_x(f_D)<=n_i*D` at every actual prime. If D=0, this row forces
f_0 to be constant. Thus neither P nor Q has y-degree zero, since a
constant output contradicts kappa!=0.

Write the leading y terms as `a(x)y^p` and `b(x)y^s`, with p,s>0. The
coefficient of `y^(p+s-1)` in the exact source Jacobian is
`s*a'*b-p*a*b'`; it must vanish because the Jacobian is constant and
p+s-1>0. Therefore `a^s/b^p` is a nonzero constant. Put
d=gcd(p,s), p=d*h, s=d*k, gcd(h,k)=1. Valuations at irreducibles of
C[x] give `a=alpha*rho^h`, `b=gamma*rho^k` for one nonzero rho in C[x].
The top rows give `q_i*h*R<=n_i*d*h` and
`q_i*k*R<=n_i*d*k`, hence `q_i*R<=n_i*d` for each actual i. This works
for one prime or any finite set, with no lower-row assumptions.

If h=1, replace `Q` by `Q-(gamma/alpha^k)P^k`; if k=1, replace P
symmetrically by `P-(alpha/gamma^h)Q^h`. The leading y term cancels.
Each is a triangular target automorphism, so it preserves C[P,Q] and the
source Jacobian. Since its pullbacks are polynomials in the old pullbacks,
it preserves every T_i membership and therefore every exact membership row
of the new outputs. A new output cannot have y-degree zero: the degree-zero
row makes it a constant, contradicting the nonzero Jacobian. Each shear
strictly lowers p+s. Recomputing the leading data and repeating must
terminate; at termination neither degree divides the other, so h,k>=2.
No source coordinate change is used during this reduction.

### Moskowicz source-degree filter

An admitted chart rules out automorphisms, including after the target
shears. If C[P,Q]=C[x,y], then x=H(P,Q) for a polynomial H. Pulling this
identity to the actual chart puts `u_i^(-q_i)` in T_i, since the outputs
lie in T_i. But `u_i^(-q_i)` is not in C[u_i,c_i]. This uses the actual
whole chart and works for q_i=1 or q_i>1, including a retained quotient
point; it does not assert u_i lies in K_source.

Apply the audited Moskowicz theorems to the terminal source pair. If R>0,
let A=gcd(p,deg_x(a))=hG, C0=gcd(s,deg_x(b))=kG, U=deg_x(a)=hR,
and V=deg_x(b)=kR. If G=1 or 2, then

```text
U/A=V/C0=R/G,  p/A=s/C0=d/G,  gcd(A,C0)=G in {1,2}.
```
Moskowicz Theorem 2.6 makes the pair an automorphism, a contradiction.
So G>=3 when rho is nonconstant.

If R=0, then G=d. For d=1 or 2, choose a sufficiently large prime L
and precompose the source pair by `(x,y)->(x,y+x^L)`. Choose L larger than
the x-degrees of all coefficients of P and Q as polynomials in y. The
constant leading y coefficients then give total degrees Lp and Ls, whose
gcd is Ld: a prime for d=1 and twice a prime for d=2. Moskowicz Theorem
1.1 makes this precomposed map an automorphism, hence the original pair is
an automorphism. This source precomposition is only an invocation of the
source theorem; it is not part of the chart-preserving reduction. Therefore
d>=3 and G=d>=3 when rho is constant.

## Exact scope boundary: q=1 consumers

The q=1 arbitrary-n exact-J reduction and its strict coefficient consumers
still require the q=1 same-field rows in `C[x^(-1),c]` for an actual q=1
chart (and any consumer-specific e,beta hypotheses). For q_i>1 the literal
rows are the H_(i,l,F) above, with `f_j(w_i^(q_i))`, in
`K_source subsetneq K_cover`; the chart Jacobian also has the q_i factor.
The source terminal form and G>=3 filter derive only from the top row and
the source Jacobian. They do not derive the q=1 lower-row recurrences,
the selected-cell rows, or the strict-delayed same-array consumer. Thus a
q>1 quotient point or a singleton q>1 chart does not satisfy those
consumers by implication.

The next implication is: for an actual q_i>1 chart and terminal source
profile with G>=3, use all H_(i,l,P), H_(i,l,Q) and the exact source
Jacobian to prove an incompatibility or exhibit a full compatible pair.
Alternatively, a q=1 consumer may be used only after an actual q=1 chart
and its complete consumer-specific membership rows are established in this
same source frame.

## Evidence, non-claims, and freeze target

The q>1 source-image criterion and chart Jacobian are independently
reviewed; the common-frame theorem supplies one source frame for every
actual prime, including a singleton, and retains the quotient-point chart.
The Moskowicz Theorem 1.1/2.6 arithmetic is independently audited for these
source profiles. The proof above connects those source-only statements to
the q>1 top row; it does not claim a fresh independent review of this
combined adapter.

No lower-row q>1 obstruction or full-array control is proved. No q=1 chart
is selected; no Kummer cover is identified with the source field; no
noninvertible Keller example or W16/JC2 conclusion is claimed.
