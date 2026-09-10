# Weighted finite-algebra descent

Author derivation, independent review pending. This is the standard filtered-algebra form of the pole-descent criterion, not a novelty claim or an unrestricted JC2 proof.

Let k be a field, A a commutative k-algebra, and z_1,...,z_s variables with positive integer weights. Suppose f_l is in A[z], of weighted degree d_l, with highest weighted part G_l in k[z]. Assume k[z]/(G_l) is finite-dimensional over k. Then B=A[z]/(f_l) is a finite A-module.

Indeed choose finitely many homogeneous monomial representatives spanning k[z]/(G_l). For any weighted-homogeneous polynomial, a homogeneous expression modulo (G_l) writes it as a k-linear combination of these representatives plus sum H_l G_l, with each H_l homogeneous of complementary weight. In B, replace each G_l by G_l-f_l, which has strictly smaller weighted degree. Induction on nonnegative weighted degree expresses every monomial as an A-linear combination of the fixed representatives. Positivity of the weights ensures termination and finite-dimensional weight spaces. This proof uses no division by elements of A; it also applies when A is nonreduced.

Consequently, if A is an integrally closed domain and rational elements z_i in Frac(A) satisfy the f_l, then z_i belong to A: evaluation makes them images of elements of a finite A-algebra, hence integral over A, and integral closedness gives the conclusion. More generally evaluation into an algebraic extension lands in the integral closure of A in that extension.

For algebraically closed k, the finite-dimensional premise is equivalent to the weighted-homogeneous G_l having no nonzero common zero (the zero set may be empty if a nonzero constant relation is present). Explicit powers z_i^N in (G_l) give a directly checkable sufficient condition over any field. This recovers the rational-in-x pole lemma by taking A=C[x], but identifies a fixed finite algebra rather than inspecting poles one at a time.

Application boundary: this theorem constructs finiteness only AFTER the highest compatibility ideal is proved zero-dimensional. It does not establish that hypothesis for arbitrary Keller normalization systems. Nor does regularity alone prove that the remaining polynomial differential equations admit no noninvertible solutions. Those are still independent producer obligations.
