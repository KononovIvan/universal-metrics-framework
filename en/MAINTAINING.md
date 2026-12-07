# Maintaining UBMF

**Candidate version: 0.2-integrated — 2026-12-08.**

These instructions apply only when developing UBMF itself, not when using it for an ordinary customer task.

Before a change, read [CHECKPOINT.md](CHECKPOINT.md) and the relevant workstream record. Record objective, authorized scope, acceptance criteria and source version. Preserve initial inputs and evidence. The current user request takes precedence over older checkpoints.

- Separate source claims, UBMF adaptations, hypotheses and actual test results.
- Verify consequential definitions and formulas for the supported scope; preserve recorded source-review limitations.
- Save each coherent substantive batch in Git and update the applicable checkpoint with actual changes, evidence, limitations, blockers and concrete next action. Verify the saved branch before delivery.
- Preserve first-attempt outputs and record repairs separately. If guidance changes after seeing a test, label it development evidence; use affected-case reruns and fresh analogous cases before extending claims.
- Keep en and ru synchronized; never claim translation parity or testing without verification.

Read [research/CHECKPOINT.md](research/CHECKPOINT.md) and [research/COVERAGE_AUDIT.md](research/COVERAGE_AUDIT.md) for open research. Expansion and deeper review of the methodology catalog are currently paused by the user; preserve all entries. Testing is not authorized by this integration alone. [DISCUSSION.md](DISCUSSION.md) is historical discussion material, not an approved experimental protocol. The third-party dashboard benchmark search remains closed unless explicitly reopened.
