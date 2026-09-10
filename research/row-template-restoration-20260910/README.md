# Restoring interior coefficients: a failed fixed template and an exact replacement

10 September 2026. Input main: `086938e7b340d604db4fec182720806976794373`.

**PROVED HERE (author proof, independent review pending):** the proposed fixed
13-row template is not a universal certificate on the support/descent class.
Its failure persists with all six previously varied high slots nonzero.
A degree-adapted replacement gives an exact all-coefficient low-remainder
obstruction, including a five-row quadratic certificate. This is not a proof
or counterexample to unrestricted JC2, and does not supersede the exact
certificates on the two previously tested algebraic factors.

`PLAN.md` remains the sole dashboard. This isolated packet changes no active
cluster sources, jobs, prior certificates, or search coverage counts.

## 1. Matrix and precise question

For p=6, q=9, n=6 beta, let A be monic of degree n and define

    H = (1,2,4,5,6,7,8,10,11,12,13,14,0),
    M[l,h] = [t^(-l)] A^((9-h)/6),      1 <= l <= n-2.

The last column, h=0, has coefficient one. The twelve other effective
Magnus parameters remain arbitrary. Terms h=3 and h=9 are polynomial and
have identically zero tails; their omission changes no tail equation.
The required affine relation is

    M (c_1,c_2,c_4,...,c_14,1)^T = 0.

The mined row set was

    R_old = (1,2,3,4,5,6,7,beta,beta+2,2beta,3beta,4beta,5beta).

A unit minor on a specified algebraic locus is a valid exclusion there.
The question tested here is whether that particular row choice survives
restoration of coefficients outside the old sparse ansatz. A singular
minor is neither a solution of the whole tail system nor a Keller candidate.

There is also a logical distinction: modulo the FULL tail equations the
minor already vanishes, by the adjugate identity and the fixed last column.
Proving it a unit in that quotient would prove the quotient zero. A mere
specialization where the minor vanishes does not refute such an exclusion
on the full residual locus. We do not make that inference.

## 2. Exact blind spot, not a modular artifact

Take beta>=8 and

    D = t^beta + d2 t^(beta-2) + d3 t^(beta-3)
                  + d4 t^(beta-4) + lower terms,
    R = rho t^2 + sigma t + tau,
    A = D^6 + R.

The h=2 column is A^(7/6). Its expansion is

    A^(7/6) = D^7 + (7/6) D R + (7/72) D^(-5) R^2 + ... .

The first two summands are polynomial. The third starts at row 5 beta-4;
subsequent summands start at row at least 11 beta-6. Every old selected row
except 5 beta is at most 4 beta. Consequently all entries of this column
on R_old vanish except possibly the last, which is exactly (7/72) B, where

    B = rho^2 (15 d2^2 - 5 d4) - 10 rho sigma d3
        - 5 (sigma^2 + 2 rho tau) d2 + tau^2.                 (1)

This follows by extracting the constant coefficient of
R^2 (D/t^beta)^(-5). The relevant coefficients of the latter factor are
1, 0, -5 d2, -5 d3, 15 d2^2-5 d4.

Thus the original ordered determinant has the polynomial factorization

    det M[R_old,H] = -(7/72) B det N,                       (2)

where N deletes the last row and second column. In particular B=0 makes
the old minor singular even when rho is nonzero. Equation (2) is an exact
identity over the universal rational coefficient ring, not an inference
from a finite-field zero.

### A witness with nonzero high coefficients

For beta=9 or11 choose

    D = t^beta+t^(beta-2)+t^(beta-3)+3t^(beta-4)+t^(beta-5)+1,
    A = D^6+t^2.

Here d2=d3=1, d4=3, so B=0. The full coefficients of A at reversed positions
2 through7 are (6,6,33,36,125,180), all nonzero. Relative to the old core
(t^beta+t^(beta-5)+1)^6, their increments are
(6,6,33,30,125,180). The restoration also changes further interior slots;
it is not a member of the old six-high-plus-linear-remainder ansatz.

The exact old submatrix has rank6 at both beta=9 and beta=11. The full tail
matrix has rank13, as the replacement certificate below proves. Hence this
is a clean failure of a ROW CHOICE, not survival of the actual equations.

This specialization comes from an original polynomial with the stipulated
P-side support and descent. Set alpha=5, L=beta-5, and

    C = x^5 y^beta + x^3 y^(beta-2) + x^2 y^(beta-3)
                      + 3x y^(beta-4) + y^L + 1,
    P = C^6+y^2.

At x=1 it gives the displayed A. It has the rectangle, unique top corner,
pure extreme x/y rows and j-i<=6L strip. Its scaled polynomial is

    Ahat = E(x,w)^6 + x^(6L-2) w^2,
    E = w^beta+w^(beta-2)+w^(beta-3)+3w^(beta-4)+w^L+x^L.

At x=0 the initial polynomial is the sixth power E(0,w)^6 and has the
required w^(6L) factor. At infinity, set w=x^(L/beta)u and divide Ahat by
x^(6L). The limit is (u^beta+1)^6; the quadratic correction has exponent
-2+2L/beta<0 and disappears. Both P-side proper-power ends therefore survive.
Taking Q=C^9 supplies the matching support and common-power endpoint control,
not the full equations. This pair is NOT Keller; in particular dP(0,0)=0.
It does not refute a theorem requiring a genuine Keller pair, gradient-unit
input, full common-Magnus tails, or membership in the saved pilot factors.

A simpler gap witness D=t^beta+t^(beta-alpha)+1, A=D^6+t^2 works for
(alpha,beta)=(5,9),(7,9),(5,11),(7,11), with old ranks6,6,5,5.
These are secondary controls, not the sole basis of the failure statement.

## 3. Replacement: five rows force the quadratic coefficient to vanish

Let beta>=5, D be ANY monic degree-beta polynomial over a characteristic-zero
field K, and R=rho t^2+sigma t+tau with rho!=0. Coefficients of D, sigma and
tau are unrestricted. Even the Magnus coefficients may belong to K here;
no constant-in-z hypothesis is needed.

Use the five rows

    R_5 = (beta-2, beta, 2beta-2, 2beta, 3beta-4).           (3)

On these rows only the columns with numerators

    r = 9-h = (5,-1,4,-2,9)

can contribute. All eight other effective columns are zero there by their
first possible negative order, not by setting any Magnus parameter to zero.
In the displayed column order the 5x5 matrix C is lower triangular with

    diag C = ((5/6)rho, 1, (2/3)rho, 1, (3/8)rho^2),
    det C = (5/24)rho^4.                                  (4)

Indeed for r=1,...,5 the first negative term is (r/6)D^(r-6)R, at row
(6-r)beta-2. For r=7,8,9 it is binom(r/6,2)D^(r-12)R^2, at row
(12-r)beta-4. For r=-1,...,-5 it is D^r, at row -r beta.
The inequality beta>4 puts the five listed orders strictly before all other
columns. All rows lie in 1,...,n-2. This proves the triangular assertions
without any condition on the lower coefficients of D or R.

The last of these columns has fixed coefficient c_0=1, so (4) contradicts
all five tails vanishing when rho!=0.

### Polynomial certificate, without dividing by rho

Work instead over the universal Q-algebra of the coefficients of D,R and
all Magnus parameters, allowing rho to vanish or be nilpotent. Write
T=(T_(beta-2),T_beta,T_(2beta-2),T_(2beta),T_(3beta-4))^T.
The exact identity T=C(c_4,c_10,c_5,c_11,1)^T gives

    (5/24)rho^4 = sum(i=1..5) Cofactor_(i,5)(C) T_i.        (5)

Therefore rho^4 belongs to the ideal of these ORIGINAL normalized tail
equations. This is an explicit cofactor compiler and an all-coefficient
radical consequence for this family, not merely numerical inconsistency.
It is not the unrestricted original-plane inverse-residual certificate.

If rho=0, the earlier `linear-remainder-theorem.md` applies to this p=6,q=9
case: high-tail vanishing then forces T_(n-1)=0. Combining the statements,
no A=D^6+R with deg R<=2 and beta>=5 can satisfy the full scalar system with
T_(n-1) nonzero under the prior packet's parameter hypotheses.

## 4. Full 13-column replacement and the degree-adapted mechanism

For quadratic R the first negative rows of all effective columns, sorted,
are

    beta-2,beta, 2beta-2,2beta,
    3beta-4,3beta-2,3beta,
    4beta-4,4beta-2,4beta,
    5beta-4,5beta-2,5beta.

The correspondingly ordered numerators are

    (5,-1,4,-2,9,3,-3,8,2,-4,7,1,-5).

Their matrix is lower triangular and has the universal determinant

    det = (35/279936) rho^11.                              (6)

For beta=9 the rows are (7,9,16,18,23,25,27,32,34,36,41,43,45).
For beta=11 they are (9,11,20,22,29,31,33,40,42,44,51,53,55).
The smaller certificate (5) is preferable for exclusion; (6) explains why
the failed old minor was not a rank defect of the actual full matrix.

### General separated-leading-order theorem

Let p>=2, q>p, p not dividing q, J=ceil(q/p), and A=D^p+R, where D is monic
of degree beta and R has positive degree delta with leading coefficient rho.
Assume

    beta > J delta.                                      (7)

Retain every h=0,...,p+q-1 in S=sum c_h A^((q-h)/p), with c_0=1.
Discard only the identically polynomial columns, whose r=q-h is divisible
by p. For each other r in {1-p,...,q}, put

    j_r=0 for r<0,       j_r=ceil(r/p) for r>0,
    e_r=(p j_r-r)beta-j_r delta.

The expansion

    A^(r/p)=sum(j>=0) binom(r/p,j) D^(r-pj) R^j

has polynomial terms for j<j_r and first negative term at row e_r, with
coefficient binom(r/p,j_r)rho^j_r. Later terms have strictly smaller degree,
since each step decreases the degree by p beta-delta>0.

Writing k_r=p j_r-r in {1,...,p-1}, (7) gives
1<=e_r<=p beta-2. If two rows coincided, then
(k_r-k_s)beta=(j_r-j_s)delta, whose right side has absolute value <beta.
Thus k_r=k_s and j_r=j_s, hence r=s. Sorting these distinct first rows
makes the full effective-column matrix lower triangular, with nonzero
rational times rho^(sum j_r) as determinant. No nontrivial tail relation
with fixed c_0=1 is possible.

This is the usable general mechanism: choose rows by the actual FIRST
negative orders, not by a universal fit to one sparse support. For p=6,q=9
it excludes every 1<=deg R<beta/2, with arbitrary coefficients of D and R.
At beta9 this covers degrees1..4, and at beta11 degrees1..5. The older linear
lemma covers the degree-zero endpoint in the full forced scalar system.

## 5. What remains open

A general monic A of degree p beta has a unique monic approximate pth root D
with deg(A-D^p)<(p-1)beta, obtained by matching successive high coefficients
and dividing only by p. The bound (7) covers only a low-degree part of that
remainder range. Nothing here forces an arbitrary residual Keller pair
into it. Leading orders may overlap or cease to be negative outside (7);
the proof then supplies no exclusion.

In particular, this wave has NOT solved the universal restored-coefficient
ideal, excluded the entire six-high coefficient space, generalized the old
pilot certificates to every beta, or obtained a counterexample. The fixed
row-pattern assertion over the structural coefficient class is refuted;
the broader idea of adaptive row-certificate search is strengthened.

A concrete next algebraic target is a justified constraint on the approximate
root remainder degree, or a certificate handling its colliding-order strata.
More successes on old saved loci do not establish either statement.

## 6. Evidence, provenance and review scope

`python check.py` uses only Python's standard library and exact fractions.
Two fresh-process runs produced byte-identical `evidence.json` with 3410
assertions. It checks six fixed-template failure examples (including the
two non-high-zero examples), 13 degree-adapted full-rank examples, ten
five-row examples, the closed blind-factor formula, original support/descent,
and the indicated endpoint weights. Four complete 13x13 old matrices are
also recomputed by a separate polynomial-power/binomial-sum oracle.

Controls retain the rank-five pure sixth power and the beta=2,delta=1
quartic/sextic boundary example: at v=1, D=t^2-1, A=D^2+t,
S=A^(3/2)-(3/8)A^(-1/2) has T1=T2=0 and T3=-1/16. It is outside the strict
separation bound and must not be excluded. An initial check omitted that
negative Magnus summand; that test setup was corrected before final replay.

Checker SHA-256: `fddc1504a6dd0aba70ebf5cea0c715c21f6062626ef85b06202c94070e1c35cb`.
Evidence SHA-256: `a372d51d3ac323db8e64046faee11a54226e007f2982bfa49d4e3fa1d87f5abf`.
The general theorems are the written proofs, not a consequence of the finite
check count. These are self-checks and an alternative computational oracle,
NOT independent mathematical review or formal verification.

Internal inputs at the pinned main: the wave2 proof-miner README and compiler
`exceptional-locus/full_tail_locus.py`; the scalar-tail theorem packet;
`research/signed-weight-resonance-20260910/README.md`; and
`research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/linear-remainder-theorem.md`.
The last is the direct predecessor of the low-remainder argument.

Primary background checked: Guccione--Guccione--Valqui, *A system of
polynomial equations related to the Jacobian Conjecture*, arXiv:1406.0886v3,
https://arxiv.org/html/1406.0886v3 (2024), for the polynomial-system setting.
No external implementation or proof prose was copied. No historical novelty
claim is made for leading-order separation or for the resulting family
exclusion; this is a new scoped derivation in this packet.
