# Two cubic roots: shared ODE principal parts and first-row fit

25 September 2026. **Narrowing only; no full-array verdict.** In the selected
`q_chart=1,n=3,beta=s` carrier, the degree-six ODE profile with two distinct
cubic roots has one shared rational correction. Its two local principal parts
have opposite double-pole coefficients. They are compatible with the marked
coordinate `s` through the first vanishing power row and the top two membership
rows in one retained even-degree profile. This does not solve all R/J/H rows.

## Scope and inputs

Assume the reviewed source-filtered branch

```text
S_ode = sigma*(s-a)^3*(s-b)^3, a!=b,
even d>=4, h,k>=2, gcd(h,k)=1,
p=d*h, q=d*k, L=h*k-h-k, w=d*L+2, D=d*(h+k)-2.
```
The roots remain at their actual marked-coordinate locations `a,b`; no source
translation is used. The root-order input forces the common root polynomial
`R=(s-a)^3(s-b)^3` after scalar absorption and
`A0=alpha*r^h ∝ R^(p/2)`, `G0=c0*R^(w/2)`. Put `Y=R*Z`. The even-d ODE is

```text
R*Y' - (1/2)*R'*Y = eta*R, eta!=0.
```

For `Delta=b-a`, direct substitution gives its unique polynomial solution
of degree at most three:

```text
Y = -4*eta/Delta^2 * (s-a)*(s-b)*(s-(a+b)/2),
Z = -4*eta*(s-(a+b)/2)/(Delta^2*(s-a)^2*(s-b)^2).
```
Thus the full principal part at `a` is
`(2*eta/Delta^3)*(s-a)^(-2)` with zero residue; at `b` it is
`-(2*eta/Delta^3)*(s-b)^(-2)` with zero residue. The coefficients are tied
by the same `eta` and `Delta`; they are not independent local choices. Also
`Z=O(s^-3)` at infinity, so `s^2 Z=O(s^-1)` in the marked coordinate.

## Marked-coordinate first rows

For the same coefficient arrays, write

```text
P=t^p*A(s,z), Q=t^q*B(s,z), W=t^w*G(s,z), z=t^(-1),
A=sum A_i*z^i, B=sum B_i*z^i, G=sum G_j*z^j.
```
The first corrections must obey the first exact power row (as `D>1`):

```text
h*B0^(h-1)*B1 - lambda*k*A0^(k-1)*A1 = 0.
```
The forced ODE fixes

```text
Z = G1/G0 - (w/p)*A1/A0.
```
The top two literal membership rows in the actual coordinate `s`, equivalently

```text
U_P=s^2*A1-p*A0,   U_Q=s^2*B1-q*B0,   U_W=s^2*G1-w*G0,
deg(U_P)<=3p-1, deg(U_Q)<=3q-1, deg(U_W)<=3w-1,
```
are compatible with these conditions in an explicit admissible profile. Take
`d=4,h=2,k=5`, so `p=8,q=20,w=14,D=26`, choose the unshifted distinct
locations `a=2,b=5`, and normalize nonzero leading scalars to
`A0=R^4, B0=R^10, G0=R^7`. With `Q_A=floor(A0/s^2)` and
`A0=s^2*Q_A+rem_A`, `deg(rem_A)<=1`, set

```text
A1=p*Q_A,
B1=q*R^6*Q_A,
G1=G0*Z+(w/p)*(G0/A0)*A1.
```
These are polynomials in the marked variable `s`; they satisfy the displayed
first power row and ODE definition of `Z`. Their residuals are polynomial and
meet all three degree caps. In particular, the marked point `s=0` has not
been moved to either ODE root. `verify_first_rows.py` checks these identities
exactly over `Q(eta)[s]` for `a=2,b=5`.

This example is only a first-row compatibility witness. It does not assert
that the chosen coefficients arise from a complete pair. In general profile
parameters, the actual first-row interpolation problem must still be solved
with the simultaneous power-row relation; the example suffices to rule out an
exclusion based only on the two local ODE principal parts or the top two
membership degree caps.

## Full system retained; first unresolved bridge

Any full lift still requires the same arrays to satisfy every coefficient of

```text
B^h-lambda*A^k = z^D*G
```
and every Jacobian row

```text
E_m = sum_(i+j=m) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
    = h*kappa*[z^(m-1)]B^(h-1), for all m>=0, kappa!=0,
```
plus every literal row `H^P_j,H^Q_j` for `0<=j<=p,0<=j<=q` from the reviewed
selected-carrier system. The witness checks neither the later power rows nor
`E_m` beyond the ODE-level first correction; it does not check the complete
membership arrays. No zero-J control is used.

**Precise unresolved bridge:** determine whether the two-root first-correction
compatibility can be extended to one polynomial `A,B,G` satisfying the full
finite power identity, all nonzero-kappa Jacobian rows, and every marked
membership row. No all-row nonzero-kappa control, uniform exclusion, or source
admission is established here.

## Reproduction and freeze

Run from the repository root:

```sh
python3 research/jobs/W16/delta-one-survivor-lifts/two-cubic-roots/children/dual-root-20260925/verify_first_rows.py
```
Expected output is `PASS: shared two-root ODE; R_1; marked top-two P/Q/W rows; a,b retained`,
followed by the fixed profile and the explicit notice that higher rows are not
tested. Exact base and artifact hashes are in `freeze.json`.
