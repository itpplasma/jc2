# Exact certificate transfer onto the native JC2 first-tail ideal

10 September 2026. New derivations and finite exact replays; independent
mathematical review pending. No unrestricted JC2 or HC4 proof is claimed.

## 1. Imported method, not imported theorem or code

The public Helali `(72,108)` replay describes rational certificates for two
transcribed GGHV coefficient systems. Its global degree-pair conclusion is
conditional on the exhaustive published reduction and faithful transcription:
https://github.com/bilLkarkariy/jc2-72-108-exact-certificates/blob/c530fe44e5f53b17840110931803e7c7c5a24cde/README.md
(read again during this run; README blob 0fcbbcdcc87ba0735c80511ba9ea7d3cc410b89c).
No replay of that external archive, nor independent audit of GGHV, is claimed.

GaugeGap PR101 describes a modular support-selection pass followed by exact
rational left-null identities for parameter-degree-one/two covectors in its
H-restricted route:
https://github.com/XioAISolutions/gaugegap-foundry/pull/101
(created 23 July 2026, read during this run). Its certificates do NOT eliminate
the degree pair `(72,108)` or establish unrestricted JC2. That distinction
must survive any ingestion; it is not the same theorem as Helali's claim.

The mathematical method was independently implemented here. No external
source code, proof prose, certificate data or formalization is reused. Public
availability is not treated as a license. The code and data below concern OUR
original universal Jacobian equations, not the external `(72,108)` systems.

## 2. The exact linear-algebra acceptance rule

For a rational sparse matrix A and target b, modular elimination selects rows
R and columns C with A[R,C] invertible modulo a prime. Its determinant is then
nonzero over Q. A candidate positive solution is solved on this minor and
accepted only after checking A v=b in EVERY original row over Q.

For a proposed inconsistent row j, solve over Q

    A[R,C]^T lambda = A[j,C]^T,
    c_j=1, c_R=-lambda,

and clear denominators. Accept an obstruction only after the exact identities

    c^T A=0 on EVERY original column,      c^T b != 0.        (2)

A modular contradiction by itself is not rational nonmembership. Even two
primes do not repair it: `101*103*u=1` is rationally solvable and inconsistent
modulo both 101 and 103. The implementation returns INCONCLUSIVE on both
false modular obstruction supports. It also tests positive, negative,
zero-mod-prime-column and tampered-target controls.

## 3. Applied to the FULL native coefficient ideal

Use normalized maps F=(x+sum a_ij x^i y^j,y+sum b_ij x^i y^j), 2<=i+j<=d,
and all coefficients J_st=[x^s y^t](det DF-1). Put I_d=(J_st), retain every
coefficient variable, and use the existing native representative

    r_d=[V^(d+1)](F(G_[d])-Y)_2.

The bidegrees are deg a_ij=(i-1,j), deg b_ij=(i,j-1). Then J_st has bidegree
(s,t), and r_d has bidegree (0,d). Every variable has POSITIVE total weight
(i+j-1), so the multiplier monomials for a specified bidegree form a finite
exhaustive list. The search script explicitly verifies these homogeneities.
Graded projection shows that if r_d^N belongs to I_d, it has a representation
in this complete bidegree. Hence a negative certificate for this particular
complete system is ordinary ideal nonmembership, unlike failure of an
arbitrarily chosen smaller ansatz. It is still NOT failure of radical membership.

Actual exact discovery outputs:

| d | N | matrix rows x columns | all original generators | result |
|---|---|---|---|---|
| 2 | 1 | 5 x 4 | 5 | exact membership |
| 3 | 1 | 17 x 14 | 14 | exact nonmembership, calibration only |
| 4 | 1 | 50 x 44 | 27 | exact nonmembership |
| 4 | 2 | 1265 x 1818 | 27 | exact nonmembership |

The cubic result calibrates an already known obstruction: upstream has an
exact nilpotency index seven for r_3. No novelty is claimed for that pilot.
A bounded d=4,N=3 attempt ended without a result; no process from this run
remains active. No higher-exponent conclusion follows from that timeout.

## 4. A five-term paper proof that r_4 is not in I_4

Here d=4; the index of r_4 denotes the MAP degree, and the coefficient is at
TARGET degree five. Define a rational linear functional Lambda on the entire
coefficient polynomial ring by the following values and zero elsewhere:

    Lambda(b03^2)=4,         Lambda(a12*b03)=-12,
    Lambda(a12^2)=36,        Lambda(a02*b13)=-18,
    Lambda(a02*a22)=27.

Only four original-generator monomial multiples can have a nonzero pairing.
Their contributing terms give

    Lambda(a02 J_12)=3*(-18)+2*27=0,
    Lambda(J_04)=3*(-12)-2*(-18)=0,
    Lambda(b03 J_02)=3*4-12=0,
    Lambda(a12 J_02)=3*(-12)+36=0.

All other multiples have support disjoint from the five listed monomials.
Thus Lambda(I_4)=0. The inverse-jet expansion gives coefficient -3 on b03^2
and -1 on a02*b13; the other three displayed support coefficients in r_4
are zero. Therefore Lambda(r_4)=-3*4+(-1)*(-18)=6, so r_4 is NOT in I_4.
This is an exact full-ideal argument, not a modular or sampled obstruction.

## 5. A 48-term certificate that r_4^2 is not in I_4

`quartic-functionals.json` supplies all 48 nonzero values of Lambda_2. Its
exact pairings are

    Lambda_2(m J_st)=0 for every monomial m and every original J_st,
    Lambda_2(r_4^2)=72.

The finite replay is exhaustive for a simple reason independent of the
search's Macaulay enumeration: a monomial multiple m J can meet the finite
functional support only when some monomial of J divides a support monomial.
Enumerate all those quotients. There are only 64 possibly nonzero multiples
across the 27 generators, and each pairing is checked over Q. Every other
multiple pairs to zero by support. Linearity covers arbitrary multipliers.

`replay_quartic.py` reconstructs all 27 original generators and the inverse
representative by a separate vector Taylor calculation; it does NOT import
the search script or trust modular row selections. It verifies this certificate
and the five-term one. Thus

    r_4 not in I_4,       r_4^2 not in I_4.                    (3)

Any nilpotence certificate for this exact representative needs exponent at
least three. This does not forbid r_4^3 in I_4, prove any upper bound, or
contradict r_4 in radical(I_4). Historical novelty has not been established.

## 6. A small nonreduced Keller control

Over C[e]/(e^3), set

    P=x+y^2-3 e x y^2+(27/4)e^2 x^2 y^2,
    Q=y+e y^3-(9/2)e^2 x y^3.

Before quotienting,

    det DF-1=-(27/2)e^3 x y^4(9 e x-4),
    r_4=(3/2)e^2.

This is a normalized degree-four Keller family over the displayed ring with
r_4 nonzero. Consequently ordinary membership cannot be inferred by treating
the universal coefficient ring as reduced, even though every complex closed
fiber satisfies the corresponding pointwise statements. This control alone
does not establish the second nonmembership in (3); that requires Lambda_2.

## 7. Replay and mathematical boundary

With Python and SymPy (this run: 1.14.0), from this directory run

    python replay_quartic.py
    python run_support_pilot.py --degree 4 --exponent 2
    python check_squarefree_controls.py

Do not disable assertions. The first command needs only its own source and
`quartic-functionals.json`. The discovery module and runner are optional;
they recreate the original-system search, not a global exhaustive JC2 search.
The JSON source-pilot hashes identify regenerable discovery outputs; the
independent replay has no dependency on those outputs. `quartic-replay.json`
records executed script/data hashes and exact results. Fresh-process replay
was repeated; this is self-verification, not independent mathematical review
or a formal kernel proof.

This packet realizes the external computational method on our actual blocker
and eliminates two inadequate exponent targets. It does not close the
arbitrary-degree producer, supply a family of positive certificates, or
justify restarting large bounded searches in place of the current paper
attack on all-parameter mixed-layer polynomial compatibility. PLAN.md and
the concurrent Magnus/Laurent work remain authoritative.
