# Independent Luna Max review: signed-face endpoint polynomiality

Reviewed against main@e671f37135e748d7cc8636419e092864fa19ee8b.

Status: INDEPENDENT-PASS-WITH-SCOPE after proof-completion repairs.

Pre-repair note SHA256:
c5d3df8c4959c857f84f429195966d5b4ac7babde50e9f07efe52199a4bdfb15

Post-repair note SHA256:
ef4659f755863d3183137ca98d9f88871f3ce538e88f1f595976aa3725085129

The endpoint extraction, one-variable ODE, rational-to-polynomial argument,
divisor condition, multiplicity bound, (1,2) arithmetic, and repeated-root
control pass under the primitive coprime-weight hypotheses. The repair
explicitly states N_w>=1 and proves W squarefree: roots of C are simple by
the derivative identity, other roots are simple from the ODE, and W(0) is
nonzero. This justifies the distinct-root sum used in the multiplicity bound.

First substantive unsupported bridge: the native-to-original support
condition involving the lower correction rows. The packet excludes only the
stated signed-face sectors; repeated-root survivors, proper-power adapters,
and unrestricted RNS remain open.
