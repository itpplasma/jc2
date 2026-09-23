\\ Oracle B (PARI/gp): independent re-derivation of the source-S3 cap
\\ exhaustion for special (4,10), I=1, level j (odd), index e.
\\ Different formulation from oracle_a.py: integer Euler equation
\\ 4b+2(t-1)+v=G-k, companions as (L,D) pairs tested for a divisor n,
\\ slope via matsolve and the order of alpha modulo L, and a recursive
\\ partition of the totals. Also: gap counts of <4,10,20-j>.

\\ admissible companion (L,D): exists n | gcd(L,D), q=L/n, r=(D-L)/n,
\\ 7r-3q in {10,5,2,-3}, ordinary (r=0) needs gcd(D,10)=1.
\\ slopeq = 0: no slope condition; else the forced q.
compok(L, D, slopeq) = {
  if(D < L, return(0));
  fordiv(gcd(L, D), n,
    my(q = L/n, r = (D-L)/n, E = 7*r - 3*q);
    if(slopeq && q != slopeq, next);
    if(E==10 || E==5 || E==2 || E==-3,
      if(r > 0 || gcd(D, 10) == 1, return(1))));
  0};

\\ count ordered-nondecreasing lists of t pairs (L_i,D_i) with sums SL,SD
cnt(t, SL, SD, Lmin, j, N1, alph) = {
  my(c = 0);
  if(t == 0, return(SL == 0 && SD == 0));
  for(L = Lmin, SL,
    my(sq = if(N1, L / (L / gcd(L, alph)), 0));
    for(D = L, SD,
      if(compok(L, D, sq), c += cnt(t-1, SL-L, SD-D, L, j, N1, alph))));
  c};

surv(j, e) = {
  my(a = 20-j, cinf = 2*1*4 + 1*(a-1), B = 2*a - cinf, G, N, A, alph, tot = 0, M, sol);
  G = if(B == 0, e, gcd(e, B)); N = e/G; A = B/G;
  \\ h0=(10,1) in the basis d=((a+1)/2,1), hC=(a,2)
  M = [(a+1)/2, a; 1, 2]; sol = matsolve(M, [10; 1]); alph = sol[1,1];
  if(sol[2,1] != -(j-1)/2 || alph != j, error("slope formula"));
  for(k = 0, G, for(t = 1, G+1, for(v = 0, 1,
    \\ homology: b=0; at most one order-2 cone; none if |A| even >=2 or B=0
    if(v == 1 && (B == 0 || (abs(A) >= 2 && abs(A) % 2 == 0)), next);
    if(2*(t-1) + v != G - k, next);
    tot += cnt(t, N*(G+k), 2*e, 1, j, N == 1, alph))));
  [B, G, N, A, tot]};

insg(g, x) = {my(S = vector(x+1)); S[1] = 1;
  for(z = 1, x, foreach(g, y, if(z >= y && S[z-y+1], S[z+1] = 1))); S[x+1]};

gaps(g) = {my(S = vector(60), c = 0); S[1] = 1; \\ S[x+1]: x in semigroup
  for(x = 1, 59, foreach(g, y, if(x >= y && S[x-y+1], S[x+1] = 1)));
  for(x = 1, 59, if(!S[x+1], c++)); c};

{
  my(bad = 0, r);
  for(jj = 0, 4, my(j = 9 + 2*jj);
    for(e = 5, 6, r = surv(j, e);
      print("j=", j, " e=", e, " [B,G,N,A,survivors]=", r);
      if(r[5] != 0, bad = 1)));
  print("controls: j5e5 ", surv(5,5), " j5e6 ", surv(5,6), " j7e5 ", surv(7,5),
        " j7e6 ", surv(7,6), " j5e8 ", surv(5,8), " j1e9 ", surv(1,9));
  for(jj = 0, 9, my(j = 1 + 2*jj);
    print("j=", j, " gaps<4,10,", 20-j, ">=", gaps([4,10,20-j]),
          " (27-j)/2=", (27-j)/2, "  2(20-j) in <4,10>: ", insg([4,10], 2*(20-j))));
  print(if(bad, "STATUS FAIL", "STATUS PASS"));
}
quit;
