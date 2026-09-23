# Implementation 2: independent, brute-force. Does NOT read impl1's output or share code
# with it. Directly enumerates all (m,n) in N^2, m,n>1, satisfying arXiv:1708.07936v1
# equation (3.17) verbatim: (m+n)*b*k - n*(b*l-a) = k, for final corner A1=(7<>4,3), k=1,
# then filters gcd(m,n)=1 (Def 3.3's MNk(A)). Pure search, no Bezout/parametrisation code.
from math import gcd

def brute_family(a, l, b, k, mn_bound):
    bl_a = b*l - a
    sols = []
    for m in range(2, mn_bound):
        for n in range(2, mn_bound):
            if (m+n)*b*k - n*bl_a == k and gcd(m, n) == 1:
                sols.append((m, n))
    return sorted(sols, key=lambda x: x[0])

if __name__ == "__main__":
    sols = brute_family(a=7, l=4, b=3, k=1, mn_bound=200)
    print(f"Brute-force solutions with 2<=m,n<200, gcd(m,n)=1: {len(sols)} found")
    for (m, n) in sols[:8]:
        print(f"  m={m} n={n}  fits 2j+3,3j+4? j=(m-3)/2={ (m-3)/2 }, j=(n-4)/3={ (n-4)/3 }")
    all_on_family = all((m-3) % 2 == 0 and (n-4) % 3 == 0 and (m-3)//2 == (n-4)//3
                         for m, n in sols)
    print("EVERY solution lies on the single family m=2j+3,n=3j+4 (no second ratio, e.g. no 2:3):",
          all_on_family)
    # explicit ratio check: is there any solution with m/n exactly 2/3 (the excluded shortcut)?
    ratio23 = [(m, n) for m, n in sols if 3*m == 2*n]
    print("Solutions with EXACT ratio m:n = 2:3 (should be none, since 3(2j+3)=2(3j+4) => 9=8, false):",
          ratio23)
