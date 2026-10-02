# Coordinate-infinity valuation: exact edge degree and high-root residual

2 October 2026. AUTHOR PROOF; FRESH INDEPENDENT REVIEW PENDING.
Base: 4058277cc27768d0b3a31530b3d9734b52574062.
Consumer: B0_NEW_GLOBAL_INPUT. No canonical graph or queue promotion.

## 0. Gain and nonclaim

The ordinary-infinity valuation used in the previous packet is NOT the
valuation used below. Replace it, explicitly, by sigma=-deg_y on the SAME
L=C(x,y), with residue field C(x). Its normalized restriction to
K=C(P,Q) is denoted w_y. This changes the valuation, not either field.

The new universal source theorem excludes x-poles and every finite y-edge
root whose multiplicity is at most the y-degree of the chosen component
from the OTHER extensions of w_y. For the complete q=1 source, only roots
of A of multiplicity STRICTLY GREATER than g survive. A new degree_y
initial-field computation gives their exact aggregate residual:

    mu = D_edge + Delta_high,
    D_edge = (k/g) sum_(A(alpha)=0) max(mult_alpha A-g,0),
    Delta_high = sum_(mult_alpha A>g) sum_(nu centered there) e_nu f_nu.

Here k is the full critical stabilizer, not the minimal edge-cover degree.
The theorem covers arbitrary finite Phi, all g>=3 in the counterexample
application, and every root and lower coefficient. It does NOT show
Delta_high=0, make D_edge=1, or prove the finite-target conductor sign.
It does not identify individual ordinary-infinity extensions with the new
extensions. In particular this is not a claimed JC2 completion.

## 1. A universal unramified coordinate-infinity summand

Let P,Q in S=C[x,y] satisfy J(P,Q)=kappa in C*. Put R=C[P,Q],
K=Frac(R), L=Frac(S), and mu=[L:K]. The target coordinates are independent
and L/K is finite. Take sigma=-deg_y; its residue field is C(x).

The restriction w_y is divisorial. For a normalized extension nu of w_y,
write e_nu for its ramification index. Orders of rational two-forms obey

    ord_nu(omega)+1=e_nu*(ord_w_y(omega)+1).             (1)

Indeed choose a target uniformizer and a residue-transcendental parameter.
The first has normal derivative of order e_nu-1 after pullback; the second
has nonzero residue differential in characteristic zero. This proves (1),
including residue-field extensions, at the generic divisor points.

For omega=dP wedge dQ=kappa dx wedge dy, sigma has order -2: use t=1/y
and x as residue parameter. If e_sigma is its restriction index, (1) gives

    -1=e_sigma*(ord_w_y(omega)+1).

Both factors on the right are integers and e_sigma>0. Consequently

    e_sigma=1, w_y=sigma|K, ord_w_y(omega)=-2,
    ord_nu(dx wedge dy)=-1-e_nu.                       (2)

This part holds for EVERY polynomial plane Keller pair. It is distinct
from the ordinary total-degree index, which can be two.

## 2. Derivative lemma, with arbitrary root multiplicity

In a smooth chart (t,u), let nu be centered at its origin, a=nu(t)>0,
b=nu(u)>0, and A_nu=ord_nu(dt wedge du)+1. For rational F,

    nu(partial_u F)>=nu(F)-(A_nu-a).                    (3)

On a smooth birational model use divisor parameter z and a residue
parameter v. The inverse-Jacobian rule is
F_u=(t_z F_v-t_v F_z)/J_loc. The numerator has order at least
nu(F)+a-1, while J_loc has order A_nu-1. This proves (3); cancellation
can only increase the order.

If f is regular in this chart and f(0,u)=u^N times a unit, then
partial_u^N f is a nu-unit. Iterating (3) yields

    nu(f)<=N*(A_nu-a).                                (4)

The unit need not be constant. Applying (3) to u gives A_nu>=a+b.
These estimates retain nonmonomial valuations and all further blowups.

## 3. Complete source location and a strict multiplicity filter

Assume ONE component has

    deg_x P=m>n=deg_y P>0, [x^m]P=lambda*y^n, lambda!=0. (5)

All other coefficients in its closed rectangle are arbitrary. Set
A_n(x)=[y^n]P. For every extension nu!=sigma of w_y:

    nu(y)<0, x has finite residue alpha,
    ord_alpha A_n>n.                                  (6)

Proof of absence of x-poles. Put a=-nu(x)>0.
If y also has a pole, put b=-nu(y)>0. The unique northeast term gives
n e_nu=m a+n b. For any rational f,g, ord_nu(df wedge dg)>=nu(f)+nu(g)-1.
Together with (2), this implies e_nu<=a+b, contradicting m>n.
If y is a unit, the same arguments give n e_nu=m a and e_nu<=a,
again impossible. If nu(y)>0, use t=1/x and f=t^m P(1/t,y), whose
boundary is lambda*y^n. Now A_nu=2a-e_nu and
nu(f)=m a-n e_nu. Equation (4) gives

    m a-n e_nu <= n*(a-e_nu),

contradicting m>n. Thus x cannot have a pole.

At least y has a pole because nu(P)=-n e_nu<0. If x has transcendental
residue, every nonzero C[x] coefficient is a unit, so nu=-a deg_y on
ALL source polynomials. Normalization forces a=1 and nu=sigma.
Otherwise x has finite residue alpha. Put a=-nu(y)>0 and b=nu(x-alpha)>0.
The two-form bound and (2) give

    a-e_nu>=b>0.                                     (7)

Use (t,u)=(1/y,x-alpha), f=t^n P(alpha+u,1/t), and
N=ord_alpha A_n (including N=0). Then A_nu=2a-e_nu,
nu(f)=n*(a-e_nu), and (4) gives n<=N.

Equality N=n is excluded by a full-source residue, not by changing the
inequality sign. For ANY Keller pair and n=deg_y P>0, write A_n=A and
C0=(P/(A y^n))^(-1/n). The finite rational coefficient

    B=(1/n) res_y[Q*y^-1*C0*P_y dy] in C(x)

satisfies

    n A B'-A' B=-kappa A.                             (8)

Adjoin a formal coefficient root w^n=A only for this calculation.
Differentiating res_y(Q P^(-1/n) P_y)/n and subtracting the residue of
a y-total derivative gives (B/w)'=-kappa/(n w), hence (8).
Only finitely many coefficients of the ACTUAL P,Q enter this residue.
In n B'-(A'/A)B=-kappa, a finite pole of order j>0 has multiplier
-nj-N!=0. Thus B is polynomial. At any A-root it has a simple zero,
with (n-N)B'(alpha)=-kappa; in particular N!=n. This proves (6).

More generally every F in R with deg_y F=N_F>0 obeys, at such an extra
extension, ord_alpha([y^N_F]F)>=N_F, by the same derivative argument.
No mate for F is assumed in this last statement; (2) comes from P,Q.

## 4. q=1: compute the ENTIRE degree_y initial field

Use the reviewed q=1 source adapter and monic-key construction:

    d=rg, e=sg, p>=2, coprime 1<r<s,
    [x^(dp)]P=y^d, [y^d]P=A(x)^r, deg A=gp,
    a^g=A, a~x^p, B_edge in C[x], b=B_edge/a,
    b'=c0/a, c0=-kappa/d, c=b_infinity.

At every A-root, B_edge has a simple zero and its multiplicity m_alpha
in A differs from g. Let Psi contain all Phi terms STRICTLY above 1-d,
and let

    k=gcd(d,supp Psi),
    S_+=sum_(precritical i)(n_i-1)*nu_i,
    v=S_++1-d.

The source character argument gives a^k in C[x], k|g. The finite
semigroup construction gives v>=k+1 and v=1 modulo k.

Let G_i be the precritical monic keys. Their top y coefficients are
alpha_i*a^nu_i, with constant alpha_i!=0. Polynomialize the full minimal
relation of Psi in its precritical digit basis, deleting negative P
powers, and call the resulting monic Q-degree d/k polynomial C_*.
Its degree_y is v and its leading coefficient is

    [y^v]C_*=gamma*B_edge*a^(v-1), gamma!=0.            (9)

To check (9), the matching factor has coefficient b*rho^(1-d);
nonmatching factors contribute a^S_+. Deleted digit terms have y-degree
at most S_+-d=v-1. Thus no deletion alters (9). This is the critical
polynomial for Psi, NOT an assumption about the final full-Phi key.
It works whether c is zero or nonzero.

Monic division provides the unique finite basis

    P^j prod_i G_i^b_i C_*^l, j,l>=0, 0<=b_i<n_i.    (10)

Its y-initial coefficient, up to a nonzero constant, is

    a^N b^l, N=dj+sum_i b_i nu_i+v*l.                (11)

There is no leading-y cancellation in (10). At tied N, the congruence
v=1 mod k forces all l into one residue class modulo k. After factoring
a common nonzero coefficient, the remaining sum is a polynomial with
constant coefficients in

    F_edge(x)=b^k=B_edge^k/a^k in C(x).

This function is nonconstant because b'=c0/a!=0. Distinct l therefore
cannot cancel. With l fixed, the precritical digit residues determine
all b_i and j uniquely. This proves the needed exactness on ALL R,
not merely on the displayed generators.

Writing V=(a y)^k and T=b*(a y)^v, the full fraction field of the
source degree_y initial algebra is

    Frac(gr_y R)=C(V,T), deg_y V=k, deg_y T=v.

Since gcd(k,v)=1, its degree-zero fraction field is exactly

    kappa(w_y)=C(T^k/V^v)=C(F_edge(x)) subset C(x).    (12)

The function F_edge belongs to the RESIDUE field C(x). It is NOT asserted
to lie in K. Homogeneous fractions of actual keys lift this residue
function to K; no algebraic root is substituted for a source coordinate.

## 5. Exact visible degree and the remaining high-root sum

For a reduced rational function f/g, [C(x):C(f/g)] is max(deg f,deg g):
f(X)-z g(X) is irreducible over C(z), since any factor independent of z
would divide both f and g. Equivalently this degree counts all poles.
Here b has a finite limit at infinity, B_edge has a simple zero at every
A-root, and a^k is polynomial. Therefore

    f_sigma=deg(F_edge)
      =D_edge=(k/g) sum_alpha max(m_alpha-g,0)>0.      (13)

Every summand is an integer because k*m_alpha/g is integral.

The finite normalization of the divisorial target DVR in L is a finite
free module of rank mu. Its closed-fiber length gives the COMPLETE sum
mu=sum_nu e_nu f_nu. Combining (6), (12), and (13) proves

    mu=D_edge+Delta_high,
    Delta_high=sum_(m_alpha>g) sum_(nu over w_y,
                 nu(y)<0, res x=alpha) e_nu f_nu.    (14)

All low roots m_alpha<g and ALL off-A centres are excluded from this new
valuation's extra summands. Every high root is retained; it need not
actually support an extension. Their number is at most p-1. No upper
bound on Delta_high follows. The centers with x=alpha are not relabelled
as x=0 or conflated with the finite-target marked conductor.

If c!=0, the pole degree in (13) and the nonzero order-p+1 correction at
infinity give D_edge=(p-1)+N_free, where N_free is the full outside-A
terminal-root count in the prior facet theorem. If c=0, A is a single
power, k=h, and D_edge=k(p-1). These are numerical comparisons only.
They do not identify individual extensions of w_y and ordinary infinity.

The new leading-edge test is SHARP at its stated information level. At a
high root t=m_alpha/g>1, every precritical generator has leading-coefficient
order t*nu_i>nu_i, and C_* has order 1+t*(v-1)>v. Products and sums in
(10) preserve these inequalities. Thus the COMPLETE degree_y initial
algebra already satisfies the necessary test for every nonconstant F.
The next contradiction must use lower y rows or other whole-source data.

## 6. Unbounded exact control and review boundary

For every g>=3,p>=2, let z=x^(p-1),

    A=x^((g-1)*p+1)*(z-1), B_edge=x^p-x,
    c0=(g-1)*(p-1)/g, k=g.

Then B_edge'-(A'/(gA))*B_edge=c0 exactly and

    F_edge=(1-x^(1-p))^(g-1),
    D_edge=(g-1)*(p-1).

There is one high root (zero) and p-1 simple low roots. Thus the new
filter really removes an unbounded low-root family but does not empty
the high-root set. For d=rg,e=sg the rational full-J control

    P=A^r*y^d,
    Q=beta*A^s*y^e+B_edge*A^(-r)*y^(1-d)

has J=-d*c0!=0 and field degree mu=r*D_edge. To see the degree, adjoin
T=a*y. Its degree over L is g, while its degree over K is d; over K(T),
the remaining edge-curve map B_edge/a has degree D_edge. Indeed the edge
curve has degree g over C(x) (the low roots are simple), while b^g=F_edge
has degree g over C(b); the tower law gives its degree D_edge over C(b).
The source/target root tower then gives mu=d*D_edge/g=r*D_edge. Q has affine poles: this is NOT a polynomial Keller
source or a counterexample to JC2. It shows why edge data and the
visible summand cannot be promoted to Delta_high=0.

Checks reproduce finite residues on actual polynomial automorphisms,
the rational full-J family, residue-map pole degrees, key digit
independence and the valuative inequalities, with deliberate mutations.
They corroborate identities, not the theorem or its source admission.
No external theorem beyond the reconstructed finite valuation and
monic-key arguments is used. No literature-priority claim is made.
Independent mathematical review and the repository-wide gate have NOT run.
The source-global high-root obstruction, q>=2 light-axis family, marked
conductor allocation and JC2 remain open.

## Frozen mathematical dependencies

All paths below are in the same repository at the pinned base.

- q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md
  and sol-source-audit.md (under research/jobs/B0): accepted common root,
  finite critical residue and complete algebraic edge.
- sol-global-descent-20261002/sol-20261002-q1-key-algebra.md and
  sol-20261002-q1-key-review.md: finite monic precritical keys.
- whole-source-completion-sol-20261002/q1-complete-terminal-facet/
  sol-complete-facet.md: full critical stabilizer and negative-P deletion
  bound. The degree_y no-cancellation proof is supplied in Section 4 here.

The unreviewed ordinary-target regular-centre claim in the sibling
connector-20261002 packet is NOT a premise. Exact source blob pins,
new file hashes, executed checks and the remaining review obligations
are in freeze.json. No existing file is replaced.
