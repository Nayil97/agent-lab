# Agentic workflow draft: issue-triage

`issue-triage.md` is a GitHub Agentic Workflows source file (Markdown with YAML
frontmatter). It is NOT active yet: the `gh aw` CLI compiles it into a
`.lock.yml` Actions workflow, and that step was not run here (the CLI and the
docs site were unreachable from the daily-run session).

Design points worth learning:
- The agent job has read-only permissions. Writes happen only through
  `safe-outputs`, which are limited (here: 1 comment, 2 allowed labels).
- Issue text is untrusted input, so the prompt says to treat it as data.

To try it: `gh extension install github/gh-aw`, then `gh aw compile`, commit
the generated `.lock.yml`, and add an engine secret in repo settings.
