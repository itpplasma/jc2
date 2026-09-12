# Hatted moving-D characteristic dictionary

12 September 2026. AUTHOR PROOF with exact SymPy replay. Original unrestricted
plane JC2 remains OPEN.

## Faithful Newton object

For

    Delta=beta-alpha,   x=z^beta,   w=z^Delta*t,
    A=D^p+sum_(h=0)^(p-2) C_hD^h,

define

    A-hat=x^(Delta*p)*A,
    D-hat=x^Delta*D,
    C-hat_h=x^(Delta*(p-h))*C_h.

Then the exact hatted decomposition is

    A-hat=D-hat^p+sum_h C-hat_h*D-hat^h.                 (1)

Because C-hat_h may depend on w, the faithful Newton object is the coupled
system

    U-D-hat(x,w)=0,
    U^p+sum_h C-hat_h(x,w)*U^h=0.                        (2)

It is not a univariate Newton polygon in U. For a normalized branch with
valuation nu, put e=nu(x), d=nu(D-hat), c_h=nu(C-hat_h). The initial forms of
(2) obey the exact tropical balance

    min{p*d, c_h+h*d : 0<=h<=p-2}

with at least two minimal terms cancelling, except on a retained zero stratum
where all relevant terms vanish identically. Repeated-root/discriminant
components are retained by imposing the repeated-root condition on (2), not by
inverting its resultant.

## Characteristic pairs and source lift

If a normalized branch is parametrized by

    x=s^e,       w=w_0+sum_i a_i*s^(m_i),

and m_1<...<m_g are the exponents where the gcd drops, set

    e_0=e,       e_i=gcd(e,m_1,...,m_i).

The corresponding Puiseux pairs are

    (e_(i-1)/e_i, (m_i-m_(i-1))/e_i),    m_0=0,          (3)

and the value semigroup generators satisfy

    bbar_0=e,       bbar_1=m_1,
    bbar_i=(e_(i-1)/e_i)*bbar_(i-1)+m_i-m_(i-1).         (4)

Let g0=gcd(beta,e). The source lift

    s=tau^(beta/g0),   z=tau^(e/g0),   t=w/z^Delta

gives

    nu_tau(z)=e/g0,
    nu_tau(t)=(beta*nu_s(w)-Delta*e)/g0.                 (5)

An invariant monomial z^i*t^j satisfies i+alpha*j=0 mod beta and maps as

    z^i*t^j=x^((i-Delta*j)/beta)*w^j.                    (6)

## Retained tail values

Since D=x^(-Delta)*D-hat, a retained term has

    nu_s(R_k*D^(-k))
      =Delta*k*e+nu_s(R_k)-k*d,                          (7)

with zero restrictions interpreted as valuation +infinity and never saturated
away. The source lift multiplies these values by beta/g0.

## Moving-D obstruction to a digit polygon

Take p=2, beta=3, and

    D-hat=w^3+x^2,       A-hat=D-hat^2-x^5.

On the branch

    x=tau^6,
    w=-tau^4*(1-tau^3)^(1/3),

one has D-hat=tau^15 and A-hat=0 exactly. The expansion of w has
characteristic exponents 4 and 7; the gcd drops give Puiseux pairs (3,2) and
(2,3). The single digit edge U^2=x^5 does not see the second characteristic
pair introduced by moving D-hat. On the retained zero-coefficient stratum
where the x^5 term is removed, the equation is A-hat=D-hat^2; its reduced
branch D-hat=0, namely w^3+x^2=0, has pair (3,2). Here
nu(D-hat)=+infinity and (7) requires a separate stratum analysis.

## Frontier effect

This supplies the requested exact D-adic-to-characteristic dictionary, but no
monotone characteristic invariant is forced to decrease by the equations
R_1=...=R_(p-1)=0. Characteristic-pair count, digit-edge count and conductor
are not stable across moving-D and discriminant strata. The remaining G0
obligation is a determinant-one constraint on the coupled initial system that
controls these extra characteristic pairs; source weights and characteristic
data alone are insufficient.

Replay: check_hatted_moving_D_characteristic_dictionary.py.
