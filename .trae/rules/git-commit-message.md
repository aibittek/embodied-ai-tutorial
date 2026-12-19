---
alwaysApply: true
scene: git_message
---

# Git Commit Message Rules (All English)

Always generate commit messages entirely in English — no Chinese or other languages.

## Format

```
<type>: <English subject>

<English body: what changed, why, and impact>
```

## Rules

1. **Subject line** must follow Conventional Commits. Common types:
   - `feat:` new feature
   - `fix:` bug fix
   - `docs:` documentation changes
   - `style:` formatting (no logic change)
   - `refactor:` refactoring
   - `perf:` performance improvement
   - `test:` tests
   - `chore:` build / tooling / misc
   - `build:` build system or dependencies
   - `ci:` CI configuration
2. Subject line uses imperative mood (add / fix / update), lowercase first letter, no trailing period, max 50 characters.
3. **Body** (English): starts after a blank line, explains what changed, why, and the impact. Keep it concise. Hard-wrap at ~72 characters.
4. Reference related issues at the end of the body, e.g. `Closes #123`.
5. For trivial changes (e.g. typo fix), the subject line alone is sufficient — no body required.

## Examples

```
feat: add video export component

Support choosing resolution and export format (MP4/WebM)
so course pages can render video assets directly.
Closes #45.
```

```
fix: correct null pointer in data loader

Add a guard check on empty datasets to prevent the data
loader from throwing a null pointer exception.
Closes #102.
```
