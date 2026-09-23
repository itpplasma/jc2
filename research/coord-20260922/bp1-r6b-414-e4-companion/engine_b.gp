\\ Engine B (PARI/gp) for actual (4,14), I=1 residual cells.
\\ Independent formulation of engine_a.py:
\\  - companion via ORBIFOLD Euler form with cone indicators e2,e7:
\\      1 - e2/2 - 6*e7/7 = (q+r)*(2-7)/14 + r   (rationals, no 9r=5q+E)
\\  - companions as (L,D) pairs, n | gcd(L,D); ordinary (D==L) needs D odd
\\  - cap: genus b in 0..2 and v in 0..3 scanned, then S3 homology filter
\\    (b=0, v<=1, v=0 when |A| even) applied as a separate test
\\  - lattice: explicit enumeration of index-L sublattices (HNF) with
\\    membership by matsolve; hC=(a,2), h0=(14,1) in basis (m0,l0);
\\    require ord(hC)=N and ord(h0)=n exactly.
\\ Usage: gp -q engine_b.gp   (LAT=0 disables the lattice test)

LAT = 1;

compeuler(q, r) = {
  for(e2 = 0, 1, for(e7 = 0, 1,
    if(1 - e2/2 - 6*e7/7 == (q+r)*(2-7)/14 + r, return(1))));
  0};

inlat(v, M) = { my(s = matsolve(M, v~)); denominator(s) == 1 };
ordin(v, M) = { my(m = 1); while(!inlat(m*v, M), m++); m };

latok(j, N, n, L) = {
  my(a = 28 - j, hC = [a, 2], h0 = [14, 1]);
  if(!LAT, return(1));
  fordiv(L, x, my(c = L/x);
    for(y = 0, c-1,
      my(M = [x, 0; y, c]);   \\ columns (x,y),(0,c): lattice basis
      if(ordin(hC, M) == N && ordin(h0, M) == n, return(1))));
  0};

compok(j, N, L, D) = {
  if(D < L, return(0));
  fordiv(gcd(L, D), n,
    my(q = L/n, r = (D-L)/n);
    if(r == 0 && D % 2 == 0, next);
    if(compeuler(q, r) && latok(j, N, n, L), return(1)));
  0};

cnt(t, SL, SD, Lmin, j, N) = {
  my(c = 0);
  if(t == 0, return(SL == 0 && SD == 0));
  for(L = Lmin, SL, for(D = L, SD,
    if(compok(j, N, L, D), c += cnt(t-1, SL-L, SD-D, L, j, N))));
  c};

cellb(j, e) = {
  my(B = 17 - j, G, N, A, tot = 0, prof = List());
  G = if(B, gcd(e, B), e); N = e/G; A = if(B, B/G, 0);
  if(B == 0,
    for(t = 1, e + 1, my(k = e - 2*t + 2);
      if(k >= 0 && k <= G, listput(prof, [k, t, 0]))),
    for(k = 0, G, for(b = 0, 2, for(v = 0, 3, for(t = 1, G + 1,
      if(4*b + 2*(t-1) + v == G - k,
        if(b == 0 && v <= 1 && !(v == 1 && A % 2 == 0),
          listput(prof, [k, t, v]))))))));
  for(i = 1, #prof, my(k = prof[i][1], t = prof[i][2], c);
    c = cnt(t, N*(G+k), 2*e, 1, j, N);
    if(c, print("   survivor profile (k,t,v)=", prof[i], " count=", c));
    tot += c);
  printf("(j,e)=(%d,%d) G=%d N=%d A=%d survivors=%d\n", j, e, G, N, A, tot);
};

cells = [[5,3],[11,3],[17,3],[1,4],[5,4],[9,4],[13,4],[17,4],[21,4],\
  [1,8],[1,12],[3,7],[5,6],[5,8],[5,9],[7,5],[11,6],[17,5],[17,6],[17,7]];
for(z = 0, 1, LAT = z; print("LAT=", LAT); for(i = 1, #cells, cellb(cells[i][1], cells[i][2])));
quit;
