# Predictions frozen before the canonical-source regression

Status: prediction record only. Universal H9 is not a computational claim.

The checker to be added next must use exact SymPy arithmetic only, no floating
root choices and no Groebner basis.

P1. For the contact `h=z^2+1`, `k=z^3+3z/2`, `(m,n,D,E)=(2,3,1,1)`, the
terminal defect `B=k^2-h^3` has degree two, is squarefree, and the canonical
source division `L_j(W)=B W'+(1-(5-j)/6)B'W` leaves remainder degree `<1`.

P2. For exact sample defect rows through five, the recursive canonical pair
reproduces every prescribed defect row and its computed Jacobian row equals
the canonical remainder. The homogeneous defect has every lower pair row and
every canonical source coefficient zero and therefore MUST be accepted.

P3. Under the finite angular rescaling `z -> z(1+s)` of the same homogeneous
contact, the canonical reconstruction must reproduce the exact Taylor rows of
both h and k. Its first canonical source coefficient is `-3`, while all later
ones through the tested order vanish. This is a source-changing control, not a
marked H9 candidate.

P4. For the R9-02 descended `(3,4,E=3,D=1)` contact over BOTH roots of
`54 beta^2-36 beta+5=0`, the exact contact source is nonzero, the defect has
degree 16, and the full chart source retains the two extra rows `z*t` and
`t^-10`. A fixed-defect source repair beginning at relative drop five has
angular degree one and is therefore below the exact fixed-defect gap 15.

P5. Every tested image polynomial under `L_j` has degree exactly
`deg(W)+deg(B)-1`; no exceptional constant/kernel column may appear, including
`j=S` and indices beyond the component radial degrees.

A failure of any prediction is to be recorded as a mathematical/checker
falsifier before any route is continued.
