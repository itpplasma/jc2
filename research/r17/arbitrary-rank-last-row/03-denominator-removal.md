# All-rank formal-root compression in a legal monic direction

Status: AUTHOR-PROOF, independent review required. This is an unrestricted-rank theorem for the monic original polynomial frame. It does **not** prove JC2: the surviving nonzero residue classes modulo the projection rank can still interact.

## 1. Setup

Make a legal linear source change for which

    P(x,y)=y^d+a_(d-1)(x)y^(d-1)+...+a_0(x),   d>=2,

is monic in y. A generic linear direction can do this with d=deg(P), but that change is not asserted to decrease any invariant.

There is a unique formal Laurent root

    S=P^(1/d)=y+s_0(x)+s_1(x)y^-1+s_2(x)y^-2+...

in `C[x]((y^-1))` with leading term y. Every coefficient belongs to `C[x]`: coefficient comparison in `S^d=P` solves recursively by division only by the nonzero complex integer d.

For m>=0 define the polynomial part

    Phi_m=(S^m)_+ in C[x,y].

It is monic of y-degree m. Thus `Phi_0,Phi_1,...` is a triangular `C[x]`-basis for the polynomial ring viewed by y-degree: every `Q in C[x,y]` has a unique finite expansion

    Q=sum_(m=0)^M a_m(x) Phi_m.                         (1)

This basis is attached to the SAME original P; no auxiliary algebraic extension replaces the source.

## 2. The universal commutator bound

Because `S^d=P`, formal differentiation gives

    J(P,S)=0,
    J(P,S^m)=0.                                       (2)

Write

    S^m=Phi_m+T_m,    T_m in y^-1 C[x][[y^-1]].

Then

    J(P,Phi_m)=-J(P,T_m).                             (3)

Since

    deg_y P_x <= d-1,   deg_y P_y=d-1,
    (T_m)_y=O(y^-2),    (T_m)_x=O(y^-1),

(3) gives the exact all-m bound

    deg_y J(P,Phi_m) <= d-2                          (4)

(with the zero polynomial allowed). This is the whole-rank replacement for tracking separately all high y-channels of a last row.

## 3. Every coefficient of an actual polynomial mate is scalar

Assume now

    J(P,Q)=kappa in C*.

Insert (1):

    J(P,Q)
      =sum_m a_m J(P,Phi_m)
       -P_y sum_m a_m'(x) Phi_m.                     (5)

Suppose some `a_m'` is nonzero and choose the largest such m. The unique highest y-term in (5) is

    -d a_m'(x) y^(d-1+m),                            (6)

because all lower derivative terms have smaller y-degree and every first sum term has degree at most d-2 by (4). Equation (6) cannot occur in the nonzero constant kappa. Descending in m gives

    a_m'(x)=0 for every m>=0.                         (7)

Therefore there is a unique polynomial with CONSTANT coefficients

    C(T)=sum_m c_m T^m in C[T]

such that

    Q=(C(S))_+.                                       (8)

This uses the actual global polynomiality of Q. The rational control

    P=y^2,  Q_rat=-x/(2y),  J(P,Q_rat)=1

is deliberately outside (1): it has no finite polynomial expansion in the `Phi_m` basis and therefore does not falsify (7)-(8).

Equation (8) is stronger than merely saying that one highest p-row has constant coefficients: it compresses every p-row simultaneously.

## 4. The exact negative-tail equation

Put

    W=C(S)-Q=(C(S))_-.

Since the formal first term is a function of S and hence of P,

    J(P,C(S))=0.

Thus the entire Keller equation is equivalent to the single formal identity

    J(P,W)=-kappa.                                    (9)

No finite truncation has replaced the original mate.

Now make the legal polynomial source shear that depresses P, so the coefficient of `y^(d-1)` is zero. Then

    S=y+O(y^-1)

and the inverse Laurent coordinate has the form

    y=Y(x,S)=S+sum_(j>=1) b_j(x) S^-j.                (10)

Because W has only negative y-powers, it also has only negative S-powers:

    W=sum_(j>=1) omega_j(x) S^-j.                     (11)

On a P-level, S is fixed. Since

    P_y=d S^(d-1) S_y=d S^(d-1)/Y_S,

(9) becomes the exact fixed-S equation

    partial_x W |_S = kappa Y_S/(d S^(d-1)).          (12)

Depression gives `Y_S=1+O(S^-2)`. Comparing the first S-negative coefficients yields, without any rank bound,

    omega_1',...,omega_(d-2)' = 0,
    omega_(d-1)' = kappa/d,
    omega_d' = 0.                                    (13)

In particular

    omega_(d-1)=kappa*x/d + constant.                 (14)

Formula (14) recovers x as a single coefficient of the whole formal tail. It is **not yet** a proof that this coefficient belongs to `C[P,Q]`; treating formal coefficient extraction as a polynomial target operation would be exactly the forbidden formal-to-polynomial shortcut.

### Why the S-coordinate is essential

The analogous claim for coefficients of `y^-j` is false. Take

    a=x+y^2,
    Q0=y+a,
    P0=a+Q0^2,

so `J(P0,Q0)=1`. After the constant depression `y_old=y-1/2`, P is monic quartic and depressed, and the transformed Q satisfies `Q=Phi_2-1/2`. For

    W=P^(1/2)-1/2-Q

the coefficient of `y^-3` has derivative `1/2`, not `1/4`; the missing contribution is the native `P_x W_y` term. Re-expanding in S gives exactly

    omega_1=-1/2,
    omega_2=1/8,
    omega_3=x/4+1/16,
    omega_4=0,

in agreement with (13). This is an exact polynomial automorphism control, not a rational falsifier.

## 5. Finite residue-channel compression of all p-rows

Group the constant polynomial C by exponents modulo d:

    C(T)=H_0(T^d)+sum_(r=1)^(d-1) T^r H_r(T^d),
    H_r in C[T].                                      (15)

Hence

    Q=H_0(P)+sum_(r=1)^(d-1) ( S^r H_r(P) )_+.        (16)

The `H_0(P)` channel is a legal target shear and may be removed. Thus, in this monic frame, **all arbitrary p-rows of an actual mate are encoded by only d-1 one-variable constant-coefficient channel polynomials** `H_1,...,H_(d-1)`.

This also identifies the literal highest p-row. If

    N=max_r deg H_r,

then monic division of Q by P has top coefficient

    R_N(x,y)=sum_(deg H_r=N) lc(H_r) Phi_r(x,y),       (17)

because `(P^N(S^r-Phi_r))_+` has y-degree at most `Nd-1` and therefore contributes only to lower P-rows. Every coefficient in (17) is a complex scalar. This is the arbitrary-rank version of the finite highest-row collapse.

If only r=0 occurs at the top, the legal subtraction of a scalar multiple of `P^N` lowers the p-degree exactly as in the cubic proof. The genuine unresolved case is therefore not an arbitrary polynomial highest row: it is the simultaneous presence of one or more of the finitely many nonzero residue channels `r=1,...,d-1`.

## 6. Relation to the terminal problem

This theorem supplies denominator removal and whole-row compression after a legal monic source change. It does **not** justify returning to a nonmonic minimal-y-degree chart, nor does it prove that `deg_y` itself is a terminating invariant. A generic monic direction may have rank equal to total degree and can raise a previously smaller projection rank.

Likewise (15)-(17) do not prove that only one nonzero residue channel survives, that the corresponding `Phi_r` is a source coordinate, or that a legal source automorphism lowers degree. Those statements would contain the missing divisibility/termination theorem.

The integrated U2 BP theorem can be invoked only if these residue channels are shown to give its literal one-unsaturated-row divisibility pattern. Equation (17) alone does not do that. The next attack is therefore to combine the finite channel package with either the whole-mate determinant of note 01 or the U2 all-power hypotheses, rather than return to arbitrary coefficient-by-coefficient rows.

## 7. Exact calibration

Experiment E5 was recorded before execution. A dedicated deterministic SymPy calibration passed 92 exact assertions:

- `d=2,...,6`, `m=0,...,7`: the native `J(P,Phi_m)` degree bound;
- composed polynomial automorphisms `P=x+(y+h(x))^d`, `Q=y+h(x)+P^k` for several d,k: constant Faber coefficients and exact `J=1`;
- the rank-4 tame control above: the false y-tail slope `1/2` and the corrected S-tail slope `1/4`;
- the first four corrected S-tail coefficients separately.

The proof is (2)-(17); finite tests are calibration only. The unrestricted terminal verdict remains OPEN.
