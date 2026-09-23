-- Independent Macaulay2 replay of bn1 Prop D (degree and places at infinity of V(H)).
-- Written by the bn3 reviewer; does not reuse bn1 check.py / check.gp.
-- Data: normalized pair (P^,Q^) = (P, Q - A(P)) with prescribed top forms,
-- F|L0 = (u^2, u^3+eta u), and J(P,Q)|_{f=0} = kappa imposed (so N(ii) holds);
-- full Keller is NOT imposed (not needed for D1, D2, D3 r<4G).
setRandomSeed 20260923;
R = QQ[f,u,w];
rq = () -> (random(QQ) + 1/7);
rp = k -> sum flatten for i from 0 to k list for j from 0 to k-i list rq()*f^i*u^j;
form = k -> sum for i from 0 to k list rq()*f^i*u^(k-i);
eta = 3/5; kap = 2/3;
report = (name, P, Q, S, expDeg) -> (
    g := Q^2 - P*(P+eta)^2;
    assert(g % f == 0);
    H := g // f;
    dH := first degree H;
    Ht := part(dH, H);
    H0 := sub(H, {f=>0});
    J0 := sub(diff(f,P)*diff(u,Q) - diff(u,P)*diff(f,Q), {f=>0});
    Hh := homogenize(H, w);
    hw := sub(Hh, {f=>0, u=>1});
    ordw := min apply(terms hw, t -> first degree t);
    radOK := radical ideal Ht == radical ideal S;
    pinf := sub(Ht, {f=>0, u=>1}) == 0;
    print(name | ": deg H=" | toString dH | " expected " | toString expDeg
      | " | J|L0=" | toString J0 | " | H(0,u)=-kap(u^2+eta): " | toString(H0 == -kap*(u^2+eta))
      | " | V(H_top)=V(S): " | toString radOK | " | p_inf on closure: " | toString pinf
      | " | I(p_inf)=" | toString ordw | " vs degH-2=" | toString(dH-2));
    );
-- J|L0 = kappa: P_f(0,u)=p(u) with p(0)=kap/eta, Q_f(0,u)=(p*Qu0 - kap)/(2u)
mk = (G, S, al, be, Aq, degA) -> (
    p := kap/eta + u*sum for j from 0 to 1 list rq()*u^j;  -- deg p<=2 so f*p has degree <2G
    Qu0 := 3*u^2 + eta + diff(u, sub(Aq, {u=>u^2})) ;
    q := (p*Qu0 - kap) // u;  q = q/2;
    assert((p*Qu0 - kap) % u == 0);
    P := al*S^2 + f*p + f^2*rp(2*G-3) + u^2;
    Q := be*S^3 + f*q + f^2*rp(3*G-3) + u^3 + eta*u + sub(Aq, {u=>u^2});
    Qh := Q - sub(Aq, {u=>P});
    (P, Qh));
-- D1: deg A = 2
for G in {2,3} do (
    S := f*form(G-1);
    Aq := (2/3)*u^2 + (5/4)*u - 1/3;   -- A(x) with x written as u
    (P,Qh) := mk(G, S, 5/2, 7/3, Aq, 2);
    assert(first degree P == 2*G and part(2*G,P) == (5/2)*S^2 and first degree Qh == 4*G);
 g1 := Qh^2 - P*(P+eta)^2; print("  D1 top form (fH)_top == a2^2 al^4 S^8: " | toString(part(8*G,g1) == (2/3)^2*(5/2)^4*S^8));
    report("D1 G=" | toString G, P, Qh, S, 8*G-1));
-- D2: deg A <= 1, c0 != 1
for G in {2,3} do (
    S := f*form(G-1);
    Aq := (4/5)*u + 2;
    (P,Qh) := mk(G, S, 5/2, 7/3, Aq, 1);
    assert(first degree P == 2*G and part(2*G,P) == (5/2)*S^2 and part(3*G,Qh) == (7/3)*S^3);
    g1 := Qh^2 - P*(P+eta)^2; print("  D2 top form (fH)_top == (be^2-al^3) S^6: " | toString(part(6*G,g1) == ((7/3)^2-(5/2)^3)*S^6));
    report("D2 G=" | toString G, P, Qh, S, 6*G-1));
-- D3, r<4G (G=4): P=S^2+p1, Q=S^3+(3/2)S p1+q1, deg p1,q1<=3, f^2|S
G = 4; S = f^2*form(2);
p1 = u^2 + (kap/eta)*f + f^2*(rq() + rq()*f + rq()*u);
q1 = u^3 + eta*u + (3*kap/(2*eta))*f*u + f^2*(rq() + rq()*f + rq()*u);
P = S^2 + p1; Q = S^3 + (3/2)*S*p1 + q1;
print("D3 G=4 r=" | toString first degree(P^3 - Q^2) | " (expect <16)");
print("  D3 top form (fH)_top == -2 eta S^4 and deg fH=16: " | toString(part(16, Q^2-P*(P+eta)^2) == -2*eta*S^4 and first degree(Q^2-P*(P+eta)^2)==16));
report("D3 r<4G G=4", P, Q, S, 4*G-1);
-- Control: D3 with r>4G WITHOUT Keller: q1 of degree G+1 random. Prop D(b) needs J=kappa
-- (via r>G+2 => J(P_top,R_top)=0); here V(H_top) should differ from V(S).
q2 = q1 + f^2*form(G-1);  -- degree G+1, keeps J|L0
P = S^2 + p1; Q = S^3 + (3/2)*S*p1 + q2;
r2 = first degree(P^3 - Q^2);
print("CONTROL non-Keller D3 r=" | toString r2);
report("CONTROL D3 r>4G non-Keller", P, Q, S, r2-1);
