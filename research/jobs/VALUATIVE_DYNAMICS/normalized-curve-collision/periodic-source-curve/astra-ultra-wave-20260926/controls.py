"""Exact behavioral oracles for the periodic-curve packet; no repo-state tests."""
import json
from pathlib import Path
import sympy as s

x, y, t, a, n = s.symbols("x y t a n")
checks = {}


def check(name, actual, expected):
    difference = s.simplify(actual - expected)
    checks[name] = {
        "actual": str(s.factor(actual)),
        "expected": str(s.factor(expected)),
        "pass": difference == 0,
    }
    assert difference == 0, (name, actual, expected)


def jacobian(mapping):
    return s.det(s.Matrix(mapping).jacobian([x, y]))


def restrict(mapping, parameter):
    return [s.expand(f.subs({x: parameter[0], y: parameter[1]}, simultaneous=True))
            for f in mapping]


cusp = [t**2, t**3]
cusp_equation = y**2 - x**3
identity = [x, y]
check("identity_jacobian", jacobian(identity), 1)
for j, value in enumerate(restrict(identity, cusp)):
    check(f"identity_cusp_coordinate_{j}", value, cusp[j])

diagonal = [a**2*x, a**3*y]
check("cusp_diagonal_jacobian", jacobian(diagonal), a**5)
for j, value in enumerate(restrict(diagonal, cusp)):
    check(f"cusp_diagonal_normalization_{j}", value, cusp[j].subs(t, a*t))
check("infinite_cusp_example_jacobian", jacobian(diagonal).subs(a, 2), 32)
check("determinant_one_mutation_error", jacobian(diagonal).subs(a, 2) - 1, 31)
check("cusp_unique_singular_parameter_gcd",
      s.monic(s.gcd(s.diff(cusp_equation, x).subs({x:t**2,y:t**3}),
                    s.diff(cusp_equation, y).subs({x:t**2,y:t**3}))), t**3)

node = [t**2-1, t*(t**2-1)]
node_equation = y**2-x**2*(x+1)
reflection = [x, -y]
check("node_equation_on_normalization",
      node_equation.subs({x:node[0],y:node[1]}, simultaneous=True), 0)
check("node_reflection_jacobian", jacobian(reflection), -1)
for j, value in enumerate(restrict(reflection, node)):
    check(f"node_parameter_action_{j}", value, node[j].subs(t, -t))
check("node_complete_singular_parameter_polynomial",
      s.monic(s.gcd(s.diff(node_equation,x).subs({x:node[0],y:node[1]}, simultaneous=True),
                    s.diff(node_equation,y).subs({x:node[0],y:node[1]}, simultaneous=True))), t**2-1)
for parameter in (-1, 1):
    for j in (0, 1):
        check(f"node_singular_image_{parameter}_{j}", node[j].subs(t,parameter), 0)
    check(f"node_tangent_slope_{parameter}",
          (s.diff(node[1],t)/s.diff(node[0],t)).subs(t,parameter), parameter)

translation = [x+1, y]
check("line_translation_jacobian", jacobian(translation), 1)
check("line_translation_parameter", restrict(translation,[t,0])[0], t+1)
check("line_diagonal_det_one", jacobian([2*x,y/2]), 1)
check("line_diagonal_parameter", restrict([2*x,y/2],[t,0])[0], 2*t)
orbit_equation = y**2-(x-n)**3
check("translated_cusp_orbit_equation",
      orbit_equation.subs({x:t**2+n,y:t**3}, simultaneous=True), 0)
check("translated_cusp_singular_x", s.diff(orbit_equation,x).subs({x:n,y:0}), 0)
check("translated_cusp_singular_y", s.diff(orbit_equation,y).subs({x:n,y:0}), 0)
check("translated_cusp_not_original_for_nonzero_n",
      cusp_equation.subs({x:n,y:0}), -n**3)

output = {
    "coefficient_fields": ["Q", "Q(a)", "Q(n)"],
    "interpretation": "Exact polynomial identities checking explicit controls; no finite-sample proof claim.",
    "check_count": len(checks),
    "all_passed": all(value["pass"] for value in checks.values()),
    "checks": checks,
}
Path(__file__).with_name("controls-output.json").write_text(json.dumps(output, indent=2)+"\n")
print(json.dumps({"check_count": output["check_count"], "all_passed": output["all_passed"]}))
