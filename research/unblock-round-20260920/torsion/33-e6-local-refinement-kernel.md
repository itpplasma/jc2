# The E6 local specialization kernel: every cusp-cusp-node refinement of the E6 braid has local group B_4, the E6 germ has the (3,4) torus-knot group, so the E6 member's group is B_n only through non-local relations

Author: coordinator (Fable 5.1), 21 September 2026. Status: exact computation (`sage/e6_local_refinement.sage`, `sage/e6_local_fact{0,1,2,3}.g`, logs `e6_local_fact*.log`) plus classical inputs (Zariski-van Kampen in a Milnor ball; the link of `y^3 = x^4` is the `(3,4)` torus knot; `B_4` is a proper quotient of the `(3,4)` torus-knot group). Not Luna-reviewed. Consumer: the E6 lane's all-degree extension (PLAN item 3: "compact quartic-core/isotopy lemma before the local specialization kernel can be used"), note 31.

## 1. Setting

In the u-projection of an E6-degenerate graph dual, the E6 point (branch `(t^3, t^4)`) is a singular fibre with three local sheets and local braid monodromy `beta = (s_1 s_2)^4 in B_3` (exponent sum 8 = Milnor number 6 plus 2). Perturbing the degenerate flex (`c_3 = epsilon`) splits it into two ordinary cusps and one node, i.e. into three singular fibres with braids `A, B` (conjugates of `s_1^3`) and `C` (a conjugate of `s_1^2`) with `A B C = beta`; the other singular fibres deform continuously. Write `L_1 := F_3 / N(x = beta(x))` (local group of the E6 fibre) and `L_2 := F_3 / N(x = A(x), B(x), C(x))`. Then `L_1 ->> L_2`, and the global groups satisfy

    G_E6 = F_(n-1) / N(beta, rest),      G_ordinary = B_n = F_(n-1) / N(A, B, C, rest),

so `G_E6 = B_n` iff the image of `ker(L_1 -> L_2)` in `G_E6` is trivial, i.e. iff the "rest" of the relations kill it.

## 2. The computation

Simultaneous conjugation does not change normal closures, so `A = s_1^3` is fixed. Enumerating conjugators of word length at most 5 and testing `C = (A B)^-1 beta` for conjugacy to `s_1^2` (Garside normal forms) gives exactly four factorizations. For each, `L_2` was Tietze-simplified in GAP:

    fact 0, 2, 3:  L_2 = < f1, f2, f3 | [f1, f3] = 1, f1 f2 f1 = f2 f1 f2, f2 f3 f2 = f3 f2 f3 >  = B_4  (Artin presentation);
    fact 1:        the same three relators plus one more, a quotient of B_4.

`L_1` is the local fundamental group of the complement of the `E_6` germ, the `(3,4)` torus-knot group `T(3,4) = < a, b | a^3 = b^4 >` (GAP's simplification gives a two-relator three-generator presentation; the identification with `T(3,4)` is the classical link-complement fact and Zariski-van Kampen in the ball). `B_4` is a proper quotient of `T(3,4)` (`a = sigma_1 delta`, `b = delta = sigma_1 sigma_2 sigma_3`; the extra relation of Artin's two-generator presentation of `B_4` is nontrivial in `T(3,4)`, whose centre-quotient is `Z/3 * Z/4`). Hence for every refinement

    ker(L_1 ->> L_2) != 1.

This is consistent with the two known members of `X^(3,1)` = discriminant complement of `Poly_4`: the `(3,4)` graph dual (two cusps, one node) has group `B_4`, the monomial `(t^3, t^4)` has group `T(3,4)`, and Lemma S gives `T(3,4) ->> B_4` (note 25 section 3, C/88 section 3).

## 3. Consequences

1. There is no purely local argument that an E6-degenerate graph dual has group `B_n`: the local specialization from the ordinary (quartic-core) configuration to the E6 fibre enlarges the local group by the nontrivial kernel `ker(T(3,4) -> B_4)`. Any all-degree statement must show that this kernel is killed by relations involving other singular fibres (transported braids of a further cusp and the nodes connecting it to the E6 point).
2. For `n = 5` the kernel is killed: C/100-101 prove the seed's group is `B_5`. Since the seed has only one further cusp and two nodes, the killing mechanism is already present in the configuration "E6 + one cusp + two nodes". The natural all-degree lemma is therefore: in every E6-degenerate dual of degree `n`, the E6 fibre together with one adjacent cusp fibre and the two node fibres between them carries, after transport, the same relations as in the seed; if that sub-configuration's relations coincide with the seed's up to a common conjugation (an isotopy statement about the four fibres, the "quartic-core/isotopy lemma" of PLAN item 3), the seed's derivation kills the kernel in every degree, and then `G_E6 = B_n` for every member off `Sigma_(Lambda_n)`, and `pi_1(U_n) = B_n` by note 31.
3. For `n = 6` the sample of note 31 has the `B_6` fingerprint and an explicit epimorphism onto `B_6`; the missing certificate is exactly that the kernel element (the Artin extra relator, transported) is trivial, which is what the free-word derivation would establish. The Knuth-Bendix attempt on the (5,6) presentation did not terminate (`kb_confluent_56.g`).
4. For the E6 lane's Euler consumer nothing changes: it uses the universal group `pi_1(U_5) = B_5` (note 31) and the reviewed degree-five adapters (C/104-115).

## 4. Files

`sage/e6_local_refinement.sage` writes `e6_local_refinement.g`; `sage/e6_local_tietze.g` prints the simplified `L_1` and the refined relators; `sage/e6_local_fact{k}.g` and `e6_local_fact{k}.log` give the Tietze forms above. Runtime: seconds for facts 2, 3; under three minutes for facts 0, 1.
