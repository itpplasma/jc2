#!/bin/bash
b2=$1; b1=$2; b0=$3; e2=$4; e1=$5; e0=$6
cat > trial.sing << SEOF
int p = 32003;
ring R = p, (a2,a1,a0,h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,s), dp;
number b2 = $b2; number b1 = $b1; number b0 = $b0;
number e2 = $e2; number e1 = $e1; number e0 = $e0;
poly E = s^3 + e2*s^2 + e1*s + e0;
poly Bp = E^3 + b2*E^2 + b1*E + b0;
poly X = s + Bp;
poly H = s^13 + h12*s^12 + h11*s^11 + h10*s^10 + h9*s^9 + h8*s^8 + h7*s^7 + h6*s^6 + h5*s^5 + h4*s^4 + h3*s^3 + h2*s^2 + h1*s + h0;
poly F = X^3 + a2*X^2 + a1*X + a0 + E - s*H^2;
matrix C = coeffs(F, s);
int n = nrows(C);
ideal I;
int i;
for (i=1; i<=n; i=i+1) { I = I, C[i,1]; }
I = simplify(I,2);
ideal G = std(I);
if (size(G)==1 and G[1]==1) { print("UNIT IDEAL"); } else { print("NONTRIVIAL dim="+string(dim(G))); }
exit;
SEOF
timeout 100 Singular -q trial.sing 2>&1 | tail -5
