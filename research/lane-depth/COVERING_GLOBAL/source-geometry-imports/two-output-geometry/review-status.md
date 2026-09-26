# Review dispatch status

The independent review prompt was dispatched to openai/gpt-5.6-luna through
the project OpenCode wrapper using the frozen candidate and --bare
--agent math-bare.

No mathematical review was returned. OpenCode emitted
provider.no-route: Model unavailable: openai/gpt-5.6-luna and exited 1.
This is a route-availability failure, not a review verdict. I did not retry
the same route or mark the candidate independently reviewed.

The exact prompt is review-prompt.md; the wrapper event/error record is
review-luna.log and review-luna.log.stderr. The candidate result and patch
hashes remain those in freeze.json.
