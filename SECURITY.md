# Security policy

`agent-lab` is a personal practice repository for GitHub and Hugging Face features. It ships no production software.

## Reporting a problem

Use GitHub's private vulnerability reporting: open the **Security** tab, then **Report a vulnerability**. Please do not open a public issue for anything that looks like a leaked secret or an exploitable flaw.

## Secrets

- Secret scanning and push protection are enabled for this repository.
- Tokens used by workflows (for example `HF_TOKEN`) should be fine-grained and limited to one repo or Space.
- If a token is ever committed, revoke it first, then clean up the history.
