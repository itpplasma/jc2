# Y2 algebraic-root realization review

20 September 2026. **PASS WITH SCOPE.** This is a fresh Luna Max audit of
algebraic-root-realization-of-the-generic-chart.md at the requested frozen
base. It checks the source-ring inclusion, the Kummer root, the Gauss
valuation, finite axis coverage, quasi-finiteness, and the claimed d=1
adapter. It does not promote the generic analytic normal form that the note
takes as an input.

## Frozen inputs

Observed checkout: main@bffde657e4efd4f1ffbbce6ea8893e26d90c5856.

The author note names main@9b3ed338 as its input; the note itself was frozen
at the current requested checkout.

| input | SHA-256 |
|---|---|
| algebraic-root-realization-of-the-generic-chart.md | e0bb9bc03186ed7e28240e6af0a1a3ebe9daed182c2d8226f9108a56a8698953 |
| boundary-cancellation review 163 | d46b10b8e6bf67b00216f0534608ae237142f0a170885bd09238e5940b5b8129 |
| note-02 polynomialization review 164 | 846dd86064895f4773262bf40396cab3e68b8ed1afd39ca843ae206e875e3590 |

No checker or replay receipt is supplied. The current worktree contains
unrelated concurrent edits and untracked review directories; none was
modified by this audit.

## Verdict

**PASS WITH SCOPE.** Conditional on the finite-normalization setup and the
generic boundary normal form, the note does supply the missing algebraic
Kummer realization:

- a global source coordinate with negative E-valuation gives an algebraic
  root z with z^m=1/x;
- the selected extension of v_E is unramified, so z is a normalized
  uniformizer and the Kummer inertia index d is one;
- the finite Laurent subtraction makes w=(y-phi(z))/z^(m+e) an element of
  L(z), not merely a formal coordinate;
- the resulting valuation is the z-adic Gauss valuation on C(z,w);
- S is contained in B and therefore polynomializes in C[z,w];
- the z=0 axis maps finitely and surjectively onto every finite point of E;
- the induced auxiliary map is quasi-finite, and its map to the normalized
  Kummer surface is a birational quasi-finite open immersion.

This is a genuine chart adapter, but it remains conditional on the
pre-existing generic normal-form theorem and its identification of e with
the actual divisorial ramification index.

## 1. A source coordinate must have a pole

If both original coordinates were in the DVR O_(Y,E), the map
C[x,y]=B -> O_(Y,E) would define Spec O_(Y,E) -> X. Composing with the open
immersion X -> Y agrees with the canonical map to Y on the generic point.
Separatedness forces equality, so the closed point (the generic point of E)
would lie in X, contradicting that E is missing. Thus one coordinate has
negative E-valuation. Exchanging x and y is a legal global linear source
change, and m=-v_E(x)>=1.

This uses the actual open immersion and the same function field; it is not a
formal argument about a local chart.

## 2. Kummer root and d=1

With t in L satisfying v_E(t)=1, write x=t^(-m)a with a a unit in the
DVR R_E. If z^m=1/x and lambda=z/t, then lambda^m=a^(-1). The algebra
R_E[lambda] is finite etale because lambda is a unit and the derivative
m lambda^(m-1) is a unit in characteristic zero. Localizing at the branch
selected by the analytic normal form gives an unramified DVR extension.
Therefore v'(z)=v'(t)=1 and v' restricts to the normalized v_E without
a value-group multiplier. In the Kummer decomposition/inertia notation of
note 02, this is exactly d=1. A residue-field extension is still allowed;
unramified does not mean split.

Globally, T^m-1/x is irreducible by the x-adic Eisenstein valuation (or use
u=z^(-1) and T^m-x), so [L(z):L]=m and the extension is cyclic over C.
The local root is consequently a place of this specified algebraic field,
not a new transcendental formal variable.

## 3. The transverse coordinate is algebraic/rational

On the generic analytic patch, x=z^(-m) and the source volume identity gives

    dx wedge dy=-m z^(-m-1)y_v dz wedge dv,
    ord_z(y_v)=m+e.

The coefficients of y at exponents below M=m+e are therefore constant along
the generic divisor. The normal-form finite Laurent polynomial phi collects
these constants, and

    w=(y-phi(z))/z^M

has nonzero transverse derivative. Since phi is finite, w lies in L(z);
the inverse formula y=phi(z)+z^M w gives L(z)=C(z,w). Thus no infinite
formal coordinate change is being algebraized.

The residue of w is nonconstant on the chosen cover, hence transcendental
over C. For a nonzero finite Laurent polynomial
f=sum_j a_j(w)z^j, its lowest coefficient is nonzero in the transcendental
residue. Therefore v'(f)=min{j:a_j!=0}; quotients give the ordinary Gauss
valuation and residue field C(w). This establishes the valuation statement,
including the absence of hidden coefficient cancellation.

The identity for the pulled-back Jacobian is then exact:

    J_(z,w)(P composed with R_phi,Q composed with R_phi)
      = -m z^(e-1).

## 4. Why S is contained in B and polynomializes

For A=C[P,Q] and S the integral closure of A in L, every element of S is
integral over A and hence integral over B because A is a subring of B.
The polynomial ring B=C[x,y] is integrally closed in L, so S is contained
in B. Since the selected Gauss valuation restricts to v_E and every s in S
is regular at E, the finite Laurent substitution of every s has no negative
z exponent. Thus

    v_E(b)>=0  iff  b composed with R_phi is in C[z,w],
    S -> C[z,w].

This is the actual-source step; it would be false for arbitrary rational
functions or a localized control with extra units.

## 5. Finite axis coverage and quasi-finiteness

For the height-one prime I_E in S, restriction to z=0 has kernel exactly
I_E: an s in S vanishes on the axis iff its nonnegative Gauss valuation is
strictly positive, iff s belongs to I_E. Hence S/I_E injects into C[w].
Because E is a curve dominating an affine target curve, the image contains
a nonconstant polynomial f(w). The monic equation
c^(-1)(f(T)-f(w)) makes w integral over S/I_E, so C[w] is finite over this
image. Integral lying-over gives a finite surjection from the axis to E,
including points outside the initial analytic patch.

On z!=0, R_phi is the degree-m finite etale root cover of the source open
x!=0, so fibers are finite. The axis fibers are finite by the preceding
integral extension. Therefore h:A2_(z,w)->Y is quasi-finite everywhere.
The axis factors through E because all elements of I_E restrict to zero.

Let Z be the normalization of S in L(z). Since C[z,w] is normal and
contains S, every element integral over S in L(z) lies in C[z,w], so
Z embeds there. The induced A2->Z map is birational and quasi-finite;
Zariski's Main Theorem, followed by normality of Z, gives an open
immersion. No global invariance of this auxiliary open under all Kummer
automorphisms is needed for the local stabilizer arguments.

## First unsupported bridge

The note does not independently prove the generic analytic/formal boundary
normal form it assumes, in particular the finite constant Laurent jet with
the target-volume order m+e and the identification of that e with the
actual divisorial ramification index. Its actual new implication is

    assumed generic normal form for an actual E
      -> algebraic Kummer extension with normalized z,
         d=1, S embedded in C[z,w], and finite axis coverage.

That implication passes. Without the normal-form premise, the note does not
show that every actual missing divisor has such a chart. The downstream
quotient-germ, missing-divisor disjointness, and horizontal-budget results
must retain this dependency.

## Nonclaims and reopening condition

No claim is made that the auxiliary plane is the original source, that every
positive jet is impossible, or that a finite axis endpoint contradicts
Keller. The construction does not prove JC2, a monic key, or endpoint
growth. It should be promoted only as a conditional chart adapter after
reconciling the normal-form theorem's exact scope and the e=e_E valuation
bridge.
