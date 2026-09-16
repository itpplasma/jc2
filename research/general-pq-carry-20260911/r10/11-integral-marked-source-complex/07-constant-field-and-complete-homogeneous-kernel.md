# Smooth constant fields and the COMPLETE polynomial homogeneous kernel

2026-09-15. Decision: FOLLOW THROUGH on the integral complex, not a formal
mode span. Status: AUTHOR PROOF; independent review pending.
The results are structural all-degree theorems, not a universal source
nonvanishing certificate.

## 1. Source audit and what is strengthened

The refreshed R10-05 note 06b-generic-fibre-constant-field.md, blob
85669acd73e216da0de83104779f15fe54bf0f51, proves the constant-field input
for actual Keller pairs. Its normalization/line argument is reconstructed
below with one useful strengthening: it requires only (P_x,P_y)=B, not
an already existing Keller mate. No unreviewed H9/H10 theorem is used.

Primary curve ingredients independently checked in HTML on 2026-09-15:
Stacks tags 0BXX (projective completion and extension of curve morphisms),
0C1B (Riemann-Hurwitz), 0C6L (genus zero over C). These are classical
inputs; the constant-field statement is not advertised as a new theorem
in the literature. The raw bounded-kernel consequence and its precise
marked-complex interface are the purpose of this note.

## 2. Smoothness discharges the constant-field assumption

### Theorem 1

Let B=C[x,y], L=C(x,y), P nonconstant, K=C(P), D=J(P,-). If

    (P_x,P_y)=B,

then K is relatively algebraically closed in L and

    ker(D:L->L)=K,
    ker(D:B->B)=C[P].                                    (1)

### Proof: finite relative algebraic closure

Choose x or y, or any polynomial s, algebraically independent of P.
Such a choice exists because trdeg_C L=2. The extension L/K(s) is finite:
it is finitely generated and algebraic by equality of transcendence
degrees. If K0 is the relative algebraic closure of K in L, every finite
subextension E/K of K0/K has

    [E:K]=[E(s):K(s)] <= [L:K(s)].

Choose one with maximal integer degree. Adjoining any further algebraic
element would increase the degree unless it already belongs to E.
Thus K0/K is finite and separable.

### Proof: its integral model is a polynomial subring of B

Let A=C[P] and let R be its integral closure in K0. Choose a primitive
element theta of K0/K and multiply it by a nonzero polynomial in P so
that theta is integral over A. The lattice A[theta] is finite free of
rank [K0:K]. Its trace pairing is nondegenerate. Every r in R lies in
its trace-dual lattice: Tr(r*theta^j) is integral over A and lies in K,
hence lies in A. The dual lattice is finite over the PID A, so R is
finite over A as a submodule of a finite module. Moreover Frac(R)=K0.
Every r in R is integral over B and lies in Frac(B), hence lies in B
because B is normal. Therefore R is a normal affine curve ring inside B.

Choose an affine line on which P is nonconstant. Restriction embeds R
in C[t]: a nonzero prime kernel would make its image a zero-dimensional
finitely generated C-domain, hence C, contradicting the choice of P.
Thus A1 dominates Spec R. Extend this map to the smooth projective
completion X of Spec R. The resulting nonconstant morphism P1->X is
finite and surjective. Riemann-Hurwitz forces genus(X)=0. Every boundary
point of X\Spec R has all its preimages at the single point infinity of
P1, so there is at most one such point. There is at least one, because
Spec R is affine with nonconstant P. Therefore X=P1 and Spec R=A1.
It follows that R=C[z] for some z in B, and P=h(z).

### Proof: the gradient unit ideal kills the finite factor

Now P_x=h'(z)z_x and P_y=h'(z)z_y. Since P_x,P_y generate B, h'(z) is a
unit in B, hence a nonzero constant. Nonconstant z is transcendental over
C, so deg h=1. Consequently K0=K.

Finally, if f in L with Df=0 were transcendental over K, L would be a
finite separable extension of K(f). A derivation zero on K(f) is zero
on that algebraic extension (differentiate a separable minimal polynomial).
This contradicts D!=0. Hence f is algebraic over K, and so belongs to K.
The equality B intersect K=C[P] follows because any finite pole of a
rational function of P persists on a nonempty fibre divisor. This proves
both kernel assertions in (1). QED.

### Consequence for note 06

The local-cohomology classification in 06 now applies to EVERY polynomial
P whose gradient generates the unit ideal, with no separate unknown
constant-field hypothesis. In particular it applies to every potential
nonzero-source Keller pair. Indeed J(P,Q)=kappa!=0 implies

    (Q_y/kappa) P_x + (-Q_x/kappa) P_y = 1.

This is an ambient theorem about complex coefficient fibres; no claim is
made that kernel formation commutes with a nonreduced coefficient base.

## 3. Universal complete raw-kernel rank in an actual rectangle

Assume U,V positive integers and P has support in the rectangle
[0,mU] x [0,mV], with coefficient of x^(mU)y^(mV) nonzero. Let

    M_n=span_C{x^i y^j:0<=i<=nU, 0<=j<=nV},
    N=(nU+1)(nV+1), r=floor(n/m).

Assume P is smooth as above. The source/mark complex of 01 retains this
ENTIRE rectangle as its primitive domain, with all other marks as rows.

### Theorem 2: all complete homogeneous solutions

For the FULL Jacobian map L_P:M_n->F, with every coefficient row retained,

    ker L_P = span_C{1,P,...,P^r},
    rank L_P = N-r-1.                                    (2)

Proof. Theorem 1 says every polynomial homogeneous solution is h(P).
If h has degree j, its top rectangle coefficient is the nonzero leading
coefficient of h times the jth power of the marked corner coefficient
of P. Its exponent is (jmU,jmV); lower powers cannot cancel that corner.
Hence h(P) belongs to M_n iff jm<=n. Conversely each stated power is
inside M_n and killed by D. These powers are linearly independent.
Rank-nullity gives the second formula. QED.

The translated H6/R7 raw map is conjugate by the literal binomial matrix
of 01, so (2) holds there as well. This is an exact all-(m,n) statement,
not a numerical rank guess or a leading-symbol assertion.

It is CRITICAL that L_P is the COMPLETE map. An outer U1 equation can
admit many algebraic/fractional homogeneous modes. They are not all
solutions of the middle and opposite-endpoint equations, and (2) does
not authorize deleting them before those equations have been imposed.
The theorem characterizes the kernel after every source row is present.

## 4. A small exact marked-homogeneous matrix

Let B:M_n->N_mark be the full linear mark matrix of 01, and define

    C_P:C^(r+1)->M_n,   (c_0,...,c_r) |-> sum c_j P^j,
    H_P=B C_P.                                           (3)

Then

    ker(L_P,B)=C_P(ker H_P),
    rank(L_P,B)=N-r-1+rank H_P.                          (4)

There is the complementary exact sequence, proved directly as in 01,

    0 -> N_mark/B(ker L_P)
      -> coker(L_P,B) -> coker L_P -> 0.                 (5)

Together with (2), the left term is simply coker H_P. Thus the complete
marked source has two precise layers: the whole Jacobian source class,
and the remaining mark class modulo ACTUAL polynomial powers.

If there is q_* in M_n with L_P q_*=kappa*1, then every raw solution in
this rectangle has the UNIQUE form

    q=q_*+sum_(j=0)^r c_j P^j.                           (6)

The affine mark obstruction is exactly

    [d-Bq_*] in coker H_P.                               (7)

It is independent of q_* by (2). If additional H9 marks are nonlinear,
substitute (6) into those exact equations on the SAME variables; do not
replace them by their linearizations or projected image closure.

This construction is fibrewise unless a polynomial q_* and the required
kernel splitting over the coefficient ring have actually been provided.
No denominators in P or coefficient pivots are introduced by (3). A
family-level implementation can retain q_* as a graph variable instead
of falsely claiming it is a globally regular chosen section.

## 5. What this supplies to the neighboring lanes

R10-04 and R10-09 can use (2) to know the exact raw Jacobian nullity on
EVERY smooth complex coefficient fibre with the full corner coefficient
nonzero. The full marked rank can vary only through the small matrix H_P
in (3), not arbitrary extra complete fractional modes. Nilpotent coefficient
strata still require their original integral complexes and graph ideals;
constant geometric rank is not a license to discard those strata.

The source class in coker L_P is not proved nonzero by its rank. It may
vanish, and then the remaining mark class (7) must be tested. These exact
rank and quotient theorems therefore do not by themselves close H9/H10.
They do remove a genuine ambiguity about the space of COMPLETE homogeneous
completions and connect it directly to the integral source presentation.

## 6. Predictions for finite independent controls

Use smooth P=x+x^a y^b, a>=2,b>=1; an explicit Bezout identity follows
from (1-a*x^(a-1)*y^b)P_x + (a^2/b)*x^(a-2)*y^(b+1)P_y=1.
For (a,b)=(2,2),(2,4),(3,3), use m=gcd(a,b), U=a/m, V=b/m,
and coprime n>m. Compile the COMPLETE literal rectangle matrix and verify
nullity floor(n/m)+1, then verify that columns 1,P,...,P^r are its full
kernel by independence and equality of dimensions. Impose sample affine
coefficient marks and verify (4) using the same full matrix. These
small checks are controls only; (1)--(7) are the all-degree proof.
