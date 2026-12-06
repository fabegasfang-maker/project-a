# AI Development Workflow

## 1. Source of truth
- This GitHub repository is the source of truth.
- Work on `ai-dev` unless explicitly instructed otherwise.
- Read the latest repository state before making changes.
- Do not assume chat history reflects the current files.

## 2. Sequential handoff
- Only one AI agent edits this repository at a time.
- Before starting, confirm the previous agent's changes are committed and pushed.
- Start from the latest `ai-dev` branch state.
- Do not overwrite unrelated changes.
- At handoff, report the commit SHA, files changed, and tests run.

## 3. Safety and quality
- Never commit secrets, tokens, passwords, credentials, or `.env` files.
- Preserve existing functionality unless the task explicitly authorizes a change.
- Do not commit directly to `main`.
- Do not claim tests passed unless they were actually run.
- Ask before destructive migrations, deleting files, or broad refactors.

## 4. Handoff format
Each AI agent should report:
- Summary of work
- Files created or changed
- Tests and results
- Commit SHA
- Remaining issues or next steps
