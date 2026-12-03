# AI Usage Policy

Printer Buddy welcomes contributions from everyone, including those made with help from AI tools such as GitHub Copilot, Cursor, Claude and ChatGPT.

## We Like AI Tools, but We Love You 💜

Use whatever tools help you. We just want to see *you* in your contribution.

- **No AI co-signs, please.** Commits shouldn't carry `Co-Authored-By`, `Signed-off-by` or similar lines naming an AI, and no "Generated with" lines either. Some tools add these on their own, so take a quick peek before you push.
- **No AI authors.** We want to see that you looked at the code, so make the commits under your own name.
- **No autonomous submissions.** You must personally review and approve every commit, push and pull request made on your behalf.

## You're the Author

- **Understand the code.** Be able to explain what each change does and why, especially anything that moves, heats or stops a printer, or updates the app.
- **Try it.** Run it, and where possible confirm the behaviour on a real or simulated printer.
- **Talk to us as yourself.** Read and edit AI-written descriptions before posting them. Please don't paste raw AI replies to reviewers or use AI to argue with maintainers.

You are the author of the contribution. The AI is not.

## Project Standards

- Keep the licence header at the top of each file.
- Add a CHANGELOG entry in the same format as the existing ones: date, name and branch, what changed, why, and the lines changed.
- For docs changes, `python -m mkdocs build --strict` must pass.

## Security and Dependencies

Printer Buddy runs on users' local networks and talks to their printers. Verify any dependencies, installation commands, external services and security-sensitive changes suggested by AI. Never assume generated code is safe just because it works.

> [!IMPORTANT]
> If your change installs something on a user's machine, Printer Buddy must be able to control and remove it. Updates must not require interactive password prompts or introduce unnecessary elevated privileges.

## Tell Us When AI Helped

Substantial AI assistance, such as generating implementations, rewriting functions or diagnosing and fixing bugs, must be disclosed in the PR or issue. Routine autocomplete, spelling corrections and formatting don't need it. For example: "Drafted with Claude, then I reviewed, tested and edited it."

## One at a Time

Open one pull request, work with us to get it reviewed and merged (against `nightly` for the app and UI, `main` for the docs), then open the next.

## Policy Enforcement

Issues and pull requests that demonstrate a lack of understanding, meaningful review, testing where applicable, or required disclosure may be closed without review. Contributors who repeatedly ignore this policy may be blocked from contributing.

---

*This policy is adapted from the AFC-Klipper-Add-On AI Usage Policy, which is adapted from the [Actual Budget AI Usage Policy](https://actualbudget.org/docs/contributing/ai-usage-policy/), used here with attribution and modified for Printer Buddy.*

*Disclosure: this document was drafted with Claude and then reviewed and edited by a human, in keeping with the disclosure expectations described above.*
