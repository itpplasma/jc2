# Exact full initial field does not bound generic degree

Author evidence; labeled NON-KELLER control, not an actual-source exclusion. Before: a tempting bridge identifies h=1 and the full embedded initial field with an upper bound mu<=p-q. After: the bridge fails for whole-plane polynomial maps even with an exact complete initial ring; the actual constant-J and all-Phi source constraints remain available and untested by this control.

Base a85f42fba21617d29fa86724766b9cb65f26665a; full tracked git diff --binary HEAD SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855. Read actual q1 adapter SHA256 6871ef5fea46377cbabae41584bbb486aa369f3d6b04d365cadd42db4c17e2e4 and q1 full key-algebra author SHA256 e533670769ed076c573a493fff9342b4d0c271b11b2d52dd26244ce399009947 only to identify the precise upper-bound question. Their source conclusions are not premises of this non-Keller control.

For ANY integers b>=2 and 2<=n<=2b, set

    M=x^(b+1)y^b, P=M+x^n, Q=xy,
    R=C[P,Q], K=C(P,Q), L=C(x,y).

The degree of M is 2b+1>n, so in(P)=M and in(Q)=xy. For any nonnegative i,j, in(P^i Q^j)=M^i(xy)^j. Their exponent vectors are all distinct because the integer exponent matrix has determinant (b+1)*1-b*1=1. Therefore every finite polynomial expansion in P,Q has distinct leading monomials among its terms, and no maximal-degree cancellation can occur. This proves the COMPLETE embedded initial ring, not merely an inclusion:

    gr R=C[M,xy].

In particular with t=xy,

    M/t^b=x, t/x=y,
    Frac(gr R)=C(M,t)=C(x,y)=L.

This has exactly the initial-field shape C(M^h,xy) with h=1, p=b+1,q=b, p-q=1, both q>=2. It does not have the literal all-Phi Keller source coefficients or degree corners.

Nevertheless mu=[L:K]=n. Indeed L=C(x,t), and P=x^n+t^b x. Over C(t), the polynomial x^n+t^b x has degree n, hence the rational function field extension C(t)(x)/C(t)(P) has degree n. One independent proof is that X^n+t^b X-P is irreducible in C(t,P)[X]: in C(t)[X,P] it is degree one in the independent variable P with constant unit coefficient; quotienting by it gives the domain C(t)[X]. Its primitiveness and monicity permit Gauss transfer to C(t,P). Thus Q=t and the claimed field degree follows without numerical cases.

The source Jacobian is

    J(P,Q)=M+n x^n,

nonconstant. This is the exact missing Keller row, so the example is not a counterexample to any theorem retaining actual constant-J/all-Phi hypotheses. As b grows one may take n=2b, giving arbitrarily large mu while h=1 and p-q=1 stay fixed.

For the ordinary infinity valuation, leading fractions already recover x=M/t^b and y=t/x at the INITIAL level. Hence the restricted value group is the full group and its residue field is the full C(x/y); e0=f0=1. The other extensions account for generic degree n. In the equation x^n+t^b x-P=0, the Newton polygon has points (0,-(2b+1)),(1,-2b),(n,0): the distinguished original infinity root has value -1, and the remaining segment has n-1 roots with value -2b/(n-1), requiring other valuations. No upper bound on their contribution follows from exactness of the distinguished initial field.

The exact global missing producer remains a statement excluding/bounding ALL other extensions for the actual same source or a legal terminating source reduction. The full initial ring and h=1 alone do not provide that producer. Replacing the actual source by this control would be invalid; this control only falsifies the proposed weakened inference.
