# An all-residue coprime-pole obstruction for actual W16 charts

26 September 2026. AUTHOR PROOF; fresh independent mathematical review required.
Consumer: W16_SCOPE_ASSEMBLY. Existing all-prime-adapter-coverage owner.
Read base adfae802521817fec600ec55ae8caa38a5f9c7c3; concurrency refresh
f7b99af22720df59f829fb1a3933c6700b394ab0. No parent theorem promotion.

This extends mixed-beta-source-reductions-20260926.md beyond its single-residue
hypothesis. The complete beta polynomial participates in a cyclic norm; there
is no source-output degree bound and no discarded Jacobian row.

## 1. Fixed source and statement

Let q,e be positive integers, n=q+e, and beta(w) in w*C[w]. Keep the SAME
source polynomial ring S=C[x,y] embedded by

    x=u^(-q),   y=phi(u)+u^n*c,
    phi(u)=-sum_j beta_j*u^(n-j),   I=S intersect C[u,c].           (1)

Suppose deg(beta)=n+r with r>0 and leading coefficient -a, so
ord_u(x)=-q, ord_u(y)=-r and a!=0 is the leading coefficient of y.
Assume

    gcd(q,r)=1,   beta_e=0,   e<=min(q,r).                         (2)

THEOREM. No two members of I have nonzero constant source Jacobian.
This treats arbitrary simultaneous beta residue classes and arbitrary lower
coefficients. It is conditional on (1)-(2), not a universal chart selector.
For an actual Keller pair beta_e=0 follows from exactness, as recalled below.
The chart exponent e is kept distinct from downstairs ramification until the
source/cover adapter identifies it. No such identification is needed here.

More precisely, the explicit monic polynomial H constructed below has order

    sigma=q+e-(q-1)*r                                           (3)

and a nonconstant affine leading coefficient in c. Its entire intersection is
controlled by

    F=sum_(i,k>=0,0<=j<q) a_ijk*x^i*y^j*H^k,
    ord_u(F)=min_(a_ijk!=0)(-q*i-r*j+sigma*k).                   (4)

Thus sigma<0 gives I=C; sigma=0 gives I=C[H]; and sigma>0 gives
I subset C+H*S. Each alternative excludes a nonzero constant Jacobian.

## 2. The exact-J residue, independently of the output degrees

For a hypothetical P,Q in S with J(P,Q)=kappa!=0 and P,Q in I, the source
polynomial form x*dy-kappa^(-1)*P*dQ is closed and hence polynomially exact.
Pullback of its polynomial primitive is a finite Laurent polynomial in u,c.
Its differential has zero du/u coefficient. P*dQ is regular in the chart,
whereas

    Res_(u=0)(x*dy)=-q*beta_e.

Therefore beta_e=0. This uses the complete source identity and regularity of
both outputs; it is not an assumption that partial Jacobian rows suffice.

## 3. The full cyclic norm and the polynomial retained part

Define, with x=u^(-q),

    G(x,Y)=product_(zeta^q=1) (Y-phi(zeta*u)).                    (5)

The product is invariant under u->zeta*u, so
G belongs to C[x,x^(-1),Y] and is monic of Y-degree q. This is a finite
Laurent polynomial; all beta coefficients, of every residue class, are kept.
Let H(x,Y) be the part with nonnegative powers of x and E=G-H the rest.
Then H is a genuine source polynomial, still monic of Y-degree q.

After Y=phi(u)+u^n*c, the zeta=1 factor is u^n*c. Since gcd(q,r)=1,
every other factor has leading term a*(1-zeta^(-r))*u^(-r).
Using product_(zeta!=1)(1-zeta^(-r))=q gives

    G(x,y)=q*a^(q-1)*c*u^sigma + higher u orders.                (6)

Here sigma is (3). No subgroup of equal leading roots is suppressed: it is
precisely the gcd-one hypothesis that makes (6) valid in this form.

The coefficient of Y^(q-1) in G is -sum_zeta phi(zeta*u). Its x^(-1)
coefficient is q*beta_e, hence zero. Every monomial of E is x^(-A)*Y^j
with A>=1 and 0<=j<=q-1, except that (A,j)=(1,q-1) is absent.
Its source-chart order is exactly q*A-r*j, with constant nonzero leading
coefficient. There are only two possibilities:

    j=q-1:  A>=2, so q*A-r*j >= 2q-(q-1)r >= sigma;
    j<=q-2: A>=1, so q*A-r*j >= q-(q-2)r >= sigma.               (7)

The final inequalities are exactly q>=e and r>=e. For q=1 the second
case is empty; the argument is unchanged. At order sigma, any contribution
from E is CONSTANT in c: introducing c into y increases its order by n+r>0.
Consequently

    H(x,y)=L(c)*u^sigma + higher orders,
    L(c)=q*a^(q-1)*c-C0,   C0 in C.                            (8)

The slope never vanishes. Cancellations between discarded monomials can only
raise their order, not invalidate (7)-(8). This is the whole-polynomial step
that was unavailable in a one-residue calculation.

## 4. Why the retained norm controls every source polynomial

Because H is monic of degree q in y, repeated monic division gives the
unique expansion in (4), with constant coefficients a_ijk and finite support.
For fixed k and a fixed proposed order, two indices in 0<=j<q would satisfy
q*(i-i')+r*(j-j')=0. Coprimality forces j=j' and then i=i'.
Thus distinct tied monomials have distinct k. Their leading coefficients
are nonzero constant multiples of distinct powers L(c)^k. These powers are
linearly independent over C because L is nonconstant affine. The minimum
cannot cancel. This proves (4) at ALL finite source degrees.

For sigma<0 only the constant term is allowed by nonnegative order. For
sigma=0 only i=j=0 is allowed. For sigma>0 each nonconstant regular monomial
has k>=1, and hence every F in I is constant modulo H. Write
P=p0+H*U and Q=q0+H*V. Then

    J(P,Q)=H*(U*J(H,V)+V*J(U,H)+H*J(U,V)).                     (9)

H is a nonunit (it is monic of positive y-degree), so (9) cannot be a
nonzero constant. Smoothness, irreducibility, and reducedness of H=0 are not
needed. The other two cases have dependent differentials. QED.

## 5. An exact finite beta-coefficient test beyond the simple inequality

Keep gcd(q,r)=1 and beta_e=0, but now allow arbitrary positive e.
The same proof works whenever EVERY discarded norm monomial satisfies
q*A-r*j>=sigma. The potentially offending monomials lie in the finite band

    x^(-A)*Y^(q-1-B),
    A>=1, 0<=B<=q-1,
    q*(A-1)+r*B < e.                                          (10)

The (A,B)=(1,0) coefficient is already zero by beta_e=0. If every other
coefficient in this band vanishes in the EXACT cyclic norm G, the chart is
excluded by (8)-(9). Conversely an actual Keller pair in a coprime-pole
chart must have at least one NONZERO coefficient in (10).

This is a necessary beta-coefficient obstruction, not a claim that a surviving
coefficient constructs a Keller pair. It uses finitely many coefficients of
the explicitly finite beta norm, not a truncation of unknown source degrees.
A nonzero coefficient in the band means this particular certificate is
inconclusive; it does not assert the chart is admissible or realizable.

Under e<=min(q,r), the only lattice point in (10) is (1,0), recovering the
uniform theorem without coefficient solving or a beta-degree census.

## 6. Lawful removal of polynomial source shifts; prime-q consequence

The coordinate change y_new=y+f(x), x_new=x is polynomial, has Jacobian one,
and replaces beta(w) by beta(w)-w^n*f(w^q), with c unchanged.
Choose f to remove ALL beta monomials of degrees n+k*q, k>=0.
This is a finite exact operation on the given beta polynomial. It preserves
the embedded target ring, original source, exact nonzero Jacobian, every
other prime as data on that source, and the whole membership condition.
It does not preserve source partial degrees or delay by fiat.

Suppose q is PRIME and q>=e. If the resulting beta has degree n+r>n,
then r is not divisible by q, hence gcd(q,r)=1. The theorem excludes r>=e.
Therefore any surviving actual record, after this legal source re-expression,
has either no positive y-pole or

    1<=r<=e-1; in particular deg(beta)<=q+2e-1.                 (11)

No assertion that q is prime on every source is made. For composite q,
large surviving pole orders must share a nontrivial gcd with q after removal
of the divisible ones; those need additional key-polynomial information.

For e=2 and prime q>=2, (11) leaves only r=1 among positive poles. This is
exactly the simple-pole family of Theorem A in
mixed-beta-source-reductions-20260926.md. Composing that separate author
result gives the conditional dichotomy:

    prime-q, e=2, arbitrary beta after polynomial source shift
       positive pole r>=2 -> excluded by this theorem;
       positive pole r=1 -> excluded zero branch OR selected q=1,n=3,beta=s;
       no positive pole -> not covered by this dichotomy.      (12)

The source degrees and delay must be recomputed before invoking the selected
delta=1 consumer. Other delays and the no-positive-pole branch remain open.
The theorem in sections 1-4 does NOT depend on the simple-pole proof.

## 7. Explicit all-parameter mixed ramified family

For q=3,e=2 take

    beta(w)=A*w+B*w^3+C*w^4+U*w^6+T*w^7, T!=0.

The removed degree-five term was an allowed constant source translation;
beta_2=0 is the exact-J residue. All other displayed coefficients are arbitrary.
Then y=-T*u^(-2)-U*u^(-1)-C*u-B*u^2-A*u^4+c*u^5 and the retained monic norm is

    H=y^3-3*T*U*x*y-3*(B*T+C*U)*y
      +T^3*x^2+(U^3+3*C*T^2)*x
      +3*A*T^2+3*B*U^2+3*C^2*T.

Exact expansion gives

    H=3*T*(T*c-A*U-B*C)*u + higher u orders.                    (13)

Thus I is contained in C+H*S and the ENTIRE five-parameter family is excluded.
There is no exceptional AT+BC branch or parameter specialization here: the c
slope is 3*T^2 and T!=0. This differs from the earlier degree-six simple-pole
family, which generally REDUCED to q=1 instead of being excluded.

## 8. Checks, countercontrols, and exact boundary

check_coprime_poles_and_phase_20260926.py independently compares the normalized
resultant with the characteristic polynomial of multiplication by phi in
C(x)[w]/(w^q-x). It checks the whole five-parameter identity (13), examples of
all three sigma signs, monic normal forms with tied orders, source-shear
identities, and regular pairs with nonconstant Jacobian. The positive plane
pair (x,y) is explicitly outside I. Mutated beta_e, a short pole r<e, and a
noncoprime pole show why those hypotheses cannot simply be discarded.

The companion run passed 225 exact assertions with SymPy 1.14.0, including
checks for the separate outer-face phase-lock proof. These finite assertions
corroborate the identities; the proofs above supply the unbounded scope.
Fresh independent reconstruction is still required. There is no claim of
priority over the classical Newton-Puiseux/key-polynomial literature.

This result does NOT exclude all mixed beta, all composite-q/noncoprime
records, all no-positive-pole charts, all high-delay q=1 systems, or the
terminal nondividing pair. It does not bound the actual source field degree.
The remaining source-wide implication must place a selected ramified record
in an excluded predicate, or exclude its complement without changing source.
W16 and JC2 remain OPEN.
