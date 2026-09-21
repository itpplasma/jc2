# Note 30: m' > 1 types. Joint-linear certificates (same machinery as joint_strata_certificate.sage) for
# E(n1,n2) (no conditions), the special-infinity stratum of (4,6) (p'''(0)=0 normalization, q^(5)(0)=0), and cusp cells of (4,6), (6,9).
load("joint_strata_certificate.sage")
certify("E46_generic", 4, 6, [], [], [])
certify("E46_special_infinity_a5", 4, 6, [[D(3,0)]], [[D(5,0)]], [])      # b_3 = 0 gauge, a_5 = 0: delta_inf = 4, six affine nodes
certify("E46_two_cusps", 4, 6, [[D(1,0)], [D(1,1)]], [[D(1,0)], [D(1,1)]], [0, 1])
certify("E46_three_cusps", 4, 6, [[D(1,0)], [D(1,1)], [D(1,-1)]], [[D(1,0)], [D(1,1)], [D(1,-1)]], [0, 1, -1])   # maximal cusps, d = 2
certify("E69_generic", 6, 9, [], [], [])
certify("E69_special_infinity", 6, 9, [[D(5,0)]], [[D(8,0)]], [])          # b_5 = 0 gauge, a_8 = 0
certify("E410_generic", 4, 10, [], [], [])
certify("E68_generic", 6, 8, [], [], [])
