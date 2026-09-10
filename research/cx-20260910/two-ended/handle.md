# The two-ended handle: divisibility degeneration against a monomial resultant

10 September 2026. CONTROLLER DERIVATION, not yet audited. Every step below is
stated so that it can be checked or refuted; none is promoted. Original JC2
status unchanged.

## 1. Audit outcome that makes this possible

An independent opus audit of research/scalar-tail-descent-20260910/theorems.md
Section 7 returned PASS with no invalid implication. It verified inequality
(11) delta*M>L including the full equality case and identity (12) on four
symbolic instances, the support rule and the arithmetic
gcd(d_*,beta)=1, d_*>=M/L>p+q, by an exhaustive scan over beta<60, coprime
alpha, p<30, q<40 with zero violations. It reconstructed the z=0 end, which is
strictly easier: there epsilon*M<0<L, so no equality case arises.

Four text repairs it recommends (not yet applied, they belong to that packet's
owner): cite the weight-2 bound 2*delta in the delta<=0 case; replace
"nontrivial since delta>0" by "since the max defining delta is attained";
add that B's coefficients are universal polynomials in the u_j and the
constants nu_i to the z=0 regularity step; and write out the
epsilon=min ord(u_j)/j symbol argument.

Two findings drive this note. The audit states the section "does not show D_*
at the two ends are related", and that it never uses the signed-weight strip
bound deg_x uhat_j<=j, which would give delta<=alpha.

## 2. At both ends A divides B, not merely shares a factor

At z=infinity the section gives A_*=D_*^(n/g), B_*=D_*^(m/g), g=gcd(n,m). Since
gcd(n/g,m/g)=1 and n<m,

    gcd(A_*,B_*)=D_*^(min(n/g,m/g))=D_*^(n/g)=A_*,

so A_* DIVIDES B_*, and the gcd has full degree n. The same holds at z=0 with
A_0,B_0. Consequently ALL subresultants sr_0,...,sr_(n-1) of the pair vanish
at both ends, not just the resultant. This is a divisibility degeneration, a
strictly stronger statement than a shared root, and it is what "escapes along
a proper-power composition locus" means concretely.

## 3. The resultant is a nonzero Laurent monomial

Section 3.1 of the same packet proves, on an actual branch with u_j in
R=C[z,z^-1],

    Res_t(A_t,B_t)=gamma*z^r,   gamma in C*, r in Z,

and, after the signed-strip rescaling,

    Res_w(Ahat,Bhat)=z^(L(n-1)(m-1))*Res_t(A_t,B_t)=gamma*x^N,
    0<=N<=(n-1)(m-1),   x=z^beta.

Hence exactly

    r = beta*N - L*(n-1)*(m-1),    0<=N<=(n-1)(m-1).            (R)

## 4. The two ends collide through the resultant

Res_t is weighted homogeneous of weight n*m when u_j has weight j and the
coefficients v_r of B have weight r. At infinity deg_z u_j<=delta*j and
deg_z v_r<=delta*r, so deg_z Res<=delta*n*m, with EQUALITY if and only if the
top symbol Res(A_*,B_*) is nonzero. Section 2 makes it zero. Therefore

    r < delta*n*m.

At zero, with epsilon=min_j ord_z(u_j)/j<0, the same weighting gives
ord_z Res>=epsilon*n*m with equality iff Res(A_0,B_0)!=0, again zero, so

    epsilon*n*m < r.

Because the resultant is the monomial gamma*z^r, its degree and its order
coincide; both equal r. Combining with the unused strip bound delta<=alpha and
with (R):

    epsilon*n*m < beta*N - L*(n-1)*(m-1) < delta*n*m <= alpha*n*m,   (TE)
    0<=N<=(n-1)(m-1),   L=beta-alpha,   n=beta*p,  m=beta*q.

(TE) is a finite arithmetic condition coupling the two ends through one
integer N. It is the first statement in this repository that constrains the
z=0 and z=infinity degenerations simultaneously.

## 5. What must be checked before any of this is used

CRITICAL, in order:

1. The weighted-degree step in Section 4 is the load-bearing one and is NOT
   yet verified. Res is weighted homogeneous of weight n*m in the stated
   grading, but the inference "top symbol vanishes therefore the degree drops"
   needs the top-weight part of Res evaluated on the symbols to BE
   Res(A_*,B_*). That is true when every coefficient attains its bound, and
   must be proved in general, including when some u_j has strictly smaller
   degree than delta*j. Refute or repair this first.
2. The size of the drop is not established. Divisibility of B_* by A_* should
   force the degree to drop by much more than one; quantifying it via the
   subresultant chain of Section 2 would sharpen (TE) substantially and is the
   natural next step.
3. Whether (TE) is ever violated for admissible (alpha,beta,p,q) is an
   arithmetic question that can be scanned exhaustively, but a scan showing no
   violation would REFUTE this handle as a producer, not support it. State
   that outcome honestly if it occurs.
4. delta<=alpha is conditional on the signed-weight packet's strip bound,
   itself an unreviewed author proof.

NON-CLAIMS: no exclusion of any sector, no JC2 result, no assertion that (TE)
is nonempty or empty, and no independent review of this note.

## 6. REFUTED — this handle is dead, and the error is the controller's

10 September 2026, later. Merged at ea23315 / ed457c6.

ERROR. Section 4 above treats Res_t(A_t,B_t) as the resultant of A and B as
polynomials in t, and assigns it weighted degree n*m. That is wrong. In
research/scalar-tail-descent-20260910/theorems.md the subscript is a PARTIAL
DERIVATIVE: line 49 divides by "the monic polynomial A_t/n", which is monic
only if A_t=dA/dt has leading coefficient n; line 71 gives the Bezout identity
(A_z/(n s'))B_t-(B_z/(n s'))A_t=1 in A_z=dA/dz. So the Laurent unit is the
resultant of the DERIVATIVES, of degrees n-1 and m-1, with weighted degree

    D=(n-1)(m-1),   not n*m.

The packet's own rescaling exponent L(n-1)(m-1) should have made this obvious
to the controller and did not. Every numerical consequence in Section 4 above
is void.

REFUTATION OF THE CORRECTED VERSION. The concurrent work did not stop at the
correction. It rebuilt the inequality with the full common derivative factor at
both ends, obtaining with h=n-1 and reduced fractions epsilon<0<delta

    epsilon*D + h/e_0  <=  beta*N - ell*D  <=  delta*D - h/e_infinity,

and then proved, for all degrees rather than by scan, that the admissible
interval for N has length at least

    2(n-1)(m-2)/(beta*n) >= 3.

This controller verified that bound independently: over beta<60, p<40, q<60 in
the nondividing sector the minimum is exactly 3, attained at (beta,p,q)=(2,2,3),
with zero violations. An interval of length at least one always contains an
integer, so an admissible N always exists and the squeeze can never yield a
contradiction.

This is precisely the outcome Section 5 item 3 of this note named in advance as
a refutation rather than a support, so it is recorded as such. The two-ended
handle is REFUTED as a producer. What survives from the audit that motivated it
is only the observation that the two ends are not related in the source text and
that the strip bound delta<=alpha is unused; neither is a producer by itself.

STILL OPEN, and untouched by this refutation: whether the FULL coupled
equations, rather than one integer exponent, constrain the boundary valuations
or tie the corrections at the two ends together.

## 7. Independent falsifier lane: same verdict, sharper, with the structural reason

The falsifier lane (research/cx-20260910/two-ended-falsify/, 3134 exact
assertions, byte-identical in two processes) reached the refutation
independently of Section 6 and improves on it in four ways.

DECISIVE NOTATION TEST, verified again here. On this packet's own control
W=t^2-v^-2, A=W^2+vt, B=W^3+(3/2)vtW+(3/8)v^2:

    Res(A,B)      = -(3v^8+256)/4096      NOT a Laurent monomial
    Res(A_t,B_t)  = -1728 v^5             a Laurent monomial

Only the derivative reading makes the packet's own statement true. This settles
the notation beyond the two textual arguments already recorded.

CHECK 1 REPAIRED, NOT MERELY CORRECTED. With weight (n-1)(m-1) the step is
PROVED, and the subtlety this note flagged as load-bearing is a non-issue: the
resultant is ISOBARIC, not merely filtered, so its top-weight part is the whole
polynomial and specialisation to the symbol is monomialwise; a vanishing a_j is
not a special case. The lane also verified deg_z v_r <= delta*r does hold, and
that Section 4 of the source silently uses both delta>0 and epsilon<0.

CORRECTION TO SECTION 2 OF THIS NOTE. Because the Laurent unit is the resultant
of the DERIVATIVES, the relevant degeneration is gcd(A_*',B_*')=D^(a-1)D' of
degree n-1, not the divisibility A_*|B_*. The divisibility is true and its
bookkeeping is confirmed, but it is not what the argument needs.

SHARPENED AND STILL EMPTY. The drop lemma
ord_x Res_w(F,G) >= deg gcd(F(0,.),G(0,.)) gives a drop of at least n-1 per end,
attained, hence n-1 <= N <= (n-1)(m-2). Over 323718 sectors with beta<=40,
alpha coprime, p<q<=40 nondividing, ZERO are excluded in the literal,
weight-corrected or sharpened forms; 264781 pass the published filters and
50547 also pass Moskowicz, with zero excluded among them. The literal condition
is vacuous, the corrected one removes two endpoints, the sharpened one leaves
at least (n-1)(m-3)+1 >= 10 admissible values.

THE STRUCTURAL REASON, which is the durable output. Emptying the interval needs
a total drop exceeding (n-1)(m-1); the degeneration supplies only 2(n-1). The
shortfall is a factor (m-1)/2. The resultant's weight is quadratic in the
degrees while the drop available from a common derivative factor is linear, so
NO squeeze of this shape can close, at any degree, however the endpoints are
sharpened. Any future proposal comparing a weighted degree at infinity with an
order at zero must beat that quadratic-versus-linear gap or it is dead on
arrival.

Both independent refutations agree. The handle is closed.
