# R11 Gordian-knot universal lane (fable)

Branch `worker/r11-gordian-knot-universal-20260916-fable`, off `main`
`a193e0c5d630d84994d939c7e5daba4eb4915003`. The sibling branches
`worker/r11-gordian-knot-universal-20260916` and `...-astra-b` were already
occupied; this lane took a unique suffix and did not modify them, `main` or
`max`.

Read `06-terminal-status-and-handoff.md` first: it is the verdict, the list of
what is new, the two refuted routes, and the exact next targets.

Unrestricted JC2 is NOT proved here. H9 and H10 remain OPEN.

Checkers (all PASS, all under a minute, no Groebner over Q):

    python3 check_r11_euler_frame.py
    python3 check_r11_darboux_rigidity.py
    python3 check_r11_dicritical.py
    python3 check_r11_dz_bridge.py
    python3 check_r11_canonical_class.py
    python3 check_r11_unified_row.py
    python3 check_r11_sheet_loss.py
    python3 check_r11_escape_descent.py
    python3 check_r11_b16_reduction.py
    python3 check_r11_H_bound.py
    python3 check_r11_contact_automatic.py
    python3 check_r11_deep_escape.py
    python3 check_r11_mu_bound.py
