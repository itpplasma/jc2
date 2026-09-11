OBSERVATIONS = {
    "terminal-open": {"terminal_status": "OPEN", "proof_complete": False, "counterexample_complete": False},
    "forced-scalar-row": {"rows_zero": [1, 2, 3, 4, 5], "sixth_form": "sigma*t+rho", "sigma_nonzero": True, "rho_constant": True, "seventh_forced_zero": False},
    "retracted-r3-degree-drop": {"s_minus_one_degree_drop_valid": False, "status": "REFUTED"},
    "truncated-survivor-control": {"zero_negative_tails": 24, "first_nonzero_order": 25, "coefficient": "-7/384", "genuine_survivor": False},
    "fixed-endpoint-magnus-saturates-descent": {"local_marked_descent_saturated": True, "local_divisibility_alone_contradiction": False, "needs_global_tail_or_opposite_endpoint": True},
    "rho-not-r0": {"rho_in_C": True, "r0_in_C_proved": False},
    "r0-two-sided-band": {"lower": "-14*Delta+3", "upper": "18*alpha-1", "band_empty_proved": False},
    "primitive-endpoint-delayed-tail": {"immediate_linear_detector": False, "first_normal_top_term": "quadratic_at_2r", "half_power_linear_detector_order": "2*d*Delta+r", "early_divisibility": "G|N_r^2"},
    "lambda-zero-intermediate-band": {"R_coefficients_z_constant": True, "R_ring": "C[t^beta]", "nonconstant_coefficients_at_most": "d-1", "scalar_R_gives_lower_degree_Keller_pair": True, "branch_closed": False},
    "full-d-adic-finite-state": {"digits": "p-1", "digit_degree_bound": "<beta", "unbounded_remainder_degree_campaign_needed": False, "general_pq": True},
    "canonical-forced-root-block": {"pre_scalar_blocks_zero": "R_1..R_(p-1)", "forced_block": "R_p=sigma*t+rho", "rho_in_C": True, "post_scalar_blocks_zero": False},
    "lambda-zero-degree-collapse": {"non_descent_remainder_degree_bound": "degR<=3s-g", "H_variable_degree_bound": "deg(H_z)<=3s-g-degR", "finite_low_degree_variable_part": True},
    "lambda-zero-leading-integral": {"first_integral": "(g/3)u^3+2*r*c*v=C0", "C0_in_C": True, "source_character_can_force_C0_zero": True},
    "lambda-zero-resultant-square": {"identity": "Res(H,R)=Res(H,N)^2", "square_root_field": "C(x)", "all_resultant_valuations_even": True},
    "lambda-zero-resultant-parity": {"under_G0_nonzero_and_resultant_nonzero": "d*Delta*degR_even", "odd_product_excluded": True},
    "two-ended-digit-defects": {"strict_zero_end_loss": True, "strict_infinity_loss": True, "global_defect_vanishing_proved": False, "global_vanishing_would_contradict_nonzero_J": True},
}


def predict(case):
    return OBSERVATIONS.get(case["id"], {"known": False})
