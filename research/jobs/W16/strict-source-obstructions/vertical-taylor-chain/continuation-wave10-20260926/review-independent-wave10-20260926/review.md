# Independent review: opposite-orientation Taylor cut

Disposition: **correct as a scoped exact-J narrowing**, under the stated fixed case and hypotheses. I find no invalid bridge in the odd-d contradiction or the even-d residual equation. This does not establish a source pair, exclude the opposite orientation for even d, or promote any source-global statement.

## Frozen scope and provenance

Reviewed candidate `continuation-wave10-20260926/result.md` and its sibling `candidate.patch`; hashes and base are in `review-freeze.json`. The base is `ed9230009c89fd517192009ba057ac9b87f4ecdd`. The ambient uncommitted candidate is already present at the same path, so `git apply --check` reports that the file exists; this is a path collision, not a patch-content rejection. The patch bytes equal the frozen patch hash.

The scope is the Q-zero orientation for fixed `(h,k)=(2,3)`, `m=1`, fixed `d>=3`, scalar `c*kappa!=0`, and `rho(a+x)=r_1*x+O(x^2)` with `r_1!=0`. It uses the exact constant-J rows and polynomial degree termination `deg_t A<=q=3d`, `deg_t B<=p=2d`, plus the prescribed leading row. It makes no existence inference from the formal recurrence.

## Independent derivation

Put `A=Q=sum U_i x^i`, `B=P=sum V_i x^i`; then `J_(x,t)(A,B)=-kappa`, with `U_0=0`, `V_0=ct+e`. The coefficient of `x^n` is

`sum_(i+j=n+1)(i U_i V_j' - j U_i' V_j) = -kappa*[n=0]`.

Isolating the `j=0` term gives `U_1=-kappa/c`, `U_2=kappa V_1'/(2c^2)`, and

`U_3=kappa V_2'/(3c^2)-kappa*((V_1')^2 - V_1 V_1''/2)/(3c^3)`.

Thus the ordered-swap orientation and all three displayed signs are correct. Since `rho^3` begins at `x^3`, the leading-form conditions give `[t^q]U_1=[t^q]U_2=0` and `[t^q]U_3=beta*r_1^3!=0`. In particular `[t^q]U_2=0` says `[t^(q+1)]V_1=0`; together with `deg V_1'<=q` (from `deg U_2<=q`) this yields `deg V_1<=q`. Also `deg V_2'<=p-1=2d-1`.

If `V_1` has degree `r>=1` and leading coefficient `A_r`, the quadratic expression has degree `2r-2`; its leading coefficient in `U_3` is

`-kappa*A_r^2*r*(r+1)/(6*c^3)`,

which is nonzero over `C` under `c*kappa!=0`. For `2r-2>p-1`, `V_2'` cannot cancel that term, so `deg U_3<=q` forces `2r-2<=q`; for `2r-2<=p-1`, that same bound follows from `p-1=2d-1<3d=q`. Hence `r<=floor((q+2)/2)` in every surviving case (with the zero/constant cases harmless).

For odd `d`, `q` is odd and the bound gives `r<=(q+1)/2`, hence the quadratic term has degree at most `q-1`; `V_2'` has degree at most `2d-1<q`. This makes `[t^q]U_3=0`, contradicting `beta*r_1^3!=0`. For even `d`, the only possible degree supplying `t^q` is `r=(q+2)/2`; the coefficient equation is exactly

`-kappa*A_r^2*r*(r+1)/(6*c^3)=beta*r_1^3`.

Over `C` this is soluble with two nonzero square-root choices, so it is a necessary residual condition, not a contradiction. Its coefficient index is `r=(3d+2)/2`.

## Review limits

All steps use the stated fixed degree caps and exact-J identities; none silently replaces formal Taylor data with a polynomial source pair. The leading requirement depends on the simple root `m=1` and `beta*r_1^3!=0`; the conclusion should not be transferred to another multiplicity or orientation without re-derivation. Later leading, termination, power, and literal-membership rows can still obstruct even the even-d coefficient choice. No broader exact source conclusion follows.
