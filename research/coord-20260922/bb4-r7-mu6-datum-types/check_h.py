# Cross-check: h with 3 | (2h+1) (S_3 local-group condition, w7r1 s.4), and slope comparison
# against a candidate Gamma_1 of type (2,5) (the pair exactly tested in w8r3).
import math
hits = [h for h in range(21) if (2*h+1) % 3 == 0]
print("h with 3|(2h+1):", hits)
for h in hits[:5]:
    print(h, "type (2,%d)" % (2*h+1), "gcd=", math.gcd(2, 2*h+1), "slope=", (2*h+1)/2)
print("Gamma_1 (2,5) slope:", 5/2)
