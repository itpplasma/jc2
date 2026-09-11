from baseline import OBSERVATIONS


def predict(case):
    if case["id"] == "primitive-endpoint-delayed-tail":
        return {
            "immediate_linear_detector": True,
            "first_normal_top_term": "linear_at_r",
            "half_power_linear_detector_order": "d*Delta+r",
            "early_divisibility": "G|N_r",
        }
    return OBSERVATIONS.get(case["id"], {"known": False})
