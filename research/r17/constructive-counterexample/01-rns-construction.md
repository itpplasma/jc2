# RNS construction: four coupled resonance chains cannot close

17 September 2026. **AUTHOR-PROOF; independent review pending.** This is a structured all-parameter obstruction, not universal RNS exclusion. No dense coefficient box or classically excluded degree search is used.

## 1. Exact support and the forced seed

The pinned U5 reduction uses the CLOSED rectangles [0,ru] x [0,rv] and [0,su] x [0,sv], each with only its northeast corner removed for U,V. In particular axis and edge coefficients must not be discarded.

For H=x^u*y^v, the Hamiltonian contribution in RNS has both x- and y-exponents positive because ru,rv>=2. Consequently

    U_10*V_01-U_01*V_10=kappa != 0.

More strongly the complete x=0 row is

    U_x(0,y)*d_y V(0,y)-d_y U(0,y)*V_x(0,y)=kappa,

and there is the analogous y=0 row. Thus a construction begins with two independent linear columns; arbitrary pure-axis coefficients are also constrained by these identities. No affine source normalization that destroys the rectangle is assumed.

## 2. Structured construction theorem

Let a,b be positive unequal integers and K=x^a*y^b. Let all eight named one-variable functions below be polynomials, with no degree bounds:

    P=f(K)+x*A(K)+y*B(K)+xy*C(K),
    Q=g(K)+x*D(K)+y*E(K)+xy*L(K).

If J(P,Q) is a nonzero constant, then P,Q are AFFINE polynomials in x,y.

In particular there is no RNS solution supported on these four coupled chains, regardless of the lengths of the resonant tails, the nonzero top coefficients, or r,s. The additional xy chain is retained rather than silently truncating at a triangular linear seed.

## 3. Extreme grades force constant directions

Grade monomials by lambda(i,j)=a*j-b*i. The four chains have grades 0,-b,a,a-b. A Jacobian subtracts a-b from the sum of the input grades.

The lowest and highest possible grades are -(a+b),a+b. Each is unique among nonzero bracket contributions. Their exact coefficients are

    J(x*A(K),x*D(K)) = b*K*x/y * (A*D'-A'*D),
    J(y*B(K),y*E(K)) = a*K*y/x * (B'*E-B*E').

These displayed Laurent expressions are literal polynomials after K=x^a*y^b is substituted. Hence both Wronskians vanish. In characteristic zero each nonzero column (A,D), respectively (B,E), has a constant projective direction. The zero-entry cases are allowed.

At the origin the two columns are independent because J(0,0)!=0: a+b>=3, so f(K),g(K) have no nonconstant linear terms, and xy terms also do not enter the linear determinant. A CONSTANT invertible target matrix therefore transforms the pair into

    P=f(K)+x*A(K)+xy*C(K),
    Q=g(K)+y*B(K)+xy*D(K),

with A(0)*B(0)!=0. This transformation does not divide by a polynomial function or assert that K is a coordinate.

## 4. Solve the next two grades exactly

The grades -b and a are unique in this transformed system when a!=b. Their coefficients are

    J(x*A,xy*D)=x*[A*D+b*K*A*D'+(a-b)*K*A'*D],
    J(xy*C,y*B)=y*[C*B+(b-a)*K*C*B'+a*K*C'*B].

If D is nonzero and its lowest K-power is m>=0, the first bracket's lowest coefficient is

    (1+b*m)*A(0)*[K^m]D,

which cannot vanish. Thus D=0. The second bracket similarly forces C=0, since its lowest coefficient is

    (1+a*m)*B(0)*[K^m]C.

This argument explicitly handles vanishing initial coefficients by selecting the first nonzero coefficient. Extending either chain by further rows cannot repair its lowest coefficient.

Now P=f(K)+x*A(K), Q=g(K)+y*B(K). The distinct grades -a and b force g'=0 and f'=0, respectively, since A,B are nonzero. The complete remaining Jacobian is

    A*B+K*(a*A'*B+b*A*B').

For m=deg(A), n=deg(B), its top coefficient is (1+a*m+b*n)*lc(A)*lc(B), which is nonzero. Constancy therefore forces m=n=0. This proves the theorem, including every resonant polynomial tail and every zero-coefficient stratum in its stated support.

## 5. Falsification and exact boundary

This is NOT an argument that every RNS support consists of these four chains. The next transverse support row is a genuine escape from the affine conclusion: P=x, Q=y+x^2 has Jacobian one and is nonaffine. This control is an automorphism, not an RNS counterexample, but it forbids promoting the four-chain theorem to arbitrary supports.

General RNS permits many additional transverse grades, whose brackets can meet these formerly unique grades. No argument in this note eliminates all of them. The complete rectangular residual remains OPEN. The useful handoff is the all-length coefficient obstruction above, not a claim that sparse construction failure proves JC2.

## Verification

The standalone checker derives the five chain-Jacobian identities from independent formal chain-rule derivatives and checks the next-row automorphism control. The universal arguments are the grade uniqueness and lowest/highest coefficient proofs, not a finite range of a,b or coefficient degrees. No external degree restriction is required or invoked by this all-parameter result.
