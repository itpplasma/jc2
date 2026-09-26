# The central-fibre extension: saturation equals overlap

24 September 2026. **AUTHOR-PROOF; independent review pending.**
Extends `proof.md` by removing its trivial-fibre-monodromy hypothesis.
Frozen predecessor: `b338b30b143a5c81d095a123ca70257e2da986ad`.
The complete local-cusp/source-link contract and MLAT input are unchanged.

## 1. Theorem CS

Let a,b be single e-cycles, with other sheets fixed, in a transitive local
T(2,n) action on N odd sheets, n>=3 odd. Assume c=ab is one N-cycle. Define

    s=2e-N,        d=N/gcd(N,n),        N0=N/d,       e0=e/d.

Here N is LOCAL orbit degree, not global Keller degree, and d is the
permutation order of the central regular fibre h=c^n, not the normal
ramification index e. Then d divides e and N-e, and there are integers
r>=1, g>=0 such that

    r+4g=s/d,       dim_F2 H1(M;F2)=2g+r-1.                   (CS)

In particular every such ACTUAL plane Keller-normalizer orbit must satisfy

    d=s=2e-N,   equivalently   gcd(N,n)=N/(2e-N).             (SAT)

The right side must be an integer. If (SAT) fails, H1(M;F2) has dimension
at least two, contradicting the reviewed cyclic local-link condition.
This is an all-N, all-e, all-n obstruction, not a bounded census.

Satisfying (SAT) is only survival of this necessary test; it is not a
construction of a global Keller source, nor a claim about all R7 supports.
The full-product, one-nontrivial-cycle and isolated-local-cusp hypotheses
must all be preserved. We do not impose them on an arbitrary passport.

## 2. The actual central block system

As in proof.md, x=c^((n-1)/2)a obeys x^2=c^n=h. The central permutation h
has exactly N0 cycles, each of length d, since c is an N-cycle. Its orbits
are blocks for the entire local action. They are not blocks inferred from
an unmarked homology calculation.

Since h commutes with a, it preserves Fix(a) and the support of the UNIQUE
nontrivial a-cycle. Thus d divides N-e and e. On that e-cycle, every
commuting permutation is a power of a; quotienting by h gives a single
e0-cycle on its central blocks. The other (N-e)/d blocks are fixed by a.
The induced c0 is one N0-cycle, and the induced x0 is an involution.
In particular N0 is odd and r=|Fix(x0)| is odd and positive.

The cover of the Seifert exterior has fibre degree d and base degree N0.
On the base orbifold the cone generators are x0 and c0^(-k), k=(n-1)/2.
Since N0=gcd(N,n) divides n and gcd(k,n)=1, c0^(-k) is again an N0-cycle.
The base boundary is a0=c0^(-k)x0, with N0-e0+1 cycles. The surface
Riemann-Hurwitz calculation from proof.md therefore gives

    r+4g=2e0-N0=s/d.

In particular s/d is a positive odd integer, not merely a rational bound.
The quotient has one surviving meridian cycle of length e0 and e0-1 fixed
blocks if (SAT) holds: it is the overlap-one base configuration. The
original orbit is then an odd central inflation of that configuration.
This does not make the full GLOBAL complement representation imprimitive.

## 3. Fibre multiplicities, including the branched filling

Above the order-two target cone, a fixed block of x0 gives a source cone
of order two; a two-cycle of x0 gives a regular fibre. This is unaffected
by odd d: x^2=h implies cycle lengths d or 2d over these blocks. Above the
order-n target cone there is one source fibre of order n/N0, an odd
integer. One can see this by the generic-fibre intersection calculation:
the target meridian has intersection n with h, the boundary cover has
index N=N0*d, and the lifted fibre is h^d, giving upstairs intersection
n*d/N=n/N0. No unproved Euler-number formula is used.

There is one extra issue compared with proof.md: filling the long meridian
boundary now produces a fibre of order d, not a regular fibre. On the
target knot boundary (a,h) is a primitive basis. On the boundary above
the long a-cycle the peripheral cover has index e. Its actual filling
meridian is a^e and its primitive regular fibre is h^d. Their intersection
in that covering lattice is

    |det((e,0),(0,d))| / e = d.

This is the actual branched meridian filling, with no free longitude twist.
Above a fixed sheet, a acts trivially and h has an orbit of length d; that
boundary cover has index d. Its meridian is a and its fibre h^d, whose
intersection is d/d=1. There are (N-e)/d such regular fillings.

Consequently the closed cover M has orientable base genus g, r cones of
order two, and at most two further cones, of orders n/N0 and d. Both are
odd; multiplicity-one entries are simply omitted. The same primitive
section/fibre relations used in proof.md, reduced modulo two, kill h and
both odd-cone generators and leave precisely r generators with one sum
relation, plus 2g surface generators. This proves (CS).

If the dimension vanishes, g=0 and r=1, so s/d=1. Conversely s/d=1 forces
g=0,r=1 and dimension zero. Every other dimension is a positive even
integer. A finite cyclic H1 has mod-two dimension at most one. Hence the
actual-source cyclicity requirement implies (SAT).

## 4. The infinite diagonal and its exact exception

The profiles (e,N)=(4,5),(5,7),(6,9),(7,11),... have overlap s=3,
that is N=2e-3. The new test excludes all of them except possibly

    e divisible by 3,       gcd(2e-3,n)=(2e-3)/3.

For N=9,e=6, the only possible odd exponent classes surviving this test are
n=3 or 15 modulo 18. Exponents divisible by 9 are excluded. Thus a blanket
extension of the seven-sheet obstruction to every nine-sheet exponent
would be false, while (SAT) distinguishes the actual exception.

A concrete nine-sheet action, written as images of 0,...,8, is

    a=(1,2,3,4,5,0,6,7,8),
    b=(6,1,7,3,8,5,2,4,0).

Both are 6-cycles, ab is a 9-cycle, and the n=3 relation holds. Here h has
order three and (SAT) holds. The integral lifted-relator/filling matrix
has H1=0 for n=3,15,21,33,39 (exact finite checks, not an all-exponent
homology claim). This is a genuine abstract branched-cover control, NOT a
polynomial Keller map. It refutes dropping fibre monodromy from theorem F.

The full-product hypothesis is also essential. On nine sheets the pair

    a=(1,2,3,4,5,6,0,7,8),
    b=(7,4,0,3,8,1,6,5,2)

consists of 7-cycles, satisfies the trefoil relation n=3 and has product
cycle type (3,3,3), not (9). The exact cellular calculation gives H1=Z/3.
Neither theorem F nor (SAT) applies to it. This prevents silently
promoting the result to arbitrary transitive pairs or all R7 cusp types.

## 5. Verification, first remaining gap, and review request

`central_check.py` constructs the central blocks independently from their
permutations and compares (CS) with lifted integral cellular chains reduced
modulo two. It tests all relative pairs for the nine stated (N,e) choices
and all their admissible odd exponent residues modulo 2N, each at three
actual exponents: 4,338 comparisons over 1,446 pair/residue profiles.
1,272 profiles are rejected and 174 survive the mod-two test. These are
local labelled enumeration counts, not global R7 source counts.
Integer Smith normal forms verify the two distinct hostile controls.

The predecessor and this extension have not had an independent agent review
or Lean verification. Review especially: central quotient/fibre degree;
the order-d meridian filling (not order one); and the actual isolated-cusp
link adapter. The proof uses no fabricated source or union of controls.

The next missing producer is coverage of the surviving R7 passports by
this exact local profile, or a new obstruction to the central-saturated
and non-full-product exceptions. It is not simply a higher scan cutoff.
