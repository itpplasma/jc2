# R16-HC3 exact coprime Pluecker/Newton packet

Three scoped all-degree bottom-row eliminations: depths (2,3), (3,4), (3,5). A complete six-row residual for bottom depths (4,5), with actual top weights (2,3), all intermediate weights and all polynomial regularity conditions retained. One explicitly bounded repeated-root resonance box has an exact characteristic-zero unit certificate.

No bracket-one pair was produced. The unrestricted (4,5) residual and unrestricted JC2 are not decided by this packet.

The exact expanded JSON inputs and outputs are stored losslessly in exact-outputs.json.xz.b64. Extract and verify the full seal:

    python materialize_outputs.py
    sha256sum -c SHA256SUMS

Reproduce with Python and SymPy 1.14.0:

    python run_exact.py
    python box45.py
    python verify_specialization.py
    sha256sum -c SHA256SUMS

The first command executes 47 symbolic assertions and regenerates four exact result JSON files. The second reconstructs the ten-variable, 80-equation bounded input and verifies the literal coefficient certificate -48. The third independently checks all five specialized negative coefficients against the general recurrence, verifies their polynomial regularity, and isolates the unique source of the -48 coefficient (16 checks). No modular or floating-point arithmetic is used.

01-exact-eliminations.md gives the all-index proofs; finite symbolic checks are not claimed to replace those proofs. 02-residual-and-certificate.md gives the six-row equivalence and the exact scope of the bounded result. SHA256SUMS seals the scripts, inputs, outputs and notes.

For U4: use the three coprime depth exclusions and the explicit failure of the same unique-pole argument at (4,5). For X3: the unrestricted six-row (4,5) system is the surviving producer in this packet; the named low-degree repeated-root box is excluded, but its higher-degree continuation is not. See HANDOFF-X3-U4.md.
