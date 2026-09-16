# Polynomial Hamiltonian primitives descend under dominant polynomial composition

Date: 2026-09-16. Status: proof supplied; independent review pending. This is an application of the pole-rigidity theorem and the elementary trace argument for algebraic differential extensions. No historical priority or terminal JC2 closure is claimed.

## Statement

Let A=C[x,y], let P in A be a polynomial submersion, and put D=J(P,-). Let T=(T_1,T_2):A^2 -> A^2 be a dominant polynomial map. Suppose P'=P(T_1,T_2) is also a polynomial submersion. Write j=J(T_1,T_2), which is a nonzero polynomial by dominance in characteristic zero.

For g in A and S in C[s,t], assume

    J(P',S)=j*g(T_1,T_2).                                      (C1)

Then there exists R in A with

    S=R(T_1,T_2),  J(P,R)=g.                                   (C2)

In particular no new polynomial primitive of a pulled-back polynomial time equation is created by such a substitution. The entire primitive S descends, not merely its derivative.

For a Keller map T, j=kappa!=0, the submersion hypothesis on P' is automatic. There is then an injective C[P]-module map

    A/D(A) -> C[s,t]/J(P',C[s,t]),   [g] -> [kappa*g(T)].         (C3)

The variable P acts on the target by P'. Thus an existing nonzero Hamiltonian cokernel obstruction cannot be removed by Keller polynomial precomposition. This is not a proof that an arbitrary Keller map is an automorphism.

## Proof

Identify K=C(x,y) with C(T_1,T_2) inside L=C(s,t). The extension L/K is finite and separable. The rational derivation

    delta=j^-1 J(P',-)

on L restricts to D on K by the polynomial chain rule. The constant field of delta is C(P'), since P' is a polynomial submersion; the complete argument is given in 03-torsion-classification.md. Under our identification this constant field is C(P), already contained in K.

Derivations commute with normalized field trace in a finite separable extension. Explicitly, extend delta uniquely to a normal closure; uniqueness implies that it commutes with every K-embedding of L, and summing the embeddings proves the trace identity. If N=[L:K], put

    R=(1/N) Tr_(L/K)(S).

Equation C1 gives delta(S)=g and hence D(R)=g. Also delta(S-R)=0, so S-R belongs to C(P), a subfield of K. Taking trace and using the definition of R gives N(S-R)=0. Characteristic zero implies S=R in L.

We have therefore obtained a RATIONAL R with DR=g polynomial and R o T=S polynomial. Pole rigidity on the original plane says that if R=a/b is reduced then a,b generate the unit ideal. Here is the needed reason: each polar divisor is a component of a smooth P-fibre, and p^m R has nonzero constant restriction to that component, forcing a to be nonvanishing everywhere there. Different polar fibre components are disjoint. Hence V(a,b) is empty and ca+db=1 for polynomial c,d.

Substitute T into the Bezout identity and use a(T)=S*b(T). It follows that b(T)(c(T)S+d(T))=1. Thus b(T) is a nonzero constant. Dominance makes substitution injective, so b was constant. This proves R polynomial and C2.

Finally the chain rule defines C3 on cokernels, and C1-C2 prove its injectivity. QED.

## Hypothesis audit and exact negative control

The hypothesis that P' is a submersion is essential for descent of the entire primitive. Take P=x, T=(s^2,t), P'=s^2 and S=s. Then J(P',S)=0=j*0, but s is not in C[s^2,t]. The extra algebraic constant s in ker(delta) makes the trace step fail. This is not a counterexample to C1-C2 because P' is not a submersion.

A positive calibration is P=x, T=(s,t^2), P'=s, j=2t, g=y. The polynomial S=t^4/2 satisfies J(P',S)=2t^3=j*g(T), and descends exactly as R=y^2/2. T need not itself be etale for the theorem.

## Scope in the current problem

Applying C3 to a known obstructed polynomial first component cannot turn it into a Keller first component through polynomial Keller composition. The theorem also distinguishes the original-plane no-clearing argument from the Danielewski situation: a dominant map to a nonfactorial surface can omit a polar divisor, so its corresponding no-clearing hypothesis must be checked and must not be imported from A^2.

For an arbitrary existing Keller pair the polynomial primitive is already present. Neither C2 nor C3 excludes ramification at missing points of the generic fibre; no argument replacing that missing step is asserted here.
