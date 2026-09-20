# Luna review: Astra quartic componentwise-residue control

2026-09-20. **INDEPENDENT-PASS-WITH-SCOPE.** The control is localized and
non-Keller before localization; it is not a JC2 counterexample.

## Replayed identities

For
\[
q=w^4+sw,\quad E=s+4w^3,\quad t=s+q^2,\quad
x=E^{-1},\quad y=-E^3w,
\]
one has
\[
w=-x^3y,\quad s=x^{-1}+4x^9y^3,\quad
q=-x^2y-3x^{12}y^4,\quad dx\wedge dy=dt\wedge dq,
\]
and \(f=w^3/E^3=-x^{12}y^3\).

On \(E=0\),
\[
T(w)=t|_E=-4w^3+9w^8,\qquad Q(w)=q|_E=-3w^4.
\]
Generically \(E\) has ramification index two; \(w=0\) is an exceptional
cusp/collision point. The discriminant factorization
\(27s^4+256q^3=E^2C\) is consistent.

Direct expansion gives
\[
r(w)=\operatorname{Res}(f\,dq)=-\frac1{12T'(w)},\qquad
r\,dt=-\frac1{12}dw.
\]
Consequently every polynomial \(a(t,q)\) gives a componentwise exact
differential \(a(T,Q)r\,dt\). Nevertheless
\[
\Lambda(f)
=-\frac1{12}\operatorname{Tr}_{\mathbf C(w)/\mathbf C(t)}
\frac{Q'(w)}{(T'(w))^2}
=-\frac{240t^3}{6912t^5+3125},
\]
and at \(a^5=1/6\), \(T(a)=-\frac52a^3\),
\[
\operatorname{Res}_{t=T(a)}(\Lambda(f)\,dt)
=\frac1{360a^3}=\frac{a^2}{60}\ne0.
\]
The \(w=0,t=0\) collision cancels in the aggregate.

The infinity checks pass: the two \(q\)-pole orders are three and one, with
\(v(f)=12,9\) against required bounds \(7,3\); generically
\(v_E(f)=-3=1-2e\).

## Exact scope and first gap

This falsifies the implication that componentwise polynomially weighted
residue exactness alone forces the aggregate residue to vanish. The control
has \(B_*=\mathbf C[x,x^{-1},y]\), \(t\) contains \(x^{-1}\), and the
pre-localization Jacobian is \(J(s,q)=E\), not constant. The first
unsupported whole-plane bridge is therefore
\[
\boxed{\text{localized componentwise exactness}
\Longrightarrow\text{vanishing for a genuine } \mathbf C[x,y]
\text{ polynomial Keller source}.}
\]
No source-global vanishing theorem or JC2 conclusion follows.
