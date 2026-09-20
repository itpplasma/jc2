# K-theory profile of the target-slice defect

20 September 2026. **INDEPENDENT-PASS WITH SCOPE.** This is a corrected
refinement of the target-slice defect. It does not prove beta-zero or JC2.

Let \(R=A/(h)\) and \(\bar M_h=\bar B/h\bar B\). Finite flatness of the
normalizer gives, for every \(h\),

\[
[\bar M_h]=N[R]\quad\text{in }K_0(R), \tag{K1}
\]

and \(\bar M_h\) is locally free of rank \(N\) over \(R\). For a reduced
generic divisor \(D=(h)\), suppose the retained and missing primary
normalization modules have been pushed forward to \(R\), and that the
normalization/conductor maps supply an exact sequence

\[
0\longrightarrow C_h\longrightarrow R_h\oplus M_h
\longrightarrow\bar M_h\longrightarrow0. \tag{K2}
\]

Here \(M_h\) includes missing ramification thickness and \(C_h\) is the
coherent conductor correction. Then

\[
[M_h]=N[R]-[R_h]+[C_h]\quad\text{in }K_0(R). \tag{K3}
\]

For a zero-dimensional coprime slice \(d\), when \(R_h/dR_h\) is the
retained source quotient, the intrinsic defect satisfies

\[
\beta_h(d)=\length_R(M_h/dM_h)-\length_R(C_h/dC_h). \tag{K4}
\]

If \(D\) is smooth after normalization and all codimension-one branches over
its generic point are included, the missing module has generic rank

\[
r_{\mathrm{miss}}=\sum_{q\ {\rm missing\ over}\ \eta_D}e(q/D)f(q/D).
\tag{K5}
\]

For a parameter family of slices, this gives

\[
\length_R(M_h/dM_h)
=r_{\mathrm{miss}}\,\length_R(R/dR)+O(1), \tag{K6}
\]

where the bounded term contains torsion and conductor support. It is not a
fixed-slice equality and does not apply unchanged to singular, nonreduced,
or unnormalized \(D\).

## Controls and first failure

The intrinsic local-length formula of note 170 remains unconditional. The
K-theory decomposition requires the explicit exact sequence (K2); it is not
automatic from naming retained and missing primary branches. Localized
Jacobian-one controls have positive defects, HK needs a genuinely transverse
slice, and non-Keller maps can have infinite source quotients. Nodes, cusps,
branch switches, conductor points and infinity require the indicated
normalization corrections; automorphisms have no missing module.

The first unsupported bridge is

\[
\boxed{
B=\mathbf C[x,y],\ B^\times=\mathbf C^\times,\ J=1
\Longrightarrow
[R_h]-[C_h]=N[R]\Longrightarrow\beta_h(d)=0.
}
\]

No source-plane determinant or primitive-volume argument proves this. The
surviving result is the conditional K-theory profile (K1)--(K6), not a
terminal contradiction.
