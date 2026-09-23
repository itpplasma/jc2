# pi_1(E), E = S^3 minus L_inf of D={x^2=y^3} u {y^2=x^3}; P_1 = V_x \ K_1, P_2 = V_y \ K_2.
# P_1: mapping torus of 3-punctured y-disk under rotation 4pi/3: t^-1 a_k t = a_{k+1}.
# T: l_y = a2 a1 a0 (V_x meridian), l_x = a0^-1 a1^-1 t (theta-loop). K_1: m1=a0, h1=t^3.
# P_2 by the swap x<->y: u^-1 b_k u = b_{k+1}; l_x = b2 b1 b0, l_y = b0^-1 b1^-1 u. K_2: m2=b0, h2=u^3.
F := FreeGroup("a0","a1","a2","t","b0","b1","b2","u");
a0:=F.1;; a1:=F.2;; a2:=F.3;; t:=F.4;; b0:=F.5;; b1:=F.6;; b2:=F.7;; u:=F.8;;
rels := [ t^-1*a0*t/a1, t^-1*a1*t/a2, t^-1*a2*t/a0,
          u^-1*b0*u/b1, u^-1*b1*u/b2, u^-1*b2*u/b0,
          (a0^-1*a1^-1*t)/(b2*b1*b0),      # l_x
          (a2*a1*a0)/(b0^-1*b1^-1*u) ];    # l_y
G := F/rels;;
m1:=G.1;; h1:=G.4^3;; m2:=G.5;; h2:=G.8^3;;
sig1 := h1^-1*m1^4;; sig2 := h2^-1*m2^4;;   # cap: F_* lambda = -h + (r+s-1) mu, r+s-1=4
