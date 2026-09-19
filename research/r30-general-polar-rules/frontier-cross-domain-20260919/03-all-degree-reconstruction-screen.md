# All-degree reconstruction screen: stop increasing the mate degree at P=q

19 September 2026. **AUTHOR-PROOF, independent Luna review pending.**
This packet responds directly to concurrent main@4aa36593ed7b25a99acff9d5b3000bd98822e19b:
Luna's 118 reconstruction and 119 review are preserved. Their exact bounded
rank obstruction is valid evidence. We replace the need to raise that degree
cap with a short all-degree argument, and extend it to a larger source class.
No computation is needed for the proof; any regression execution belongs to
Luna and has not been run by this author.

## 1. Eliminate all mate degrees for a source affine in one variable

**Theorem A.** Let P=x F(y)+G(y) and Q in C[x,y] satisfy J(P,Q)=kappa!=0.
Then P is a polynomial coordinate. If F!=0, it is necessarily a nonzero
constant, and

    Q=(kappa/F)y + H(P), H in C[T].                  (1)

If F=0, G is linear and the analogous triangular formula applies.

**Proof.** Suppose F!=0 and expand Q in powers of x. If its x-degree is n>0,
write q_n(y) for its highest coefficient. The coefficient of x^n in J(P,Q)
is

    F q_n' - n F' q_n=0.

In the rational function field C(y) this is (q_n/F^n)'=0, so q_n=c F^n for
c in C. Subtract c P^n from Q. This preserves the constant Jacobian and
strictly lowers deg_x Q. Repeat finitely many times, leaving a polynomial
q_0(y). Its equation is

    F(y) q_0'(y)=kappa.

Both factors are polynomials, so F is a nonzero constant and q_0 is affine.
Reversing the subtractions gives (1), including its constant in H. P/F and y
are polynomial coordinates. If F=0, the original equation is
-G'(y) Q_x=kappa; hence G' is a nonzero constant and G is a coordinate.
This proves every case without a guessed mate-degree bound. Q cannot be
constant since kappa!=0.

No novelty claim is made for this elementary triangular reduction. Its use
here is to terminate a live bounded reconstruction search without further CAS.

## 2. A coordinate pair cannot extend across a proper plane boundary

**Theorem B.** Let Y=Spec S be an integral affine variety containing an open
copy X=Spec B=A2, with restriction S subset B. Suppose P,Q in S restrict to
a polynomial Keller pair on X and P|X is a coordinate. Then S=B and X=Y.

Indeed choose a polynomial coordinate v with B=C[P,v] and J(P,v)=c!=0.
The mate equation is c partial_v Q=kappa, hence
Q=(kappa/c)v+H(P). Thus v belongs to S. Since P,v generate B, we have
B subset S subset B. The open embedding induced by restriction is therefore
an isomorphism. No finiteness of Y over the target is needed for this argument.

Consequently, on a proper affine enlargement Y of X, any first component
whose restriction is affine in one polynomial source coordinate is impossible
for a regular Keller pair on Y. Theorem A makes it a coordinate; Theorem B
then contradicts the nonempty boundary.

This is a conditional reconstruction exclusion, not a proof that every
hypothetical Keller normalization has an affine-in-one-variable component.

## 3. Apply it to Luna's exact Y_a surface, including a=1

Use the already constructed surface with a!=0 and source embedding

    q=x,
    w=1+xy,
    r=y(1+xy),
    s=y(y(1+xy)-a).

The nonempty missing line is q=w=0,r=a. Every affine-linear combination of
q,w,r,s, plus a constant, pulls back to

    P=x(A+B y+C y^2+D y^3)
          +D y^2+(C-aD)y+B+E.                       (2)

It is affine in x. If a regular Q on Y_a made the restriction Keller,
Theorems A and B would contradict the nonempty boundary. Therefore

    NO affine-linear P in the surface generators admits ANY regular
    polynomial Q on Y_a giving a constant nonzero source Jacobian.       (3)

This includes arbitrary Q degree, arbitrary coefficients in C, all a!=0,
and every degree-drop specialization of (2). It is stronger than the degree-2
Q ansatz at P=q, but does not invalidate or overwrite its exact rank 9/10
certificate.

The larger testable class is not merely (2): any P in S whose pulled-back
polynomial has deg_x P<=1 is excluded, including nonlinear expressions in the
surface generators that simplify to such a polynomial. Exchange x,y or use a
certified polynomial source coordinate change for additional exclusions.
Do not call a formal/local change a polynomial coordinate change.

## 4. Direct valuation explanation of the fixed-q obstruction

For P=q=x, a mate on X necessarily has

    Q=kappa*y+H(x).

On the surface chart D(r), x=q=w(w-1)/r and y=r/w. At the generic boundary
point r=a!=0, w is a local parameter. Hence y has a simple pole and x is
regular. H(x) cannot cancel the nonzero kappa*r/w pole. This proves the
all-degree failure of the specific P=q extension in the exact original
normalizer coordinates, independently of the abstract ring argument.

For Luna's a=1 path y=T, x=-T^-1+T^-2+t T^-3, the same conclusion is visible:
kappa*y+H(x) diverges while every regular surface function has a finite value
at the limiting boundary point. The path is only a calibration; the divisor
proof and Theorems A/B cover all coefficients.

## 5. Precise reallocation for Luna lane F

RC-1 REVIEW: verify the top-x coefficient elimination, F=0 case, and the
S=B extension argument. Reconstruct from the literal source embedding.
RC-2 TEST: retain 118/119 unchanged. Add a symbolic regression extracting
F,G from (2) and checking the mate-elimination identity; no high-degree
Groebner enumeration is needed.
RC-3 DISCOVER: do not increase the Q cap while keeping P=q, or any source
with deg_x P<=1. Choose a genuinely different P with pulled-back x-degree
at least two, not legally reducible to the excluded class, and first prove
its submersion and boundary-realization hypotheses. A degree-2 expression
in surface generators can be such a new target; its Q degree is a separate
question. The existing native/quadratic backend should be reused, not cloned.
RC-4 GEOMETRY: test regularity at every missing and retained divisor before
asking for finiteness; use the finite-normalizer canonical restrictions and
cusp-excess contract already in the companion frontier directory.

If another active Luna task already performs RC-3, integrate this screen into
that task rather than launch a competing reconstruction agent. No CAS run,
review pass, full gate, or universal JC2 conclusion is claimed by this packet.
