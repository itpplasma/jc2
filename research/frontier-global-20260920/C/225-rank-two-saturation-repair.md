# Rank-two polynomial modules and the direction-generator distinction

21 September 2026. AUTHOR proof/control; fresh independent review required.
Consumer: torsion/39 Theorem T and its lower-degree representation.
This concerns polynomial modules, not a universal curve-complement theorem.

## Exact countercontrol

Let p=t^3-t, R=C[p], s=7, and set

    q_star=p^2*t,
    L0=span_C{1,p,p^2,(p-1)*t},
    L=q_star+L0.

All members of L are monic of degree seven. L0 contains every polynomial
in p of degree at most six. Over a squarefree fibre p=u with u!=1,
(p-1)t separates every root pair. The evaluations of L on any root triple
have linear span contained in span{(1,1,1),(t1,t2,t3)}, hence rank at most
two. The cubic has symmetric monodromy: its two simple critical points
have distinct critical values and their transpositions generate S3.

Nevertheless there is NO m in L0 such that L is contained in R+Rm.
Indeed every m in L0 has the form A(p)+c(p-1)t with c constant. If c=0,
R+Rm=R cannot contain q_star. If c!=0, every t coefficient of an element
of R+Rm in the R-basis (1,t,t^2) of C[t] is divisible by p-1. The
t coefficient p^2 of q_star is not. This contradicts the direction-generator
claim in Theorem T as a module assertion.

This is an affine polynomial-space control, not an assertion that this L
is the full geometric jet stratum of a Keller divisor. Its role is to
refute the unqualified module implication used in the printed proof.

The saturation of R L is R+Rt, and t is not in L0. Dropping the unsupported
membership m in L0 repairs the representation, as follows.

## Repaired algebraic theorem

Let p be a nonconstant polynomial of degree r>=2, R=C[p], K=C(p), and
let L=q_star+L0 be a finite-dimensional affine space of polynomials.
Assume 1 belongs to L0, deg q_star=s, every direction has degree at most
s-1, and

    dim_K span_K(L) = 2,
    some f in L0 does not belong to R.

Then there is a polynomial m not in R with deg m<=s-1 such that

    L subset R+Rm.

No membership m in L0 is asserted.

### Proof

Write E=C[t], a free R-module of rank r with basis 1,t,...,t^(r-1).
Let V=span_K(L) and S=V intersect E. The submodule S is saturated:
if 0!=a in R and a*x lies in S for x in E, then x lies in V and hence S.
It is finitely generated over the PID R, has rank two, and contains R*1.

The quotient S/R is a submodule of E/R, which is free since 1 is a basis
element of E. Thus S/R is a torsion-free rank-one module over the PID R,
and therefore free. Choose a lift m of a generator. Then S=R+Rm.

Replace m by m-A(p) to eliminate every leading term whose degree is
divisible by r, repeating until deg m is not divisible by r. This process
terminates: degree decreases each time, and m cannot end in R because its
class generates the nonzero quotient S/R. It does not change R+Rm.

By assumption some f in L0\R has f=A(p)+B(p)m with B!=0. The two
nonzero summands have distinct degree residues modulo r, so their leading
terms cannot cancel. Hence deg m<=deg f<=s-1. Since L is contained in S,
the conclusion follows. QED.

## Relation to triple-rank failure

Under the irreducible generic triple-cover hypothesis in torsion/39,
the evaluation-minor argument supplies dim_K span_K(L)<=2. Generic pair
separation and 1 in L0 rule out rank one: E intersect K=R, and rank one
would force all directions into R. Thus the hypotheses above follow from
that rank conclusion and pair separation.

This packet does not prove the generic triple-cover argument, any
nonordinary member-to-universal-space adapter, a filling-group formula,
or that all nonabelian curves satisfy these hypotheses. The repaired
lower-degree polynomial m need not itself preserve the original jets.

The polynomial map (u,v)->(u,A(u)+B(u)v) representing q_star remains
available. It is an automorphism only when B is a nonzero constant;
otherwise any use of its complement topology requires the actual
vertical-filling adapter and cannot preserve Keller sources by assertion.
