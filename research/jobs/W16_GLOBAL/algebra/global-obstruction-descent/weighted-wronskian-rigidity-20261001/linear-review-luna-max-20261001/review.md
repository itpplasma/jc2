# Independent Luna MAX proof audit: exclusion of linear Wronskians

Requested reviewer provenance: **gpt-6-luna, MAX reasoning**. Serving identity
was not independently queried. This review audits the frozen proof candidate
and does not alter candidate or authority state.

## Verdict: REPAIR, theorem survives

The all-degree exclusion of `deg_x W=1` is valid after one explicit case
split. There is no substantive counterexample or failed theorem bridge. The
first unsupported step in the frozen text is its assertion that the affine
linear field in the degree-one `B` case can be diagonalized when `n=m`.
It cannot: Section 3's similarity identity would make its linear part similar
to the scalar matrix `n*kappa*I`, which would force equality with that scalar
matrix, while the displayed Lienard matrix has off-diagonal entry `1`.

**Exact repair:** at a root of the degree-one `B`, if `n=m`, immediately
contradict similarity of

    dE = [[0,1],[-n^2*kappa^2,2*n*kappa]]

to `n*kappa*I`; do not diagonalize this repeated-eigenvalue matrix. Continue
the affine eigenweight argument only for `n!=m`; after interchanging outputs
if needed, take `n<m`. Then the eigenvalues are distinct, the affine field is
diagonalizable, and the only monomial of weight `n*kappa` is `xi`, so `P`
is affine linear, contradicting `deg_x P=n>=2`. With this case split the
candidate's theorem `deg_x W>=2` follows.

## Frozen-input audit

Base `ac21074f046929ea778f2e0f0520d9123e2ddef0` resolves in the repository.
The candidate/result SHA-256 is
`c572bf7cec50e31bd6028b3d0c9fd7d6383aaff40d048d228eba03932491d9ae`; the
addition-patch SHA-256 is
`abdc54a5c19c5eaba1edf28bdb0d4bb34bc3fba3135d8245bdb44236a4bae90d`.
All eight file digests listed in `linear-freeze.json`, including the declared
prior review dependency, recomputed exactly.

## Independent reconstruction of the remaining proof

**Depression and source identity.** For `W=a(y)x+b(y)`, its coefficient of
`x^(n+m-2)` is `mA_1-nB_1`, which must vanish. The actual polynomial shear
`x_old=x-A_1(y)/n` simultaneously removes the next coefficients; its inverse
is polynomial and its determinant is one. It preserves monicity, the two
x-degrees, the constant Jacobian, and linearity of `W`. Since `n,m>=2`, the
coefficient being removed has degree at least two, so the relation is forced.

**Euler identities and Lienard form.** Direct differentiation gives
`V_x-W_y=(n+m)kappa`, `E(P)=n*kappa*P`, and `E(Q)=m*kappa*Q` for
`V=nP Q_y-mP_yQ` and `E=V partial_x-W partial_y`. Integrating the first
identity yields
`V=(a'/2)x^2+(b'+(n+m)kappa)x+d(y)`. In `E(P)`, the x^(n+1) coefficient
is `n a'/2`, while `W P_y` has degree at most `n-1`; hence `a'=0`. The
x^n coefficient then gives `b'+(n+m)kappa=kappa`. Thus `a` is a nonzero
constant, `W=a x-(n+m-1)kappa y+b_0`, and `V=kappa x+d(y)`.

The coordinate change `(x,y)->(y,z)` with `z=-W` is affine with determinant
`a!=0` and polynomial inverse. In these actual source coordinates,
`E=z partial_y+(lambda z+B(y))partial_z`, with
`lambda=(n+m)kappa`. The identities for `P,Q` remain polynomial identities
under this affine map.

**Equilibria and roots of B.** At any equilibrium, `E=0`; differentiating
`d(P,Q)E=diag(n*kappa,m*kappa)(P,Q)` there gives
`d(P,Q)dE=diag(n*kappa,m*kappa)d(P,Q)`. The Jacobian stays invertible under
the affine source change, so these matrices are similar. Equilibria are
exactly `(y_0,0)` with `B(y_0)=0`, and
`dE=[[0,1],[B'(y_0),lambda]]`; similarity forces
`B'(y_0)=-nm*kappa^2` at every root. If `B` is identically zero, its
Jacobian matrix has determinant zero at its equilibria, an immediate
contradiction. If `B` is nonconstant, it has roots over `C`, all simple.
For degree `N>=2`, partial fractions of `1/B` give
`sum_{B(alpha)=0} 1/B'(alpha)=0`, since `1/B=O(y^-N)` has no y^-1 term.
The forced common derivative instead makes that sum
`-N/(nm*kappa^2)!=0`. Hence nonconstant `B` has degree one.

**Zero-free constant B.** If `B=B_0!=0`, the candidate's shift
`v=z+B_0/lambda` gives
`E=(v-B_0/lambda)partial_y+lambda v partial_v`. For a nonzero polynomial
eigenfunction `f=Σ f_k(v)y^k` with eigenvalue `rho`, its highest-y
coefficient satisfies `lambda v f_k'=rho f_k`. A nonzero polynomial
solution requires `rho/lambda` to be a nonnegative integer. The two required
eigenvalues have ratios `n/(n+m)` and `m/(n+m)`, both strictly between zero
and one. Thus neither `P` nor `Q` can exist. This argument makes no
surjectivity assumption and does not assume the target origin has a preimage.

**Distinct-eigenvalue affine case.** After the exact `n=m` repair stated
above, the case remaining has `n!=m`. The equilibrium's linear part has
these distinct eigenvalues, so it is diagonalizable by an affine source
change. With `n<m`, `E=kappa(n xi partial_xi+m eta partial_eta)`. Every
monomial in `P` must satisfy `ni+mj=n`, leaving only `xi`; hence `P` has
total degree at most one, contradicting its original x-degree. Total degree
at most one is preserved by the invertible affine source changes, so this is
a valid contradiction in the original source.

Finally, the frozen, independently reviewed `W=c(y)` theorem excludes
`deg_x W<=0`: `W=0` forces `J=0`, and nonzero `c(y)` cannot coexist with
constant nonzero `J` for `n,m>=2`. Together with the repaired linear case,
this yields `deg_x W>=2`. It yields neither `deg_x W>=min(n,m)` nor a
selector forcing low degree, nor a JC2 conclusion.

## Corroboration and limits

I ran the frozen exact oracle under a 120-second CPU and 1-GiB address-space
cap. It passed the Euler identities, the sharp automorphism and degree-one
controls, equilibrium similarity, residue identity, affine eigenspace check,
and nonlinear single-eigenfunction mutation. These finite controls are
corroboration, not the universal proof. The first repair is only the repeated
eigenvalue case split above; the all-degree theorem survives unchanged.
