# Independent bounded extension review: weights (2,7), primitive pencil

VERDICT: PASS for this exact single-field extension and its scoped
counterexample. No universal inverse or zero-count claim is promoted.
This is a bounded extension of the existing reviewed flow control, not
another registry or source assembled from several controls.

Observed HEAD: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full staged+unstaged tracked `git diff HEAD --binary` SHA256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Exact existing-input SHA256:
- `research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-control.md`: `ffc2d0adb390e5913416e6ac105f44138497c1c7095fb7f2a34f92eb1ab32efc`
- `research/jobs/B0/sol-global-dmodule-20261002/sol-flow-20261002-control-review.md`: `d3075c1b055e0c01ad8e40c43277b056326184d3703e9061681c4d6d30286ca9`
- `docs/agent/mathematical-contract.md`: `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`
Exact formula packet SHA256: `34b9aabde7d3b48526769715ede5f7225ff25b68fcea6bc8517e792b193c2fd2`.
Formula packet: E=x(2+5xy^4)partial_x+y(7-2xy^4)partial_y; z=xy^4; W=30-3z; I=y^2/(x^7 W^13); V=xyW; source=C^2.

## 1. Complete plane field, all zeros, invariant and saturation

On the ENTIRE C2 let

    z=xy^4, W=30-3z,
    E=x(2+5z)partial_x+y(7-2z)partial_y,
    F=y^2, G=x^7 W^13, I=F/G, V=FG/d=xyW.

The divergence is (2+10z)+(7-10z)=9. On either coordinate axis vanishing
forces origin. Off the axes it requires z=-2/5=7/2, impossible. Hence
EVERY affine zero is origin, with derivative diag(2,7). There is no
source deletion, pole of E, extra saddle, or unchecked zero.

Ez=zW, EW=-3zW. Logarithmic differentiation gives

    EI/I=2(7-2z)-7(2+5z)-13(-3z)=0,
    EV/V=(2+5z)+(7-2z)-3z=9.

The reduced F,G are coprime. Full differentiation gives

    W_raw=(G F_y-F G_y,F G_x-G F_x)=30 d E,
    d=x^6 y W^12, lambda=1/30.

This is the FULL gcd: the components of E are coprime, since x,y divide
neither opposing component and 2(2+5z)+5(7-2z)=39. All repeated member
components, including W, occur in d with their actual exponents.

## 2. Exact area and rational Jacobian identities

The exact derivative formulas are

    I_x/I=30(2z-7)/(xW),
    I_y/I=30(2+5z)/(yW).

Therefore h=V/(30I) satisfies E=h X_I, with X_I=I_y partial_x-I_x partial_y.
Independently div(h X_I)=J(h,I), so

    J(h,I)=9, Eh=9h,
    i_E(dx wedge dy)=(V/30)dlog I,
    dlog I wedge dV=-270 dx wedge dy,
    J(I,V)=-270 I.

These are source-full rational identities with all poles retained. The
area/log-symplectic normalization is 1/30, not 1. Neither h nor I is
asserted polynomial; V and E ARE polynomial. The existing universal
control's H is I^3 and its companion is h/(3I^2)=V/(90I^3). This
matches its original normalization exactly; the chain-rule factor is retained.

## 3. Local branch one and independent GLOBAL primitivity proof

Near origin choose the analytic unit branch w=W/30 with w(0)=1, and put

    u=x w^(5/3), v=y w^(-2/3).

Then Eu=2u, Ev=7v, the coordinate Jacobian is exactly 1, and

    V=30uv, I=30^(-13)v^2/u^7.

The generic local member is the SINGLE irreducible cusp v^2-k u^7=0;
the axis exponents are (2,7), local ell=1. No global primitivity is
inferred merely by counting that local branch.

For an independent global check fix ANY i!=0. On I=i set

    a=z/(W V^3), D=i^3+3a^10.

Algebra gives the exact field model and recovery formulas

    V=a^3/i, W=30i^3/D, z=30a^10/D,
    x^3=a^2 D^5/(30^5 i^16),
    y=a^3 D/(30i^4 x).                                (K)

Conversely these formulas recover xy^4=z, W=30-3z, I=i and V=xyW.
The cubic in (K) is irreducible over C(a): its right side has valuation
2 at a=0, so it is not a cube. Over C containing the cube roots of unity,
this is the exact Kummer irreducibility criterion for degree three.

No component of F-iG can be wholly contained in x=0,y=0,or W=0: each
would force contradictory simultaneous equations except the isolated
origin. Thus every component meets the open set where (K) is reversible.
The irreducible Kummer model proves the COMPLETE member irreducible and
connected after removing its finite base point. This proves I primitive
on its actual carrier, without an assumed primitive replacement.

## 4. ALL normalized boundary points and exact ramification

The map to P1_a has degree 3. It is totally ramified at a=0, at the TEN
distinct nonzero roots of D, and at a=infinity. At every other point it
is unramified. Orders of the right side of x^3 in (K) are respectively
2,5,-52, each coprime to 3. Riemann-Hurwitz therefore gives genus 10:

    2g-2=-6+12*2=18.

The following table lists every exceptional normalized point. A valuation
is in its intrinsic uniformizer, with the actual source coordinates.

| point | ord a | ord D | ord x | ord y | ord W | ord V | source mark |
|---|---:|---:|---:|---:|---:|---:|---|
| a=0 | 3 | 0 | 2 | 7 | 0 | 9 | finite source origin/base point |
| each D-root (10 points) | 0 | 3 | 5 | -2 | -3 | 0 | source infinity |
| a=infinity | -3 | -30 | -52 | 13 | 30 | -9 | source infinity |

Every other normalized point has finite nonzero x,y,W and is retained
in the affine source. Thus there are exactly ELEVEN source-infinity
points. The origin is finite on the plane but excluded from the morphism
carrier of I; the actual generic H-fiber has twelve punctures. These
markings are kept distinct.

At each D-root a_j, V_j=a_j^3/i is finite nonzero, and

    ord(V-V_j)=ord(a-a_j)=3.

Its local degree over V, equivalently h=V/(30i), is exactly THREE. This
is the ACTUAL coordinate field, not an auxiliary-root artifact: a and
x are rational functions in source coordinates, while (K) recovers y.
The coordinate orders (5,-2) prove genuine source escape.

The leaf time form is

    theta=dh/(9h)=dV/(9V)=da/(3a).

It has residue +1 at the finite origin, residue -1 at a=infinity, and
order +2 with residue zero at EACH D-root. Its complete divisor degree
is 10*2-2=18=2g-2. The rational h orders are +9 at origin, -9 at infinity,
and zero at every D-root. No omitted valuation or leading cancellation
is hidden. The ten finite-nonzero-h exits occur at finite complex time
and ramification index three; E has pole order two on this normalization.

As an additional completeness check, V has degree 9. Its local degrees
are 9 at origin, 9 at infinity, 3 at each D-root, and 1 elsewhere.
The ramification total 8+8+10*2=36 gives the same genus via
2g-2=-2*9+36. The ten V-values are distinct because gcd(3,10)=1;
all ten corresponding source branches are included in the count.

## 5. Whole members and exact scope of the falsification

The complete zero member is y^2, whole multiplicity 2. The complete
infinity member is x^7 W^13. W=30-3xy^4 is irreducible, is coprime to x,
and avoids the origin. Thus its whole-member gcd is gcd(7,13)=1.
Every nonzero finite member is irreducible reduced by (K).

Hence this SINGLE coherent full-plane source retains ALL-positive nodes,
checked global primitive I, one local generic branch at its positive node,
and polynomial V=rad(FG), yet has only ONE whole multiple member. It
refutes 'these premises imply two whole multiple members' and any stronger
inference banning finite-nonzero-V infinity exits. It does not refute the
stronger premise explicitly requiring TWO actual whole multiple members
with aligned markings, and must not be merged into that source argument.

The first invalid bridge in that attempted continuation is promoting
local axis exponents (2,7) to whole infinity multiplicity 7: the actual
additional component W has exponent 13 and misses the base set. The
local calculation correctly sees ell=1 but cannot remove this component.

Independent exact differentiation over QQ(x,y) returned divE=9,
W_raw/d=30E, gcd(E_x,E_y)=1, EI=0, EV=9V, J(h,I)=9 and J(I,V)/I=-270.
The Kummer model, complete valuations and irreducibility proofs above
carry the global claims; no bounded search or source mixing is used.
NON-CLAIMS: no multiple-positive-zero example, no noninverse Keller pair,
no actual aligned-two-whole-fiber source, no theorem promotion.
