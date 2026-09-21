# Full-germ capacity versus the actual source boundary

21 September 2026. AUTHOR-PROOF-CONDITIONAL; independent review PENDING.
Source dossier f08caaf84a996abe37684d92c5462ccab5109f7c; dependencies unchanged
through e37349f4197babe3bd496f88da0ebab905a57647. This complements proof.md
in the same owned directory. No authoritative proof status is promoted.

## EXACT TARGET

Theorem CB. In the actual irreducible coprime whole-Seifert source category
specified below, let

    T = sum over finite intrinsic normalization branches beta (m_beta-1),

where m_beta is the full branch multiplicity. If T>=1, then necessarily

    p*q < (T+1)*(p+q).                                    (CB)

Consequently every source in that category with p*q>(T+1)*(p+q) is excluded,
regardless of its map degree, tail indices, polar losses, Puiseux depths or
finite contacts. Equality cannot occur for coprime p,q. Section 7 applies
this to an explicit unbounded-degree family of actual polynomial target
curves, rather than stopping at an isolated necessary condition.

The theorem uses actual gluing and source Euler simultaneously. It does
not prove the source-to-cap interfaces themselves. The universal T123
node and all four unrestricted inverse identities remain OPEN.

## FIRST UNSUPPORTED BRIDGE AND PRECISE SOURCE CONTRACT

Use ONE polynomial Keller source, its finite normalization Y and original
sheet action. Its COMPLETE reduced nonproper divisor D is irreducible and
has birational polynomial normalization of degrees 2<=p<q, gcd(p,q)=1.
Put L=p+q and beta0=pq/L. Supply the following actual-source inputs:

S1. There are c>=1 separated missing primes, with no isolated omissions.
Each missing normalization maps isomorphically to the normalization A1 of
D. At every finite missing point its pair is either a smooth missing axis
in a smooth surface, or an actual smooth-axis cyclic quotient pair. The
local finite map has no critical divisor except that missing axis.

S2. If e_j is the generic normal index, M=sum_j e_j and d=mu-M, the exact
original-source Euler identity is

    sum over all finite missing points r_y = d-1,

with r_y the retained sheets on that actual local orbit. Different target
branches have the separated branch tests of C/126; other branches are
unramified on this orbit. All smooth selected branches have r_y=0.

S3. The actual connected infinity cover has fibre degree one, planar base,
and the actual solid caps and transported meridians of actual-gluing/07.
There are t inherited cone orders B_i>1, each dividing p or q. Missing
caps have actual positive orders A_j and actual tail determinants H_j,
with

    e_j A_j = H_j L-1,   H_j>=1.                          (1)

An empty tail has H_j=1; a nonempty one has that same actual cyclic
quotient order. The completed actual boundary is S3. Hence the inherited
and added genuine cone orders together number at most two and are
pairwise coprime. With

    D0=2-t+sum_i 1/B_i,

the original orbifold identity is

    mu L/(pq) = M-c+D0.                                 (2)

All cap signs and the six patterns below are those of actual-gluing/07,
not independently chosen fillings. That source producer is AUTHOR input.

The local capacity can alternatively be consumed from the reviewed
R1-TUBE/source-equality-04b870fa-astra Sections 1--4, at its degree-one
missing-normalization specialization. We give the short orbit argument
here so that no polar-loss bound is an unstated premise.

## 1. Full-germ source capacity, including arbitrary Puiseux depth

At a missing point over an intrinsic branch of multiplicity m, fill the
other unramified target branches. A generic local transverse line gives
m meridional generators for that branch complement. On the transitive
local sheet orbit each generator is an e_j-cycle and fixed points: the
missing normalized degree is one, and all other local primes are retained.

Replace each such cycle by a tree on its support. Transitivity means the
union of these trees connects all N_y sheets, so

    N_y-1 <= m(e_j-1),
    r_y=N_y-e_j <= (m-1)(e_j-1).                         (3)

No first-Puiseux-pair substitution occurs. Smooth selected branches give
zero by the same cyclic local-extension argument. Since each missing
prime visits every normalization branch once, summing (3) and using S2
gives

    mu <= (T+1)M-Tc+1
        = (T+1)(M-c)+c+1.                               (4)

T>=1 also forces each e_j>=2. If e_j=1, every local meridian on its orbit
would be identity, so the finite normal extension over a small smooth
target ball would have degree one. Its missing curve, smooth in S1, would
then map isomorphically onto the intrinsically singular selected branch,
a contradiction. Thus M>=2c and M-c>0.

The character coefficient calculation in the existing cap-polar proof
also gives H_j<e_j at a nonempty quotient point. Briefly, a nonzero term
s^(e_j-1)t^0 in the Jacobian of two invariant coordinates pairs a pure
s-power s^r with a monomial s^k t; invariance gives r>=H_j and k>=1, so
e_j=r+k>=H_j+1. With (1), this proves

    A_j<=L-1.                                          (5)

For H_j=1 the same follows directly from e_j A_j=L-1.

## 2. Exact scalar boundary lemma

Let integer p,q,e_j,H_j,A_j and actual cone data satisfy S3 and (5), with
e_j>=2 and all actual cone constraints. Then

    J := M-c+pq*D0-L*(c+1) >= 0,                        (6)

and J>0 unless (p,q)=(2,3).

This lemma has no bound on H_j, e_j, c, p or q. Its proof treats all six
actual patterns. Let u count A_j>1, v count A_j=1, c=u+v, and

    S=v+sum_added 1/A_j.

Equation (1) implies M>=(L-1)S. Set G=pq-L-1. For coprime 2<=p<q,
G>=0, with equality only at (2,3). We also use pq>=2L-4.

The six patterns supplied by the actual signed determinant are:

    (t,u)   relation
    (0,0)   L=2v-2
    (1,0)   L=(2v-1)B-1
    (2,0)   L=2vBC-B-C
    (0,1)   L=(2v-1)a+1, v>=1
    (1,1)   L=(2vB-1)a+B, v>=1
    (0,2)   L=2vab+a+b, v>=0.                           (7)

The one-added-cone v=0 alternatives would have a=L+1 or a=L+B and are
excluded by (5). Inherited orders are denoted B,C; added orders a,b.
All orders in a row are genuine (>1), and any pair is coprime.

## 3. Four immediate rows and the two-added-cone boundary

For (0,0), substitution of M>=(L-1)S and (7) into (6) gives J>=2G.
For (1,0), it gives J>=(B+1)G/B. For (0,1), it again gives J>=2G.
All are strictly positive outside (2,3).

For (1,1), the same substitution gives

    J >= [(B+1)G-L(B-1)(1-1/a)]/B.

Since G>=L-5, this is at least [2L-5(B+1)]/B. The integral cap count
v>=1 gives L>=(2a+1)B-a>=5B-2; hence this last expression is at least
(5B-9)/B>0.

For (0,2) with v>=1, the bound is

    J >= 2pq-3L-2+L(a+b-1)/(ab)
      >= L-10+L(a+b-1)/(ab)>0,

because L=2vab+a+b>=17.

When (0,2) has v=0, L=a+b. Use integrality rather than the weaker
fractional M bound. Let H_a0 be the inverse of b modulo a in [1,a-1],
and H_b0 the inverse of a modulo b in [1,b-1]. Then

    b H_a0+a H_b0 = ab+1:

it is congruent to one modulo ab, greater than one and less than 2ab.
The corresponding least indices satisfy

    e_a0+e_b0=L.

Every other solution adds a nonnegative multiple of L to each index.
Therefore M>=L. Here c=2,D0=2, and J>=2G. This also records the genuine
small equality control (p,q)=(2,3), added orders (2,3), indices (2,3).

## 4. The two-inherited-cone row

For (2,0), v=(L+B+C)/(2BC)>=1. Substitution gives

    BC*J >= N := (pq-1)(B+C)-L(BC+1).                  (8)

First suppose B|p and C|q (exchange B,C if necessary), and write
p=Bx,q=Cy, x,y>=1. N is strictly increasing in each x,y: its x increment
is at least B(C^2-1)>0, and its y increment at least C(B^2-1)>0.
The case x=y=1 is impossible because v=1/B+1/C<1. If x>=2, the lower
corner is

    N(2,1)=BC^2-3B-2C.

It is positive for C>=3. If C=2, coprimality makes B odd. For B>=5 it is
B-4>0. For B=3, coprimality of p,q forces x odd and hence x>=3, where
N(3,1)=8>0. If instead y>=2, exchange the two variables. This proves N>0
whenever the inherited orders come from different infinity factors.

If both orders divide one factor, put Q=BC, D=B+C. Their coprimality
makes that factor Qk, k>=1; call the other factor r>=2. From (7),

    r=Q*ell-D,   ell=2v-k>=1.

The expression in (8) is

    N=(Qkr-1)D-(Qk+r)(Q+1).                             (9)

Assume B<=C. If B=2,C>=5 odd, put r0=Q-D=C-2. Both
r0*D-Q-1>0 and

    (Q-D)(D-1)-Q-2=(C-4)(C+1)>0.

If B>=3,C>=4, then D>=7 and r0=Q-D>=D-2. The same first quantity is
positive, and the second is at least D^2-5D+2>0. Thus in these cases (9)
is increasing in k and ell and is positive already at k=ell=1, where

    N=Q[(Q-D)(D-1)-Q-2]>0.

For the sole remaining pair (B,C)=(2,3), r=6ell-5>=2 forces ell>=2.
The lower corner k=1,ell=2 gives N=114>0, and both increments are positive.
The argument also applies when both orders divide q rather than p.
This completes the scalar lemma without a degree cutoff or finite search.

## 5. Combine the two evaluations on the original source

Suppose, contrary to CB, that beta0>T+1. The positive integer

    R=pq-(T+1)L

satisfies R>=1. Equations (2) and (4) give

    R*(M-c)+pq*D0 <= L*(c+1).                            (10)

Since T>=1, beta0>2, so (p,q)!=(2,3). The scalar lemma is strict and gives

    (M-c)+pq*D0 > L*(c+1),

contradicting (10), since M-c>0 and R>=1. Equality beta0=T+1 is impossible:
gcd(pq,p+q)=1 and L>1. Therefore beta0<T+1. This proves CB.

This contradiction consumes the complete finite-source Euler ledger and
actual simultaneously filled boundary. No polar loss was bounded or
assigned. An abstract target curve, a local finite map, or a sphere filling
with arbitrarily selected slopes does not supply S1--S3.

## 6. A falsifier of the tempting broader jet shortcut

J18 in proof.md cannot be generalized by merely replacing its numerical
characteristic by any first pair with sum L. For every odd b>=9 the ACTUAL
polynomial curve

    u(t)=t^4+t^b,
    v(t)=t^8+2t^(b+4)                                  (11)

has coprime degrees (b,b+4), L=2b+4. At zero use u=tau^4 and note
v=u^2-t^(2b). Inverting tau=t(1+t^(b-4))^(1/4) to its first correction gives

    v=tau^8-tau^(2b)+(b/2)tau^(3b-4)+higher terms.

The first gcd drops are 4->2->1, at exponents 2b and 3b-4. There are no
intervening characteristic exponents: subsequent terms occur in increments
b-4. Since b is odd, 2b is 2 modulo four and 3b-4 is odd. For b>=9,
3b-4>=L+1. Thus this is an infinite globally polynomial countercontrol to
a blanket prohibition of delayed second characteristic exponent past L.
It is a target curve, not a Keller map. J18 itself remains valid.

## 7. Repair: exclude the entire polynomial countercontrol family as a source

In fact (11) cannot be the COMPLETE nonproper divisor of any source
satisfying S1--S3, for EVERY odd b>=7. This is an unbounded-degree exclusion
and allows arbitrary H and unbounded polar losses at the finite singularity.

The parametrization is finite because u is a nonconstant polynomial.
Its degree onto the normalization divides both b and b+4, hence is one.
Its only intrinsic singular normalization parameter is zero, since

    u'=t^3(4+b t^(b-4)),
    v'=2t^7(4+(b+4)t^(b-4))

have no common nonzero zero. At zero the branch has multiplicity four.
No other parameter maps to its image (0,0): a nonzero such parameter would
require simultaneously 1+t^(b-4)=0 and 1+2t^(b-4)=0. Other singular target
points may have arbitrary collisions of smooth branches; these contribute
zero to T. Thus the literal complete curve has T=3.

But

    pq-4L=b^2-4b-16>0  for b>=7.

Theorem CB requires pq<4L, a contradiction. This closes the entire family
(11) at the stated actual-source scope. Its global polynomial target
realization and its local branch are not being declared impossible; their
ACTUAL Keller-source assembly is what is excluded.

## 8. General structural consequence and residual

For any polynomial normalization, T<=p-1: at each intrinsic parameter
m_beta-1 <= ord_t(u'), and the total multiplicity of the zeros of u' is
p-1. Therefore, if q>p(p-1), CB forces

    T=p-1.

Every zero of u' is then an intrinsic singularity with m_beta=ord(u')+1,
so v' is divisible by u' in C[t]. This is an actual global coefficient
constraint, not a new degree bound or a claim that such curves cannot occur.
The remaining high-intrinsic-multiplicity class is explicitly

    T+1 > pq/(p+q),

together with the original source/cap constraints. It is not excluded here.
Sources outside S1--S3, nonprimitive/multi-piece infinity and reducible
complete divisors remain outside CB. All new mathematics is AUTHOR scope.

## Controls and review obligations

The numerical record p=2,q=3,T=0, inherited order 2, v=c=2, e_1=e_2=4,
H_1=H_2=1, A_1=A_2=1, M=8,mu=9 satisfies the scalar boundary and capacity
with J=0. It is NOT an actual Keller source, but prevents deleting T>=1
from this particular arithmetic argument. The v=0 two-added-cone case must
use integral residues; replacing them by fractional H=1 in both caps would
produce a false negative for the lemma. Noncoprime inherited cones and
nonintegral v are not admissible inputs.

A fresh reviewer must independently reconstruct the six-case scalar lemma,
the same-prime orbit/Euler adapter, actual cap signs, H<e and the exclusion
of v=0 one-added-cone rows. The finite checker is regression evidence, not
an exhaustion substitute. The author does not certify its own proof.
Novelty remains unresolved; the new composition reuses the existing local
capacity and actual boundary interfaces rather than claiming them anew.
