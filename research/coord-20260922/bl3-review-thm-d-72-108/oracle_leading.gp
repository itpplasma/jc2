\\ Independent oracle (PARI/gp, symbolic) for Thm D, bl2-r8c-72-108-leading-form.
\\ P = sum_{j=0..18} b_j(f) lam^j, lam = f^3 u + f^-2 beta(f), b_j = sum_{i=-3..2} c[j,i] f^i,
\\ \\ Polynomial form: f^2 lam = Lp := f^5 u + beta, so P*f^37 = sum_j (f*b_j)(f) f^(36-2j) Lp^j.
\\ B4,B3 symbolic; B0,B1,B2 fixed nonzero rationals (they only enter strictly below the tested region).
beta = 7/3 - 2/5*f + 3/2*f^2 + B3*f^3 + B4*f^4;
Lp = f^5*u + beta;
bj(j) = sum(i=-1,2, eval(Str("c",j,"_",i+3))*f^(i+1));   \\ f*b_j, c<j>_<i+3>
PP = sum(j=16,18, bj(j)*f^(36-2*j)*Lp^j);                \\ = P*f^37
\\ collect coefficients by (k,i)
coef(k,i) = polcoef(polcoef(PP, k, u), i+37, f);
\\ (A) weights 74,73: exactly one monomial each, coefficient a single symbol
w74 = []; w73 = []; w72 = [];
for(k=0,18, for(i=-37,60, my(c=coef(k,i)); if(c!=0, if(i+k==74, w74=concat(w74,[[k,i,c]])); if(i+k==73, w73=concat(w73,[[k,i,c]])); if(i+k>74, error("weight>74")))));
print("A: weight74 terms ", w74);
print("A: weight73 terms ", w73);
\\ impose deg P = 72: c18_{i=2}=c18_5=0, c18_{i=1}=c18_4=0
PP2 = subst(subst(PP, c18_5, 0), c18_4, 0);
coef2(k,i) = polcoef(polcoef(PP2, k, u), i+37, f);
for(k=0,18, for(i=-37,60, my(c=coef2(k,i)); if(c!=0 && i+k>72, error("weight>72 after kill")); if(c!=0 && i+k==72, w72=concat(w72,[[k,i,c]]))));
print("B: weight72 terms after deg P=72: ", w72);
\\ (C) (-1,1)-degree: max of i-k over support; and the line i-k=36
mx = -1000; line = [];
for(k=0,18, for(i=-37,60, my(c=coef2(k,i)); if(c!=0, mx=max(mx,i-k); if(i-k==36, line=concat(line,[[k,c]])))));
print("C: max v_{-1,1} = ", mx);
ok=1; for(t=1,#line, my(k=line[t][1], c=line[t][2]); my(pred = if(k<=17, binomial(17,k)*c17_5*B4^(17-k), 0) + binomial(18,k)*c18_3*B4^(18-k)); if(c!=pred, ok=0; print("C: mismatch k=",k)));
print("C: line coefficients = C(17,k) c17_top B4^(17-k) + C(18,k) b B4^(18-k): ", if(ok,"MATCH","FAIL"), " (#terms ", #line, ")");
\\ (D) Succ window <=> line monomial: all k<18 vanish. Solve: k=0 and k=1 equations with b!=0
e0 = polcoef(polcoef(PP2,0,u),36+37,f); e1 = polcoef(polcoef(PP2,1,u),37+37,f);
print("D: k=0 coeff ", factor(e0));
print("D: k=1 coeff ", factor(e1));
print("D: B4!=0 and e0=0 (c17_top=-b*B4) gives e1 = ", factor(subst(e1, c17_5, -c18_3*B4)), "  (nonzero as b=c18_3!=0)");
\\ with B4=0: remaining line terms
PP3 = subst(PP2, B4, 0); l3 = [];
for(k=0,18, my(c=polcoef(polcoef(PP3,k,u),36+k+37,f)); if(c!=0, l3=concat(l3,[[k,c]])));
print("D: line terms when B4=0: ", l3);
\\ (E) u-leading column of P: [u^18]P = c18(f)*f^54, degree 54 in f
A = polcoef(PP2, 18, u); print("E: [u^18]P * f^37 = ", A, "  deg_f=", poldegree(A,f)-37);

\\ (F) Jacobian lemma: homogeneous G of degree 108 with J(x^18 y^54, G)=0 is c*x^27 y^81
G = sum(a=0,108, eval(Str("g",a))*x^a*y^(108-a));
J = deriv(x^18*y^54,x)*deriv(G,y) - deriv(x^18*y^54,y)*deriv(G,x);
sol = []; for(a=0,108, if(polcoef(polcoef(J,a+17,x),108-a+53,y)!=0, sol=concat(sol,[a])));
print("F: coefficients g_a forced to 0: ", #sol, " of 109; free a = ", setminus(vector(109,t,t-1), sol));
\\ (G) controls. Morrow-shaped: g=u^9 f^27+f^18+u, P=g^2, Q=g^3 (frame x=u,y=f)
g = u^9*f^27 + f^18 + u; Pm = g^2; Qm = g^3;
print("G1 Morrow: J=", deriv(Pm,f)*deriv(Qm,u)-deriv(Pm,u)*deriv(Qm,f), "  top f-exp of [u^18]P=", poldegree(polcoef(Pm,18,u),f), " deg=", poldegree(subst(subst(Pm,u,t*u),f,t*f),t));
lm = 7/3; P0 = u^2; Q0 = u^3 + lm*f/u;
print("G2 CxC*: J=", deriv(P0,f)*deriv(Q0,u)-deriv(P0,u)*deriv(Q0,f), "  en10(P0)=(2,0), v_{1,-1}=2>0 (Def 4.3 last clause fails); Q0 in L(1) not L");
