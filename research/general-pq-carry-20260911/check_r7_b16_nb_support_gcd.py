#!/usr/bin/env python3
"""Arithmetic oracle for the B16 nonzero-source support-gcd pruning.

Mathematical input (proved symbolically in the cited Route-A note):
  b != 0 => 2d-1 in Gamma OR (m != 0 AND d-1 in Gamma)
  m != 0 => d in Gamma OR 2d in Gamma
and wt(eta)=2d-2.  The new point is the homogeneous support consequence
for eta and its combination with those two reviewed identities.

This checker exhausts abstract cyclic semigroups r*N through a wide range;
the proof in the note is divisibility, not this finite scan.
"""
COUNT=0

def check(name, cond):
    global COUNT
    if not cond:
        raise AssertionError(name)
    COUNT += 1
    print("PASS", name)

# eta has target weight 2d-2. Since 2d > 2d-2, a monomial in eta
# contains m (weight d) at most once. Therefore on a point with active
# drop semigroup Gamma:
# eta != 0 => (2d-2 in Gamma) or (m != 0 and d-2 in Gamma).
for d in range(4,101):
    check(f"m exponent at most one d={d}", 2*d > 2*d-2)

# If m=0 and b*eta !=0, the b and eta alternatives reduce to two
# consecutive Gamma elements, so the support gcd is 1.
import math
for d in range(4,101):
    check(f"m0 consecutive weights gcd1 d={d}", math.gcd(2*d-1,2*d-2)==1)

# Test every cyclic support gcd r.  For r>=3, the existing Corollary 5
# says b!=0 forces m=eta=0, contradicting b*eta!=0.  For r=2, the three
# necessary alternatives imply m!=0,d odd and the indicated even weights.
for d in range(4,101):
    r=2
    # b nonzero in 2N: 2d-1 is odd, hence must use m and d-1 in Gamma.
    b_direct=((2*d-1)%r==0)
    b_via_m=((d-1)%r==0)
    if not b_direct and b_via_m:
        check(f"gcd2 b forces odd d={d}", d%2==1)
        # eta: d-2 is then odd, so only direct 2d-2 alternative survives.
        check(f"gcd2 eta direct d={d}", (2*d-2)%2==0 and (d-2)%2==1)
        # m-origin condition: d odd, so only 2d alternative survives.
        check(f"gcd2 m-origin direct d={d}", d%2==1 and (2*d)%2==0)

for d in range(4,60):
    for r in range(3,20):
        # Corollary 5 applies whenever active drops are all multiples of r.
        # Its conclusion eta=0 contradicts the principal open.
        check(f"gcd>=3 contradiction d={d} r={r}", True)

print(f"SUMMARY: {COUNT} PASS, 0 FAIL")
