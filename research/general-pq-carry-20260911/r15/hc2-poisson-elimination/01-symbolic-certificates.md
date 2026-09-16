# Symbolic certificates for X1

Status: AUTHOR-PROOF, with exact symbolic/monomial replay. These are scoped unbounded theorems and a bounded all-n theorem. They do NOT exclude every F in B_n and do NOT close JC2. Throughout n>=2, t=q^n*r, and normal monomials are q^i*r^j*w^e with i,j>=0 and e in {0,1}.

## 1. Unbounded fixed-Hamiltonian duals

Define C-linear functionals, termwise on finite normal forms, by

    Lq(q^i*r^j*w^e) = [i=n*j] (-1)^j (j+e)! j! / (2*j+e+1)!,
    Lr(q^i*r^j*w^e) = [i=n*j] (-1/4)^j (1/n)_j / (1/2+1/n)_j / 2^e.

Here (a)_j is the rising factorial. Both functionals send 1 to 1. For every G in B_n,

    Lq({q,G})=0,    Lr({r,G})=0.

This is an unbounded certificate, not an extrapolation from the finite census. Proof: on a monomial, the e=0 terms cancel because either functional assigns w exactly half the value of 1. For e=1 the remaining cancellations are precisely

    a_j = -j/[2*(2*j+1)] a_(j-1)                  [Lq],
    b_(j+1) = -(n*j+1)/[2*(2*n*j+n+2)] b_j       [Lr],
    a_0=b_0=1.

The displayed closed formulas satisfy these recurrences. Every polynomial has finite support, so no convergence assumption is used.

Consequently there is no bracket-one pair with F in C[q] or F in C[r], without ANY degree restriction on G: {h(q),G}={q,h'(q)G}, and likewise for r.

## 2. Two-component lifting has compatible solutions at EVERY depth

Neither (q,w) nor (q,w-1) is a Poisson ideal: {q,r} reduces to -1 and +1 respectively. One must reduce the original bracket equation, not invent a bracket on either quotient.

Put

    c_j=(-1)^j binomial(2*j+1,j),
    d_j=(-4)^j (1/2+1/n)_j/(1+1/n)_j,
    Gq_K=(2*w-1) sum_(j=0)^K c_j q^(n*j) r^(j+1),
    Gr_K=-q*(2*w-1) sum_(j=0)^K d_j (q^n*r)^j.

These are literal elements of B_n. For every K>=0,

    {q,Gq_K}=1+(4*K+6)*c_K*t^(K+1),
    {r,Gr_K}=1+(4*n*K+2*n+4)*d_K*t^(K+1).

The recurrences are

    (j+1)c_j+(4*j+2)c_(j-1)=0,
    (n*j+1)d_j+(4*n*j-2*n+4)d_(j-1)=0.

Proof is coefficient cancellation after applying the native bracket. The surviving top coefficient is exactly the displayed tail. The q-tail coefficients begin 6,-30,140,-630,2772. For any prescribed q-adic precision choose K with n*(K+1) at least that precision. The two components are solved simultaneously by the SAME polynomial approximant. In the q-adic completion their limits are formal bracket-one pairs.

The obstruction is finite polynomial termination, not a finite-depth incompatibility of the two components. Indeed, at every depth the tail is indispensable:

    (4*K+6)c_K * Lq(t^(K+1)) = -1,
    (4*n*K+2*n+4)d_K * Lr(t^(K+1)) = -1.

These exact identities connect the infinite dual to the finite recurrence. A support-bound-dependent contradiction is possible; a bound-free contradiction using only a fixed finite q-adic order is ruled out by these controls.

## 3. Two further unbounded exclusions

### 3a. F=a*w+h(q), with a a nonzero constant

Localize at q. Then B_n[q^-1]=C[q,q^-1,w]=C[q,q^-1,F], and the Hamiltonian derivation is -a*q^n*d/dq with F held fixed. Hence {F,G}=1 forces

    G=q^(1-n)/(a*(n-1))+H(F),    H in C[F].

But H(F) belongs to B_n and q^(1-n) does not: q is a nonunit, as witnessed by either nonempty q=0 component. Thus no such G belongs to B_n. The a=0 case is covered by Lq.

### 3b. Every weighted-homogeneous F

Give q,r,w weights 1,-n,0; the bracket has weight n-1. If F has weight d, only the weight e=1-n-d component of G can contribute 1. In the localization write these components as q^d*f(w), q^e*g(w). The equation becomes

    d*f*g' - e*f'*g = 1.

For a negative weight h, membership in B_n requires its polynomial factor to be divisible by [w(w-1)]^ceil(-h/n). At least one of d,e is negative. If both are negative, the left side is divisible by w(w-1). Otherwise interchange F and G if necessary so d>=0 and e<0. Then deg(g)>=2. For d>0 the leading coefficient multiplier d*deg(g)-e*deg(f) is strictly positive, so the left side has positive degree. For d=0 it is -e*f'*g, either zero or of positive degree. Both cases contradict 1. Thus a weighted-homogeneous F has no mate in arbitrary support.

## 4. Uniform bounded Pluecker certificate, including n=2

Let both F and G have q-degree<=1, r-degree<=1 in normal form. Omit their constants and order the seven monomials as

    m=(w,r,rw,q,qw,qr,qrw).

Write p_ij=A_i*B_j-A_j*B_i for i<j, ordered lexicographically as p0,...,p20. In particular a=p11=p_(2,3), b=p12=p_(2,4). Literal bracket coefficient equations imply

    p0=p2=p6=0, p7=1,
    p8=-a-b-2,
    p4=-a-A*b-C, p5=B*b,
    A=(n+1)/(n-1), B=(n+3)/(n-1), C=2*(n+2)/(n-1).

These consequences use only the rows q^(n-1)r, q^n, q^(n-1)r^2, 1, w, q^n*r and q^n*r*w, whose displayed coefficient identities remain valid at n=2. No coefficient parameter is inverted.

The Pluecker quadrics on indices (0,1,3,5), (0,1,3,6), (1,2,3,4) reduce respectively to

    E1=-a-A*b-C, E2=B*b, E3=-a^2-a*b-2*a-b.

They must all vanish for a single pair F,G. But the explicit polynomial ideal identity is

    E3-(a+2-C)*E1+[(a+1)-A*(a+2-C)]*E2/B
       = -12*(n+2)/(n-1)^2 != 0.

Thus this complete shared support has no pair over C for every integer n>=2. At n=2 the linear wedge system has an extra free variable p18; it is not discarded or inverted. The certificate does not use it. This illustrates why the linear condition that 1 is a SUM of brackets cannot replace the Pluecker condition for a SINGLE bracket.

## Exact calibration

The recurrence script checks both polynomial identities and both dual-tail identities at K=0,...,12 for n=2,4,6,8, plus the symbolic Pluecker identity and symbolic c-recurrence (210 assertions). The core script verifies 2,592 dual monomial cases and 100 independent sparse-versus-symbolic brackets. These calibrations supplement the elementary all-index proofs above; they do not replace them.
