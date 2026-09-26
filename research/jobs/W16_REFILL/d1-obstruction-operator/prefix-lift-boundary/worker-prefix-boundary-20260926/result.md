# Common-root class at the finite and boundary divisors

**Result: precise block.** The first-face locus gives one global correction `U`; its second-root obstruction is a class in the seven-dimensional principal-part space for `r=s^6`, `d=3`, `(h,k)=(2,3)`. The two pieces are orders at most five at `s=0` and at most two at `u=0`. The boundary summand is realized by `V=s^5/2`, for which `V_inf=u^3 V(1/u)=1/(2u^2)`. This is a common-root calculation, with no independently selected constants at roots.

For the complete literal pair

```text
H=s^6*t^3+t^2,  E=s^2*t*(s^3*t+s)^3,
P=H^2+E,  Q=H^3+(3/2)HE,
```

`P,Q` lie in `I=C[t,st,s^2*t,s^3*t+s]`, have degrees 6 and 9, and obey the shared first-face `U=1` in both charts. Their common second coefficient is `V=s^5/2`, so the nonzero boundary class is present in a complete polynomial array. The exact full power residual first fails at `R4`: its degree is 14 instead of the required defect degree 5, with coefficient `[t^14](Q^2-P^3)=-3s^34/4`. Its Jacobian is nonzero but nonconstant, and the low endpoint determinant is zero. Thus this realization of the boundary class is excluded by the complete system and terminates neither as a Keller pair nor as a source.

The endpoint cannot by itself kill the class. Keeping the same high arrays and `V_inf`, set `P=P0+c`, `Q=Q0+t`, where `P0=H^2+E`, `Q0=H^3+(3/2)HE`, and `c=s^3*t+s`. These remain complete members of `I`, preserve the degrees and shared `U=1`, and their low endpoint determinant is exactly 1. They fail the complete power row (residual degree 14, required 5) and constant-Jacobian equation (`[t^10]J=27s^27/2`). This is a hostile endpoint control, not a full-system survivor.

For one other fixed `P` in the same boundary class, the complete power recursion forces `q_9,...,q_3` and then `q_2=-3*(3s^15-40s^12-s^11+30s^8-12s^4+2)/(16s^2)`, with `lim_(s->0) s^2 q_2=-3/8`; hence no polynomial `Q` exists for that `P`. This is a fixed-`P` termination obstruction only.

**Remaining block:** these calculations do not quantify over every `P` and every allowed principal part, including variable low coefficients. They provide neither a uniform consequence of all power/J/membership/endpoint rows nor an admissible full-array survivor. If the class vanishes, the proved consequence is only a third-coefficient common polynomial in `I`; later coefficient rows and termination remain to be established. No profile exclusion, chart-admission result, or W16 conclusion follows.

Evidence used: `astra-xhigh-20260926T013522Z/result.md` and `worker-principal-part-boundary-20260926/result.md` in this capsule. The existing exact controls are recorded there; this note makes no new computational claim.
