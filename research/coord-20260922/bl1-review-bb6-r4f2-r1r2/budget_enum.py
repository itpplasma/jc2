# Brute-force enumeration of boundary cost patterns at mu=11 (arithmetic sanity check only).
# E: (3,2) component, cost 4*m0 + 2*sum(beta), m0>=2, beta in {0}u{2m-2 (m>=2)}u{2m-3 (m>=3)} = {0}u[2,inf).
# Other components: (e,f,bsum) with e>=1,f>=1,bsum>=0, cost e*f+bsum. Total must be mu-1=10.
# Constraints: collision on D costs >= 12 (> mu) so D^nu injective; then IB needs a ramified comp over D' != D.
mu=11; B=mu-1
betas=[0]+list(range(2,B+1))
sols=[]
for m0 in range(2,4):
  for s in range(0,B+1):
    # s = sum of betas; must be a sum of elements of betas (any s != 1 works: 0, or >=2)
    if s==1: continue
    cE=4*m0+2*s
    if cE>B: continue
    left=B-cE
    # enumerate multisets of other components with costs summing to left; each cost>=1
    def parts(n,mx):
      if n==0: yield []; return
      for c in range(min(n,mx),0,-1):
        for p in parts(n-c,c): yield [c]+p
    for p in parts(left,left):
      sols.append((m0,s,left,p))
print("E-cost solutions (m0, sum beta, leftover, other-cost partition):")
for x in sols: print(x)
# decode leftover 2: options {one comp cost 2} or {two comps cost 1}; cost 1 => (e,f,b)=(1,1,0) unramified.
# cost 2 => (2,1,0) ramified or (1,2,0)/(1,1,1) unramified.
print("ramified option with leftover 2 exists only as a single (2,1,b=0) component; all-unramified options leave Delta=D (IB contradiction)")
