# Repository rulesets

`protect-main` is already active on `main` (no deletion, no force push, PR required, 0 approvals).
`protect-main-v2.json` is a **proposal**, not applied. Differences:

| Rule | Why an agent engineer cares |
|---|---|
| `enforcement: evaluate` | Dry run. Rule hits show up under Settings > Rules > Insights without blocking anyone. Switch to `active` once the insights look right. |
| `required_linear_history` + squash only | One commit per PR, so release notes map 1:1 to PRs. |
| 1 approval, code owner review, stale review dismissal | An agent can open draft PRs but a human must approve. Needs `CODEOWNERS` (PR #17). |
| `required_review_thread_resolution` | Agent review comments must be resolved before merge. |

Not included on purpose: `required_status_checks`. The `tests` workflow (PR #5) has a `paths:` filter, so on a PR that
does not touch `tools/**` the check never reports and a required check would block the merge forever. Remove the filter first.

Rulesets (not classic branch protection) are used because they stack, support dry-run, can target tags, and are readable
via `gh api repos/OWNER/REPO/rulesets` and `rules/branches/main`.

Apply (owner, needs admin): `gh api -X POST repos/Nayil97/agent-lab/rulesets --input docs/rulesets/protect-main-v2.json`

Docs: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
