# R16-X3 independent check and prime-negative-extremum corollary

Date: 2026-09-16. This is an additive contribution; concurrent X3 notes
under research/r16-x3-minimal-poisson-20260916 are preserved.

## Evidence labels

* Imported X3 no-coprime-negative-extrema theorem: INDEPENDENT-PASS,
  for the exact scope reconstructed below, not terminal JC2.
* This run's separate rederivation of that same theorem: DUPLICATE.
* Prime-negative-extremum corollary and terminating reduction below:
  AUTHOR-PROOF; independent review pending.
* 118-assertion local replay: EXACT-COMPUTATION, at recorded scope.

The other X3 worker published 01-negative-end-obstruction.md at
25d2004943666a0119e1b07016f20d12f9845b46 while this run was deriving the
same rational-primitive obstruction. No separate discovery credit or
second universal theorem is claimed for that duplication. The earlier
independent bottom-(2,3) packet at e33a98e911388201b06b9063654925d5f96c85c7
remains a different elementary proof of a special case.

## Independent reconstruction of the imported theorem

Let B_2=C[q,w,r]/(q^2r-T), T=w(w-1), with {q,w}=q^2. Write actual minimum
weights -b,-d, b,d>0. The unique lowest bracket row is
-b f_-b g_-d'+d f_-b' g_-d=0. If gcd(b,d)=1, UFD factorization gives
f_-b=alpha H^b, g_-d=beta H^d; B_2 regularity forces T|H.

After scalar rescaling set u=1/q, so {F,G}=-J_(u,w)(F,G). Over C(w), use
the purely FORMAL parameter Z=F^(1/b)=Hu+O(1), invert to u=Z/H+O(1),
and substitute the finite Laurent polynomial G. All resulting coefficients
a_j(w) of Ghat=sum a_j Z^j are rational in w. Holding Z, hence F, fixed,

    partial_w Ghat=-kappa/F_u
                  =-kappa/(bH) Z^(1-b)+O(Z^-b).

It follows that a_(1-b)'=-kappa/(bH). This coefficient cannot exist.
Indeed, a rational primitive of 1/H has a nonzero residue obstruction at
any simple root. If all s>=2 distinct roots have multiplicities m_i>=2,
its total finite pole degree is M=sum(m_i-1), while its derivative forces
a zero of order sum m_i-1=M+s-1 at infinity after subtraction of a constant.
That zero order exceeds the finite pole degree. Contradiction.

Every step retains the original Laurent coefficient field C(w). Dividing
noncoprime extrema by their gcd would introduce algebraic coefficients
and is not justified. On z^2=T the exact identity

    d((2w-1)/z)=-dw/(2Tz)

exhibits the obstruction's failure over an algebraic coefficient field.
The independent reconstruction therefore passes precisely X3's coprime
NEGATIVE-extremum statement, not its extension to gcd>1 or positive extrema.

## New corollary: a prime negative extremum is impossible

Suppose a bracket-one pair has minwt(F)=-p with p prime. The same argument
also excludes p=1. A mate G cannot have only nonnegative weights: after
removing a scalar constant, let a>=0 be its minimum and g its coefficient.
If a=0, g is nonconstant. The unique lowest bracket coefficient is

    -p f_-p g' - a f_-p' g.

For a=0 it is nonzero and nonconstant because T|f_-p. For a>0 its leading
w coefficient is proportional to -p deg(g)-a deg(f_-p), which is nonzero;
its degree is deg(f_-p)+deg(g)-1>=1. Thus it cannot be a constant bracket,
whether its weight is negative, zero or positive. A constant G has zero
bracket as well.

Consequently G has negative minimum -d. If p does not divide d, the
independently reconstructed coprime theorem excludes the pair. If d=mp,
the lowest row forces g_-d=c f_-p^m. The polynomial triangular TARGET
change G -> G-cF^m preserves B_2 and the same bracket, and strictly raises
the minimum weight of G without introducing any lower weight. Iterate.
There are finitely many integers from the initial -d to zero. Termination
gives either a negative minimum coprime to p or a one-sided mate. Both
were excluded. This proves the prime-extremum corollary for arbitrary
positive tails, coefficient degrees and mate degree.

More generally, whenever one negative depth divides the other, the same
legal cancellation reduces the sum of the two negative depths. Hence
any surviving pair can be moved to negative depths b,d>=4, both composite,
with gcd(b,d)>1 and neither dividing the other. The first numerically
possible such pair is (4,6). This neither constructs that pair nor retains
a prior fixed positive-top-(2,3) normalization: positive extrema can grow
under these negative-end target changes.

## Replay and publication limits

check_coprime_bottom.py passes 118 exact assertions. It checks the change
of bracket, formal leading coefficient, rational-residue calibrations,
single-root and algebraic-coefficient controls, and exact triangular
bracket preservation. These finite regressions calibrate the unbounded
proofs; they do not replace them. See coprime-bottom-results.json and
PRIME-SHA256SUMS.

Main base remains 9da00616268507be84b6c548bdf1ef222c43dde5. The universal
positive weighted Jung theorem, all bottom gcd>1 cases, arbitrary-plane
coverage and unrestricted JC2 remain unproved by this contribution.
No repository-wide gate, Lean proof or independent review of the NEW
corollary is claimed.
