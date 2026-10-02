# Independent review of saturation support and rational eigenfunction

VERDICT: PASS within the universal NECESSARY-lemma scope; no inverse or
all-positive uniqueness theorem is proved or promoted.

Frozen candidate: `sol-continuation-saturation-proof.md`, exact SHA256
`8513453d78035bcdfd51fae060b5e8ca54e0bb379cb4fdc002cd73bba0bb7574` (matches requested immutable input).
Current HEAD: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Current full tracked `git diff HEAD --binary` SHA256:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (zero bytes; includes the staged comparison).
Review uses fresh symbolic reconstruction, not the author's checker.
Sections 1-4 only; Section5's already-reviewed triangular theorem was
not reviewed again. Contract and complete original source are retained.

## 1. Complete gcd support independently reconstructed

At a generic point of ANY prime C, the reduced pencil is a morphism
because the affine base set is finite. In a chart where its target value
is finite, write its value-adjusted numerator as C^m U and denominator
as a unit T. The differential numerator has coefficient vector

    C^(m-1)[m T U dC+C(T dU-U dT)].

At least one coefficient of dC is nonzero modulo C: in characteristic
zero a nonconstant irreducible polynomial cannot divide both its partial
derivatives. Thus its gcd valuation is EXACTLY m-1. The pole chart gives
the identical argument with F,G interchanged. Conversely, a prime dividing
both coefficients has zero tangential derivative of H in its function
field. Characteristic zero makes that restriction constant, so this is
one complete member's prime. Hence there are no extra factors, and

    d ~ product_(ALL repeated member primes C) C^(m_C-1).

This uses components and their full multiplicities, not whole-member gcds.

## 2. Exact source-full identities, signs and scalar normalization

Reduced F,G and E(H)=0 imply F divides E(F) and G divides E(G), giving
one polynomial cofactor K. Direct contraction gives

    W(F)=-J(F,G)F, W(G)=-J(F,G)G,
    K=-lambda J(F,G)/d.

Since W=dE/lambda, product divergence yields

    divW=(E(d)+c d)/lambda=-2J(F,G).

Therefore E(d)=(2K-c)d and E(FG/d)=c FG/d. Independently,

    i_E Omega=(lambda/d)(G dF-F dG)
             =lambda (FG/d) dlog(F/G).

Exterior differentiation gives

    dlog H wedge dV=-(c/lambda)Omega,
    J(H,V)=-(c/lambda)H.

All signs agree. V is rational; no regularity or completeness of V was
introduced. Poles remain on the original whole source.

## 3. Two-value equivalence and conditional local consequence

For a Mobius target change, W changes by its constant determinant and
d by a unit. Every component over either selected value has valuation
m-(m-1)=1 in V'. A repeated prime over any other value has valuation
-(m-1); both selected numerators are units at its generic point. There
is no possible cancellation with those numerators. Thus

    some frame has polynomial V'
    iff repeated COMPONENTS have at most two target values.

This statement is exact. It neither counts whole multiple members nor
bounds the repeated-value set using the all-positive hypotheses.

If V' is polynomial, it is a nonzero scalar times rad(F'G'). At a checked
positive base node, nonresonant formal diagonalization gives weights r,s.
The eigen-equation E(V')=(r+s)V' has exactly one power-series monomial:
u v. For nonnegative i,j, ir+js=r+s only permits (i,j)=(1,1), since
axis solutions would require r or s to divide the other. Hence V'=a uv.
Both F',G' vanish there and are locally coprime, so each occupies one
axis. Write their exponents m,n and unit quotient U. E(H')=0 gives

    E(U)/U=sn-rm.

A unit's logarithmic derivative has zero constant term; thus rm=sn,
and U is an invariant unit, therefore constant. Coprimality gives
m=s ell,n=r ell, ell>=1. This is a FORMAL LOCAL conclusion only.
No ell=1 or global axis alignment follows. A component avoiding all base
nodes is not constrained by this local calculation.

## 4. Infinity valuations and leading cancellation independently checked

The valuation formula nu(V)=nu(F)+nu(G)-nu(d) is tautologically exact
for every boundary prime, with the same actual frame. For a dicritical,
choose H a generic unit with nonconstant tangential restriction. If
V=u^n b,n!=0, the dV normal term has order n-1, whereas other terms have
order at least n. The nonzero tangential derivative of log H forces
ord(Omega)=n-1. If n=0, both differentials are regular at the generic
point, so ord(Omega)>=0; finite-nonzero V is not excluded.

For a vertical, take H=u^m A,m>0 and V=u^n B. Expansion gives

    dlogH wedge dV = u^(n-1)[m B_v-n B A_v/A+O(u)] du wedge dv.

Thus ord(Omega)=n-1+epsilon, with epsilon the ACTUAL finite order of
cancellation, epsilon>=0. The displayed leading coefficient may vanish;
the log-symplectic identity says only the full coefficient is nonzero.
No uniform epsilon bound or favorable sum over boundary primes follows.
The statement retains poles, vertical primes, dicriticals and cancellations.

## Verdict boundary and surviving suffix

FIRST BAD BRIDGE IN REVIEWED CANDIDATE: none. It explicitly stops before
both unsupported universal implications. The necessary statements PASS.

FIRST UNPROVED CONTINUATION: all-positive full-plane E plus primitive H
=> repeated-component values at most two (equivalently polynomial V' in
some frame). Second gap: that condition plus the local axis exponents
=> globally whole multiple members with controlled gcd multiplicities.
Neither implication was established by these lemmas or by generic
connectedness. The conditional local result and exact complete infinity
budgets survive without either implication.

UNNECESSARY DEPENDENCIES: primitive connectedness is not used for gcd
support, the rational identities, frame equivalence, or boundary expansion.
The local weight consequence uses the checked positive-node/base-point
hypotheses. Avoid suggesting that primitivity strengthened those algebraic
lemmas into the missing two-value theorem.

NON-CLAIMS: no universal value-support bound, no whole-member producer,
no count of affine zeros, no actual Keller primitive adapter, no promotion.
REOPENING CONDITION: a same-source theorem excluding the other repeated
values/poles of V', followed by a separate complete-component alignment
argument. Review does not construct either input.
