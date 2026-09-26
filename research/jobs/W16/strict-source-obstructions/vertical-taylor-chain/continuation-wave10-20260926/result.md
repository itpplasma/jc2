# Opposite-orientation Taylor cut for (h,k)=(2,3)


Consider the previously uncovered branch `Q(a,t)=0`, with `P(a,t)=ct+e`,
`c*kappa!=0`, `x=s-a`, and `rho(a+x)=r_1*x+O(x^2)`. Put the ordered
vanishing pair first: `A=Q=sum U_i*x^i`, `B=P=sum V_i*x^i`. Its Jacobian
is `-kappa`, `deg_t A=q=3d`, `deg_t B=p=2d`, and the leading row is
`[t^q]U_3=beta*r_1^3!=0`. (There are no prescribed `x` or `x^2` terms in
`rho^3`.) The exact recurrence gives

    U_1=-kappa/c,
    U_2= kappa*V_1'/(2*c^2),
    U_3= kappa*V_2'/(3*c^2)
         - kappa*((V_1')^2-V_1*V_1''/2)/(3*c^3).

Since `[t^q]U_2=0` and `deg_t U_2<=q`, the coefficient of `t^(q+1)` in
`V_1` vanishes, hence `deg_t V_1<=q`. Also `deg_t V_2'<=p-1=2d-1`.
If `V_1` has degree `r>=1` and leading coefficient `A_r`, its quadratic
contribution to `U_3` has degree `2r-2` and coefficient
`-kappa*A_r^2*r*(r+1)/(6*c^3)`, which is nonzero. Whenever `2r-2>p-1`,
that term cannot cancel against `V_2'`; termination `deg_t U_3<=q` then
forces `2r-2<=q` (otherwise contradiction). If `2r-2<=p-1`, the same
inequality already holds. Thus in every surviving case

    deg_t V_1 <= floor((q+2)/2).

For odd `d`, `q=3d` is odd and this implies `deg_t V_1<= (q+1)/2`, so the
quadratic term in `U_3` has degree at most `q-1`. The `V_2'` term also has
degree `<q`. This contradicts `[t^q]U_3=beta*r_1^3!=0`. Therefore the
Q-zero orientation is excluded for every odd `d>=3`, using exact-J rows,
leading multiplicity, and polynomial degree termination alone.

For even `d`, the bound permits degree `r=(q+2)/2`; only that endpoint can
supply a `t^q` term in the quadratic expression. Writing
`V_1=A_r*t^r+...`, the leading row then forces exactly

    -kappa*A_r^2*r*(r+1)/(6*c^3) = beta*r_1^3.

This equation is not contradictory over `C`; it fixes `A_r` up to the two
square roots. Thus the exact first coefficient left open by this cut is the
coefficient `[t^((3d+2)/2)]V_1` for even `d`. Lower coefficients of `V_1`,
`V_2` and later transverse data remain coupled to subsequent leading,
termination, power and literal-membership rows. No claim that this necessary
coefficient choice extends to a full array is made. This closes the opposite
orientation only for odd `d`; it does not repeat or broaden the prior cut,
and it leaves the even residual profiles open.
