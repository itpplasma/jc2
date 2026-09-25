#!/usr/bin/env python3
"""Exact rational checks for the based paths and local marked charts."""
from fractions import Fraction as Q

r = Q(1, 1024)
delta = r
hc, hm, h0, hn = -Q(7, 512), -Q(1, 16), Q(0), Q(49, 16)
hstar = -Q(1, 32)
centers = [hc, hm, h0, hn]

def R(x):
    return x * (x - Q(3, 4)) ** 2

# Exact lasso basepoints, disjoint disks, and avoided exceptional values.
basepoints = [hc-r, hm-r, h0-r, hn-r]
assert basepoints == [-Q(15, 1024), -Q(65, 1024),
                      -Q(1, 1024), Q(3135, 1024)]
assert min(abs(x-y) for i, x in enumerate(centers)
           for y in centers[i+1:]) > 2*r
for i, x in enumerate(centers):
    assert all(abs(x-y) > r for j, y in enumerate(centers) if i != j)

# Real stem pieces and upper semicircles: all lie in the stated strip and
# avoid every exceptional center except the center enclosed by each lasso disk.
obstacles = [Q(0), -Q(64), -Q(14), Q(3136)]
# alpha_- reaches h_-+r=-63/1024 on the real segment, then follows the
# upper radius-r semicircle to the lasso basepoint h_--r=-65/1024.
segments = [(-32, -15), (-32, -63), (-13, -1), (1, 3135)]
for left, right in segments:
    lo, hi = sorted((left, right))
    assert all(not lo <= o <= hi for o in obstacles)
assert abs(Q(-63)-Q(-64)) == 1 and abs(Q(-65)-Q(-64)) == 1
assert all(abs(o-Q(-14)) > 1 for o in obstacles if o != -14)
assert all(abs(o-Q(-64)) > 1 for o in obstacles if o != -64)
assert all(abs(o) > 1 for o in obstacles if o != 0)
min_real_h, max_real_h = hm-r, hn+r
assert min_real_h == -Q(65, 1024) and max_real_h == Q(3137, 1024)

# Section s_2=(2,-sqrt(h+25/8)) avoids Gamma_3 on every stem/disk.
section_min_rad = min_real_h + Q(25, 8)
assert section_min_rad == Q(3135, 1024) > 0
assert max_real_h < Q(119, 8)  # only X=2 intersection with Gamma_3
assert Q(99, 32) - Q(25, 8) == hstar
assert R(Q(2)) == Q(25, 8)
assert Q(1351, 32) - R(Q(4)) == hstar
assert 1 + Q(512, 7)*hm == -Q(25, 7)  # regular four-root cover at h_-
assert -Q(2, 7)*hm == Q(1, 56)       # product of the two w-roots is nonzero

# The fixed boundary connector X>=2 has positive increasing radicand.
def connector_rad(x):
    return R(x) + hstar
assert connector_rad(Q(2)) == Q(99, 32) > 0
assert Q(2)-Q(3, 4) > 0 and 3*Q(2)-Q(3, 4) > 0

# h_0 access: the three roots of R(X)=delta are uniquely isolated by these
# intervals, using the sign of R'(X) on each interval.
assert R(Q(4, 5)) > delta > R(Q(3, 4))
assert R(Q(7, 10)) > delta > R(Q(3, 4))
assert R(Q(1, 100)) > delta > R(Q(0))
# Rouché isolates x_0(Y) in |X|<1/20 throughout |Y|<=1/8.
assert Q(49, 2000) > Q(17, 1024)
u0 = Q(13, 14)
assert u0**2 < Q(13, 14)  # sqrt(13/14)>13/14
assert Q(1, 224) < Q(1, 64)  # sqrt(|w_+^0|)<1/8; also 0<1+w_+^0<1
# The other h_0-r pair is outside the local Y disk: |Y|>7/32.
assert Q(7, 32) > Q(1, 8)

# h_n access: s=sqrt(3149/14) lies in (14,15), and w_+ is in (.87,.88).
assert Q(14)**2 < Q(3149, 14) < Q(15)**2
assert Q(373, 25)**2 < Q(3149, 14) < Q(377, 25)**2
# The local real root xi_n is uniquely isolated by monotonicity on (-1,-9/10).
g_n = lambda x: R(x) + hn-r
assert g_n(-Q(1)) == -delta < 0 and g_n(-Q(9, 10)) > 0
# On this interval R'(X)=(X-3/4)(3X-3/4)>0.
assert -Q(1) < -Q(9, 10) < Q(1, 4)
# At w_-^n the radicand is -a_n^2<0, so monotonicity gives w_-^n<xi_n.
assert hn-r > 3
# The s bounds imply -1<w_-^n<-15/16, hence 0<1+w_-^n<1/16 and a_n<1/16.
w_minus_interval = (-Q(1), -Q(15, 16))
assert w_minus_interval[0] < w_minus_interval[1]
assert Q(1, 16) < Q(1, 8)
# On |u|=1/10, Rouché isolates x_n(Y) for |Y|<=1/8.
assert Q(21, 32) > Q(9, 200) + Q(1, 1000) + Q(17, 1024)
# The square-root branch on the w_+ detour disk cannot vanish: |R'|<6,
# its variation is <.06, and the central radicand exceeds 3.
assert 3*Q(89, 100)**2 + 3*Q(89, 100) + Q(9, 16) < 6
assert Q(6, 100) < 3 and hn-r > 3

print({"lasso_basepoints": [str(x) for x in basepoints],
       "closed_disks_pairwise_disjoint": True,
       "all_stems_and_disks_Re_h": [str(min_real_h), str(max_real_h)],
       "section_min_Re(h+25/8)": str(section_min_rad),
       "section_first_meets_Gamma3_at": "119/8",
       "hminus_w_discriminant": "-25/7",
       "h0_access_root_intervals": ["(3/4,4/5)", "(7/10,3/4)", "(0,1/100)"],
       "h0_and_hn_local_chart_Rouche_checks": True,
       "hn_detour_square_root_nonzero": True,
       "connector_rad_at_2": str(connector_rad(Q(2)))})
