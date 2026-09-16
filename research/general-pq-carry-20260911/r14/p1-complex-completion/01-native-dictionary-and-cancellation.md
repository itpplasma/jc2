# Original-polynomial dictionary and a sharp finite cancellation control

2026-09-16. AUTHOR-PROOF / NEGATIVE CONTROL; independent review pending.
This is not H9, H10, unrestricted JC2, or a counterexample to JC2.
Repository and exact source pins are recorded in sources.json.

## 1. Consumer signature, not a coverage provider

Let P,Q be the ORIGINAL source polynomials after only the actual recorded,
legally transported source changes. All their coefficients, including prescribed
zeros, are retained in finite supports S_P,S_Q. A supplied record must specify
all source, starting-face, opposite-endpoint, and normalization equations.
A rectangle alone does not specify that list.

The field is C. The source is J_xy(P,Q)=kappa != 0. A positive-contact record
additionally supplies m,n,D,E,H,R,A(t), Lambda with

    1<m<n, gcd(m,n)=1, alpha=mD, beta=nD, S=alpha+beta,
    M=mnD, R-H=S, H>=1, A(t) in C[t],
    Phi: x=A(t)+z*t^R, y=t^(-H),
    F=Phi(P), G=Phi(Q), deg_t F=alpha, deg_t G=beta,
    h=[t^alpha]F, k=[t^beta]G,
    deg h=mE, deg k=nE,
    C=beta*h'*k-alpha*h*k'=-H*kappa,
    Lambda=lc(k)^m/lc(h)^n.

These are requirements on a supplied positive-contact record, not assertions
that every counterexample has one. The separate collapsed/H10 sector is not
covered by declaring these requirements universal.

For a supplied H6 face primitive M0=x^r*y^s*p(x^h0*y^rho), its common-power
marks are the actual face identities P_face=cP*M0^m and Q_face=cQ*M0^n.
Neither M0 nor the auxiliary Darboux extractor A_ext,B_ext is identified with
an entire source component. Here A(t), h0 and M0 have distinct meanings.

REQUEST TO C0: supply/check an exact-SHA coverage signature from an arbitrary
Keller nonautomorphism through preparation, the marked source supports,
translated bridge, actual radial chain and the H9-or-collapsed alternative.
Include the full source/endpoint mark list and inverse-identity transport for
every coordinate change. This request is recorded on P1's branch; no response
or independent coverage approval is claimed.

## 2. Original to raw translated coefficients

For the actual translated bridge x=1+u*t^rho, y=t^(-h0),

    g_(q,j)=sum_(i>=q,b>=0) binom(i,q)*q_(i,b)
                        *[j=rho*q-h0*b],
    q_(i,b)=sum_(q>=i) (-1)^(q-i)*binom(q,i)
                        *g_(q,rho*q-h0*b).

The analogous formulas hold for P. This is binomial inversion, not an
independent endpoint gauge. The complete native Jacobian matrix, with columns
indexed by Q monomials (i,j), has contributions

    N_P[(a+i-1,b+j-1),(i,j)] += (a*j-b*i)*p_(a,b).

Terms with a negative exponent have coefficient zero. Add the constant source
row even when zero, all rows in the finite differentiated Minkowski envelope,
and every affine source mark on the same Q coefficients. No response-only
matrix is substituted. The raw chart multiplier is

    J_(u,t)(Phi0(P),Phi0(Q))=-h0*t^(rho-h0-1)*J_xy(P,Q).

For fixed P this is an exact finite linear problem in ALL native Q coefficients.
It is not a proof that its source is outside its image on every admissible P.

## 3. Radial pullback and native decoder: all rows

Write F=sum f_(a,k) z^a*t^k. The forward map is

    f_(a,k)=sum_(i,j) binom(i,a)*p_(i,j)
                   *[t^(k-R*a+H*j)] A(t)^(i-a).

For each native x-degree i and each integer ell define

    D_(i,ell)(F)=sum_(a>=i,k) binom(a,i)*f_(a,k)
                      *[t^(ell-k+R*a)] (-A(t))^(a-i).

Then EXACTLY

    F((x-A(t))*t^(-R),t)=sum_(i,ell) D_(i,ell)(F)*x^i*t^ell.

Consequently F is in the specified original polynomial image iff
D_(i,ell)=0 unless ell=-H*j with (i,j) in S_P, and the recovered
p_(i,j)=D_(i,-H*j) satisfy every original mark. This includes positive native
t-poles, wrong deck characters, out-of-support negative rows and both endpoints.
There is no assertion that any individual radial row is native-polynomial.

Since A has nonnegative exponents, the inherited finite bounds are

    ord_t F>=-H*mV, ord_t G>=-H*nV,
    N_F=alpha+H*mV, N_G=beta+H*nV,
    N_delta=M+H*mnV, N_source=S+H*(m+n)V.

These are the R10-01/004 bounds. For a supplied complete record they justify
the full finite tail; they are not guessed cutoffs.

The centre identity from R12-02/002 is retained at its actual scope:
kappa belongs to I+J_high, J_high=(a_ell:ell>R). Thus kappa!=0 gives an
open cover by nonzero high-centre coefficients, not emptiness of those opens.

## 4. Radial rows to the capped normal form, without losing the high lift

Put Delta=G^m-Lambda*F^n=t^M sum d_j*t^(-j), B=d_0.
For f_0=h, g_0=k and j>=1, define the COMPLETE earlier terms

    R_j=sum_(i=1)^(j-1) ((beta-j+i)*f_i'*g_(j-i)
                         -(alpha-i)*f_i*g_(j-i)'),
    T_j=[s^j]((sum_(i<j)g_i*s^i)^m
                         -Lambda*(sum_(i<j)f_i*s^i)^n),
    e_j=d_j-T_j.

B is squarefree at the sourced contact and has unit leading coefficient.
Choose I_B,J_B with B'*I_B+B*J_B=1. Define

    u_j=rem_B(I_B*e_j), r_j=rem_B(B'*u_j),
    q_j=(e_j-r_j)/B, V0_j=(q_j-quo_B(B'*u_j))/M.

Here q_j denotes the HIGH QUOTIENT coordinate, not a native Q coefficient
or the prescribed normalized source row of R10-01/001.
Let gamma_j=(S-j)/M and

    L_j(W)=B*W'+(1-gamma_j)*B'*W.

Every nonzero leading pivot of L_j is lc(B)*(ell+(1-gamma_j)*deg B),
a nonzero scalar, so divide uniquely

    R_j/C+u_j'+(S-j)*V0_j=L_j(W_j)+rho_j/C,
    deg rho_j<deg B-1.

The ACTUAL canonical pair rows are

    U_j=u_j-B*W_j, V_j=V0_j+B'*W_j/M,
    f_j=h'*U_j+alpha*h*V_j,
    g_j=k'*U_j+beta*k*V_j.

In particular it is generally WRONG to reconstruct the original pair by
putting U_j=u_j and discarding W_j. W_j is algorithmically determined, not
an extra freedom. It changes no defect row and removes precisely the high
source part. On a zero-source complete record this reconstructs its actual
rows by the uniqueness argument in R10-01/003.

Let d=deg B, theta_j=d*(S-j)/M. Write B/b_d=z^d*C0(1/z),
C0(X)=1+sum_(i=1)^d c_i X^i, and recursively

    A_0(a)=1,
    r*A_r(a)=sum_(i=1)^min(r,d) (((a+1)*i-r)*c_i*A_(r-i)(a)).

The Toeplitz matrices P_j,Wmat_j have entries A_(k-i)(+/-theta_j/d).
They change u_j-u_j(0) to coordinates a_(j,k). Their response pivots are
k-theta_j. The exact source equations are

    (k-theta_j)*a_(j,k)+phi_(j,k)=0.

Eliminate only nonzero scalar pivots. Substitute the resulting expressions
in EVERY decoder, cap, pair tail, endpoint, zero-stratum and later nonlinear
coefficient equation. Retain q_j, u_j(0), resonant a_(j,k), resonant scalar
source equations, original coefficients/adapter marks and every cap residual.
This is R12-10/005's field specialization, with the original pair reconstruction
spelled out. It does not supply a marked annihilator of kappa.

## 5. An unbounded, exact finite native-pole cancellation chain

**Theorem P1-CANCEL.** For integers d>=2 and L>R>H>=1, use A(t)=t^L and

    P=x^d+y, Q=-x, kappa=1.

This is an actual polynomial automorphism, with inverse

    g1(r,s)=-s, g2(r,s)=r-(-s)^d.

All four identities follow by substitution. Its full pullback is

    F=sum_(a=0)^d binom(d,a)*z^a*t^(d*L-a*(L-R))+t^(-H),
    G=-t^L-z*t^R.

Each of the d+1 displayed binomial radial rows contributes to the SAME
forbidden native coefficient x^0*t^(d*L), with multiplier
(-1)^a*binom(d,a). Their sum is zero. Omitting ANY one row makes that
coefficient nonzero. The first row has a native pole; the entire polynomial
has none. The source equation holds exactly, with chart multiplier
-H*t^(R-H-1), not just through a finite jet.

Proof: expand (t^L+z*t^R)^d and invert z=(x-t^L)t^(-R).
The constant x coefficient of the a-th term is precisely
(-1)^a*binom(d,a)*t^(d*L). The sum is (1-1)^d. Each omitted multiplier is
nonzero in characteristic zero. The inverse and Jacobian are explicit. QED.

This proves that strict radial decrease need NOT strictly decrease the native
pole order: it remains d*L throughout this cancellation. Remaining support
width decreases, but its eventual exhaustion can yield zero, not a contradiction.
The number of necessary rows is unbounded. This is a falsifier of an
UNCONDITIONAL first-pole noncancellation lemma only. It is NOT a positive-contact
H9 record: its top t-degrees are dL,L and fail alpha+beta=R-H.
Do not erase that failure and call it a terminal counterexample.

## 6. Exact remaining implication

No identity here proves that the complete native decoder and opposite-endpoint
marks annihilate the first affine source transgression on every actual mixed-
weight H6 record. H9 exclusion and the distinct collapsed/H10 case both remain
open in this packet. The next calculation attacks the entire fixed-P operator
by a generic-P-fibre residue, rather than the response block alone.
