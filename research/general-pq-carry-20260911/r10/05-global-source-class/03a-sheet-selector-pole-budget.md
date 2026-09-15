# A universal pole-budget theorem for character-sensitive sheet selection

Decision: INVENT A NEW PATH using the divisor of the selector differential.
Status: AUTHOR PROOF; independent review pending. This is a universal
auxiliary theorem, not a JC2 source-survival theorem.

## 1. Precise setup

Let X be a smooth connected projective curve of genus g over an
algebraically closed field of characteristic zero. Let p0,...,p_(r-1) be
distinct points, r>=2, with local parameters t_i. Suppose a rational
function E has

    E=1+O(t_0^M) at p0,
    E=O(t_i^M) at p_i for i>0,

where M>=1. Suppose all its poles lie in a permitted opposite-boundary
set disjoint from these points. Write

    e=deg div_infinity(E),
    s=number of distinct poles of E.

The function is nonconstant because its values include both 0 and 1.

## 2. Selector pole-budget theorem

Every such E satisfies

    e >= M(r-1),                                        (1)
    e >= r(M-1)-2g+2-s.                                 (2)

Proof of (1). E has zeros of order at least M at r-1 distinct points.
A principal divisor has degree zero, so the total pole order is at
least M(r-1).

Proof of (2). At every p_i, the differential dE has a zero of order at
least M-1, including p0 because differentiation removes the constant 1.
At a pole of E of order e_j, dE has pole order exactly e_j+1 in
characteristic zero. It has no other poles. Since deg div(dE)=2g-2,

    deg div_zero(dE)=2g-2+e+s >= r(M-1).

Rearranging gives (2). QED.

These inequalities include every point of the selected connected component.
If a cyclic cover is reducible, apply them COMPONENTWISE with the number
r of relevant points on that component. It is false to assign all sheets
to one component automatically: on a disconnected normalization some
component selectors can be constants and have no pole cost.

## 3. Sharp result on the B16 canonical cover

On z^2=1+4y the smooth completion is P^1_z. The two points over y=0 are
z=-1,+1. If the selector has no poles except z=infinity, it is a polynomial.
With r=2, g=0, s=1, (2) becomes

    deg E >= 2M-1.                                      (3)

This bound is sharp for every M>=1. Define, over Q,

    E_M(z)= integral_(-1)^z (1-v^2)^(M-1) dv
             / integral_(-1)^1 (1-v^2)^(M-1) dv.         (4)

The denominator is a positive nonzero rational number (or directly the
nonzero rational beta-integral). E_M is a polynomial of degree 2M-1,

    E_M=0 mod (z+1)^M,
    E_M=1 mod (z-1)^M.                                  (5)

The vanishing orders follow by integrating a derivative with zeros of
order M-1 at both endpoints. Conversely, (5) forces E' divisible by
(z^2-1)^(M-1), proving (3) independently of divisor language.

An exact symbolic replay for M=1,...,6 verified degree and both congruences.
These finite checks are controls; (3)--(5) prove the all-M statement.

## 4. Application to the bottom source-cover construction

R9-05's single-sheet transfer uses a precision at least

    M=b+d+a+1

for the worst pole of G F_t F^q dt. A global polynomial finite-jet
selector can indeed isolate one residue. However, if its connected
component contains r bottom sheets, its pole divisor necessarily pays
at least the maximum of (1) and (2).

In particular, a proposed degree-free selector on the B16 two-sheet
rational cover is impossible: exact M-jet isolation requires degree
2M-1, not a bounded degree independent of M. This lower bound complements
the upper growth estimate in R9-05 note 06.

No inference is made that a polynomial mate itself must have this selector
as a factor or obey its pole budget. The theorem only constrains proofs
which introduce E and then claim its infinity contribution is harmless.
To turn it into a JC2 obstruction one must compare the budget with a
PROVED marked adjoint allowance, or construct a different character-aware
functional. Artificial selector cost is not by itself nonexistence of Q.

## 5. Relation to the three calibrations

H5's two-row covector has a meromorphic residue representation with a
compensating finite pole. The bottom moment requires either a character
projection or all sheets, with the latter sometimes cancelling to zero.
B16 has the explicit two-sheet cover above. The common issue is therefore
not lack of a residue formula: it is preserving the allowed divisor/jet
budget of the dual test object when transporting it globally.

The theorem uses only the degree of a principal divisor and of a canonical
divisor. The literature ledger pins primary references for those standard
curve facts; the polynomial proof of (3) is self-contained.
