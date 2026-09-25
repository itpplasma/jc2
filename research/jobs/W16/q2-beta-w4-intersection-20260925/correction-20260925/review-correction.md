# Review wording correction: exact restriction map

This addendum corrects the quotient-ring wording in the frozen
`../review-independent-luna-low/review.md`. The original review file is
preserved unchanged.

Replace its sentence beginning “Modulo `(F)` in the intersection ring” and
the following restriction/differential explanation with:

> Use the restriction map `res:I -> S/(F) ~= C[Y]`, where
> `S=C[X,Y]=C[F,Y]` and `I=C[F,FY,FY^2]`. Its image consists of constants:
> the unique monomial expansion for an element of I has terms `F^aY^b` with
> `b<=2a`, and the only such term with `a=0` is the constant. Its kernel is
> `I intersect (F)S=(F,FY,FY^2)I`, not in general `(F)I` (indeed `FY` is in
> the kernel but `Y` is not in I). Consequently for each source output P in
> I, `P-c_P=F H_P` for some scalar c_P and source polynomial H_P. Along the
> smooth curve F=0, `dP=H_P dF`; the same holds for Q. Their gradients are
> proportional there, so the Jacobian vanishes on that curve. A constant
> Jacobian is therefore zero.

The review's PASS WITH SCOPE verdict for the exact intersection and the
conditional nonzero-J consequence remains mathematically unchanged, but this
wording repair has not itself been independently re-reviewed. No actual
chart admission or source-wide exclusion follows.
