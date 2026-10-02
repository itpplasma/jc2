# Differential recurrence: exact growth and termination gate

Worker evidence, 2 October 2026. Consumer B0 global descent.
Scoped no-go and precise missing producer; no source exclusion or promotion.
Fresh independent Sol review remains required before any decisive use.

## Quantifiers and gain

Take ONE actual polynomial Keller pair P,Q in S=C[x,y], J(P,Q)=kappa!=0,
with complete closed rectangles, northeast corners (ru,rv),(su,sv),
u,v>0, coprime 1<r<s, and g=gcd(u,v)>=3. Retain all lower coefficients,
all q,N, both boundary edges, R=C[P,Q], K=Frac R, L=Frac S and mu=[L:K].
No primitive-H identity or graded-field equality is assumed.

Before: seek a source-produced well-founded reduction of the full unbounded
coefficient recurrence. After: the natural Hamiltonian iteration has exact
nontermination on a source coordinate, while pole-part reduction terminates
only modulo regular tails. NO global termination, conductor allocation,
properness, field-degree bound, or polynomial inverse is obtained.

## 1. Full source coefficient recurrence increases degree

Set delta=(P_x*partial_y-P_y*partial_x)/kappa, so delta(Q)=1 and delta(P)=0.
Writing P=sum p_ab*x^a*y^b gives the FULL polynomial operator

    delta(x^i*y^j)=sum_ab (a*j-b*i)*p_ab/kappa
                         *x^(i+a-1)*y^(j+b-1).                  (1)

Terms with a negative exponent have zero coefficient. This recurrence uses
all source coefficients, with no finite-profile or highest-form substitution.

Let A=ru, B=rv and d=A+B. The rectangle makes x^A*y^B the unique ordinary
top of P. Every other coefficient has ordinary degree at most d-1. Hence,
if the top monomial of h is c*x^I*y^J with A*J-B*I!=0, then delta(h) has
unique top (c/kappa)*(A*J-B*I)*x^(I+A-1)*y^(J+B-1): every other contribution
has smaller degree. Apply this inductively to f=x^i*y^j, obtaining

    top(delta^k f)=kappa^(-k)*product_(ell=0)^(k-1)
        [A*j-B*i+ell*(B-A)]
        *x^(i+k*(A-1))*y^(j+k*(B-1)).                    (2)

Choose f=x when A>=B. Every factor is -B+ell*(B-A)<0.
Choose f=y when A<B. Every factor is A+ell*(B-A)>0.
Thus for EVERY k>=0 the chosen iterate is nonzero and

    deg(delta^k f)=1+k*(r*(u+v)-2).                      (3)

In particular delta is not locally nilpotent. Equation delta(Q)=1 does not
repair this: the leading Q row is resonant, A*(sv)-B*(su)=0, whereas the
chosen coordinate is nonresonant. This is an exact actual-source obstruction
to identifying differential iteration with a decreasing-degree algorithm.
It does not rule out a different legal descent or claim an RNS realization.

## 2. Local pole normal form and exact nilpotence criterion

On a generic P-fiber, let a completed branch have Q-pole order n>0.
After a finite residue-coefficient extension and extraction of its leading
unit, choose uniformizer z with Q=z^(-n). The derivation kills the coefficient
field E (algebraic over C(P)), and delta(Q)=1 forces

    delta=-(1/n)*z^(n+1)*partial_z.                      (4)

For h=sum_j c_j*z^j in E((z)),

    delta^k h=(-1/n)^k*sum_j c_j*product_(ell=0)^(k-1)
                                   (j+ell*n)*z^(j+k*n). (5)

Coefficientwise validity follows because shifting all exponents by k*n
preserves the Laurent lower bound. There is no cancellation between distinct
j. Consequently

    delta^k h=0 iff supp(h) subset {0,-n,...,-(k-1)*n}.

Equivalently h is killed by SOME iterate iff h belongs to E[Q]. A finite
principal part alone is insufficient. For example z^m, m>0, is regular but
has nonzero iterates of every order. For h=z^(-m), m>0 not divisible by n,
iteration eventually gives positive order and continues forever.

The nonnegative pole measure max(0,-ord_z h) strictly decreases by n while
positive (or becomes zero). Its zero stratum still contains all regular tails;
it is not a terminal source class. This explicitly preserves the pole index,
not a fictitious one-step pole decrease. It also requires an actual branch
where Q has a pole; finite-Q omitted places are not covered.

## 3. First missing producer and surviving suffix

The bridge "all full polynomial coefficient iterates terminate because their
local polar parts terminate" fails at the regular tail in (5), and at the
source-coordinate growth in (2). It cannot be repaired by a uniform bound
on the initial pole order: even a fixed regular z already has infinite lifetime.

A genuine replacement must produce from the complete polynomial Keller rows
a different recurrence/reduction, with a measure that controls regular tails,
resonant rows and every finite-Q omitted place, AND a legal original-ring
source/decoder. Neither flatness nor delta(Q)=1 provides that producer.
The natural stronger proposal "delta is locally nilpotent on S" is actually
incompatible with every literal rectangle above, by (2); it is not an open
repair inside this carrier. The weaker assertion about polar parts is true
but supplies no terminal gain.

Conditional suffix retained: a legal directed source reduction with a proved
well-founded rank and a proved terminal inverse transfers back through its
proved polynomial decoder to all four original inverse identities. No such
reduction, terminal theorem or decoder is constructed here.

Residual: the entire g>=3 source, all q,N and closed edges remains open.
The staged primitive-H inclusion C(M,xy) subset Frac(gr R) neither changes
(1) nor bounds mu; no equality or degree descent is inferred.

## 4. Falsifiers and bounded controls

For a claimed Hamiltonian termination, the chosen coordinate in (2) is an
exact falsifier at every iteration. For pole-based termination, z^m (m>0)
is a fixed regular-tail falsifier. Varying Q=z^(-n) retains arbitrarily large
pole index n. These formal carriers test the dropped hypothesis only; they
are not substituted polynomial Keller sources.

Independent exact symbolic controls used direct differentiation, rather than
rechecking patch contents: P=x^A*y^B+x+y+3, (A,B)=(6,6),(12,6),(6,12),
three iterates each, agree with (2)-(3); triangular coordinate P=x+y^2 gives
delta^2(x)=-2, delta^3(x)=0, exposing the positive-both-exponents hypothesis.
The rational control P=x^8*y^2,Q=x^(-7)*y^(-1)/6 has J=1 and a slice but
fails polynomial Q. Eleven exact checks passed. They illustrate the proofs;
the universal conclusions rely on the symbolic inductions above.

## Frozen inputs

Freeze was captured before this candidate was written; all uncommitted read
inputs have hashes. The tracked patch is an exact reproducible input, with
unrelated edits preserved. No state edits, commits, pushes or host access.

```json
{
  "base": "d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa",
  "captured_utc": "2026-10-02T15:42:43.123845+00:00",
  "patch_path": "/var/folders/l3/rxm2y4_d3gq1p8kqg20nlz340000gn/T/jc2-differential-termination-6rxp9v2s/tracked-worktree.patch",
  "patch_sha256": "fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825",
  "inputs": {
    "docs/agent/mathematical-contract.md": "9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5",
    "docs/agent/rules.md": "e06e96f35cf299c36e953818644a4273e25923c15162a2c4f2cdc2fa9e6f253a",
    "research/coord-20260926/proof-paths/controller-paths.md": "ed1567e473da853c2a3f2a7238847050b8a93c730579e583b59b5881f4a505d5",
    "research/coord-20260926/proof-paths/b0-path.md": "ada024153c083463da4f872b92d5260276696044be732a094e3334f4a3f097ae",
    "research/jobs/W16_GLOBAL/algebra/global-obstruction-descent/global-leading-cofactor-20261001/rectangle-source.md": "7fdefba08b1dd11a547bfc8c815a570985212109480022e42a138cbd5945ce67",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/leading-edge-residue-20261001/result.md": "0e8704f84501851d876f32a3ca4340647865282150ee9730f06eb6a759124dfb",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-constraints-20261002/general-hamiltonian.md": "3d7009f1f953e2bb23195a186ff38a2852fce0a4a8089556cb3987e224ee7d47",
    "research/jobs/B0/sol-global-descent-20261002/legal-descent.md": "6783a79401e8c91c071c6d83445f8876e1654d0d3ae8f152f59747fe897e756a",
    "research/jobs/B0/sol-global-dmodule-20261002/worker3.md": "52c3b48a37d174c4b5482332a6e8772352803c42595901e8d4c78851179028d2",
    "/var/folders/l3/rxm2y4_d3gq1p8kqg20nlz340000gn/T/jc2-sol-parallel-20261002-py_32scx/instructions.md": "7fd2ffa6b72b95c849ff87618f99bf708b1cc0c39b030e4ba625cbf54955aeb3"
  }
}
```
