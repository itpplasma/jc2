# Complete-tail transport and a moving-root formal Keller lift

12 September 2026. AUTHOR PROOF, independent review pending. Original
unrestricted JC2 remains OPEN. This is not an original-plane polynomial
Keller counterexample or a terminal proof.

## Correction to the earlier diagnostic

The degree-seven bracket statement in varying-approximate-root-digit-compensation.md
is withdrawn by the corrected checker in commit a68ab65. Its polynomial-part
routine omitted all positive D-powers and the quotient carried from row one
into row zero. With the complete positive part, the same h2 tangent has

    (delta A) B_t - A_t (delta B) = 14077/14178,

not a nonconstant polynomial. An independent Laurent projection reproduces
both B and delta B. The four-by-four digit rank and mixed tangents are
unchanged. Any dashboard or proof-graph statement using the old degree-seven
obstruction must be read subject to this explicit correction.

## 1. Exact moving-root derivative, with every later tail retained

Let K be a characteristic-zero differential field, with derivation delta,
and delta(t)=0. Let D in K[t] be monic of degree beta>=2. Set

    S_- = sum_(j>=1) R_j D^(-j),    deg_t R_j < beta.

Use Euclidean division to define Q_j,E_j by

    R_j delta(D) = D Q_j + E_j,    deg_t E_j < beta.

Since deg_t delta(D)<beta, this division has only one carry. The exact
canonical coefficient of D^(-j) in delta(S_-) is

    (nabla_delta R)_j = delta(R_j) - j Q_j - (j-1) E_(j-1),

where E_0=0. The same formula holds for delta=partial_t, using delta(t)=1
instead. Proof: differentiate each summand and divide its product with
delta(D) once by D. The quotient stays in row j; the remainder enters row
j+1. No later canonical row enters an earlier row. This is an identity in
the Laurent completion, not a truncation of the later tails.

It does NOT say delta(C_h)=0 or prove any digit divisibility. The canonical
rows depend on both C and D, so the mixed derivative coupling remains.

## 2. Complete-tail scalar bracket theorem

Let A be monic of degree n=p*beta in t. Let

    S=Phi(A)=sum_r a_r A^(r/p),    delta(a_r)=0,
    B=[S]_+,    S_-=S-B,

with finitely many positive columns and a well-defined Laurent expansion
at t=infinity. Suppose exactly

    R_1=...=R_(p-1)=0,    R_p=sigma*t+rho.

Retain every later R_j. Then

    delta(A) B_t - A_t delta(B) = n delta(sigma).

Proof: the exact tail has Laurent form

    S_-=sigma*t^(1-n)+O(t^(-n)).

The chain rule gives the bracket as A_t delta(S_-)-delta(A)(S_-)_t.
Monicity gives deg_t delta(A)<=n-1. Its Laurent expansion is therefore
n delta(sigma)+O(t^(-1)). The bracket of A and the complete B is a polynomial
in t, so all negative powers vanish and the identity follows. In particular,
if sigma is affine with derivative 1/n, the complete bracket is exactly one.
No assumption on later tails or fixed D was used.

Scope: these are the unweighted coefficient-chart equations with constant
Magnus coefficients. Source-weighted/hatted columns with varying coefficients
have extra derivative terms; the theorem must not silently be applied there.

## 3. All-order integration of the corrected two-digit witness

Use the six-variable state and all six nonzero Magnus constants in the
corrected checker. Order the six tail coefficients as

    F=([t]R1,[1]R1,[t]R2,[1]R2,[t]R3,[1]R3),
    x=(u1,u0,v1,v0,d1,d0),    x0=(0,1,1,-1,0,0).

The exact determinant is

    det(dF/dx)(x0) = 70385/129140163 != 0.

Thus there is a unique x(z) in Q[[z]]^6 with x(0)=x0 satisfying

    F(x(z))=(0,0,0,0,-5/81+z/6,0).

This existence is not inferred from a bounded replay: at each order m the
new coefficient of x occurs linearly with the SAME invertible matrix
(dF/dx)(x0); all other terms are determined by earlier coefficients. Solve
that linear system recursively. This proves existence and uniqueness at
every order.

The first coefficient is

    x1=(-24642/14077, 8325/14077, -5625/28154,
        -3330/14077, 0, 14178/14077).

Consequently D varies, both digit polynomials remain nonzero, the scalar
constant rho remains zero, and the complete A(z,t),B(z,t) in Q[[z]][t]
satisfy A_z B_t-A_t B_z=1 identically by Section 2. This is stronger than
mere tangent survival, but still only a formal coefficient-chart family.

## 4. Revised first gap

The purely local claim that full bracket compatibility prevents these mixed
D/digit tangents from integrating is false. Any successful universal producer
must use hypotheses absent here: marked source-root action, both proper-power
endpoints, and original-plane polynomial descent. No finite-jet obstruction
using ONLY these unweighted tail equations and their complete bracket can
exclude the formal family above. This does not settle the admissible global
multi-digit problem and does not identify its coefficient cover with the
original source plane.
