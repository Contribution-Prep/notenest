# Contributing to NoteNest

Thank you so much for helping out! These rules mirror what real open-source projects ask
of contributors. Please read them fully before you start.

## 1. Pick and claim an issue

- Browse open issues. Issues labelled `good first issue` are the best start.
- **Search first** (open *and* closed) to avoid duplicates.
- Comment `/claim` (plus a sentence on how you'd approach it) on the issue, then
  **wait until a maintainer assigns it to you**. Do not start before that.
  The comment only adds a `claim-requested` label; a human does the assigning.
- One contributor per issue. If it's already assigned, pick another.
- If an issue is unclear, ask questions in the issue thread, not in DMs.

## 2. Set up your environment

Follow [INSTALL.md](INSTALL.md). If something in it doesn't work, that is a
bug in our docs. Please open an issue with your OS, Python version and the full
error output.

### Exploring the code (optional, recommended)

New to the codebase? [CodeMap](https://www.npmjs.com/package/codemap-ui) draws the
folders, which file uses which, and the API routes in your browser. From the
project folder:

```bash
npx codemap-ui          # try it without installing
npm install -g codemap-ui   # or install once, then run: codemap
```

It needs [Node.js](https://nodejs.org) and npm (it is developed on Node 26; older
versions are untried). It only reads your code and sends nothing anywhere.

## 3. Branch naming

Create a branch from an up-to-date `main`:

```
<type>/issue-<number>-<short-description>
# examples
fix/issue-12-pagination-off-by-one
docs/issue-3-fix-readme-typo
```

Allowed types: `fix`, `feat`, `docs`, `test`, `refactor`, `chore`.

## 4. Commits

- Use [Conventional Commits](https://www.conventionalcommits.org/):
  `fix: return 404 when deleting a missing note`
- Sign off every commit (DCO): `git commit -s`
- Keep commits focused. No "update" or "stuff" messages.

## 5. Before you push

Run this locally. CI runs the same checks:

```bash
just check
```

- Add or update tests for any behaviour change.
- Never commit secrets or your `.env` file.

## 6. Pull requests

- One issue per PR. Reference it with `Closes #<number>`.
- Fill in the PR template completely.
- Keep the diff small and focused; don't reformat unrelated code.
- Mark the PR as ready only when CI is green.

## 7. Review etiquette

- Maintainers usually reply within 72 hours. Be patient; a single polite
  follow-up after that is fine.
- Respond to every review comment, push fixes as new commits, and say when
  you're ready for another look.
- Disagreement is fine. Explain your reasoning respectfully.

## 8. AI tools and automated contributions

You may use AI assistants, but you are the author and you are accountable.

- **Disclose** AI use in the PR description (see the PR template).
- **Verify every import, function and package** your code uses actually exists
  and does what you think. Check the library docs or PyPI. Code that doesn't run
  or imports things that don't exist will be closed.
- **Don't add dependencies** unless they are genuinely needed, and remove ones you
  stop using.
- **Keep diffs small and focused.** No speculative abstractions, no unrelated
  changes, no comments that just restate the code.
- **Tests must assert real behaviour.** A test that can't fail is worse than no test.
- **Don't file bug or security reports you haven't reproduced yourself.** Include
  exact steps. Unverified, generated reports will be closed.
- Changes under `.github/` (CI, templates) get extra scrutiny from maintainers.
- You must be able to explain every line you submit when asked.

## 9. Security

Never report vulnerabilities in a public issue. See [SECURITY.md](SECURITY.md).
