# AGENTS.md

Project standards for AI agents working on Printer Buddy. Contributors should also read `AI_USAGE_POLICY.md`.

## Git and Submissions

- Follow the requirements in `AI_USAGE_POLICY.md`.
- Core and UI contributions target `nightly`; documentation contributions target `main`.
- Don't add `Co-Authored-By`, `Signed-off-by` or "Generated with" lines naming an AI, or make an AI the author or committer.

## Scope and Architecture

- Keep changes focused on the requested task. Avoid unrelated features, refactoring or tidying.
- Read the existing code and relevant `README.txt` files to understand the project's architecture and conventions.
- Use existing utilities and implementations where practical instead of duplicating functionality.
- Features should work across supported printers, not just one model, unless specifically intended for that model.
- Preserve compatibility with existing installations, configurations and APIs unless a breaking change is intended.
- Fluidd and Mainsail may be used to compare behaviour. Don't copy their code.

## Code Quality

- Match the style of the surrounding code.
- Python: 4-space indents, f-strings, and modern type hints such as `list[dict]` and `str | None`.
- UI: plain JavaScript with 2-space indents. Panels register with `PB.panel`.
- Keep comments short and meaningful.
- Avoid unnecessary dependencies, abstractions and duplicated code.
- Fix underlying problems rather than masking errors or introducing unnecessary workarounds.
- Base technical decisions on actual code, logs and documented behaviour, not assumptions.

## Licence Header

Never remove or change an existing licence header.

Every new source file must include the following header, using the appropriate comment style for the file type.

```python
#LICENSE
#
#Copyright (C) 2026 Printer Buddy <Sterling@dexabyte.ca>
#
#Originally created by: [Contributor Name] on YYYY-MM-DD
#
#for https://github.com/printer-buddy/printer-buddy
#
#SPDX-License-Identifier: AGPL-3.0-only
#
#Additional term (AGPL-3.0 section 7b, keep author credit): keep this header
#
#Additional term (AGPL-3.0 section 7c, mark changed versions): if you make any changes, you must include a CHANGELOG with all changes and their dates
```

Use the correct year, contributor name and creation date. Header formatting may be adapted to the file type, but the licence and additional terms must remain unchanged.

All contributions must be compatible with the project's licence.

## CHANGELOG

Every commit containing code changes must include one new entry at the top of that repository's `CHANGELOG.md`.

Each entry must cover all changes included in the commit. Line numbers must reflect the files at the time of the commit.

Use the following format:

```markdown
################################YYYY-MM-DD name branch################################

## Short title

What changed. *Why:* the reason.

Lines changed:
- `path/to/file` — line numbers and what changed there

################################end of entry################################
```

## Security and Safety

- Preserve existing authentication, authorization and printer safety protections.
- Never expose or commit credentials, tokens or secrets.
- Dependencies and external services must be justified and compatible with the project.
- Anything installed by Printer Buddy on a user's machine must be controllable and removable by Printer Buddy.
- Updates must not require interactive password prompts or introduce unnecessary elevated privileges.
- Live printer testing requires the contributor's permission.

## Verification

- Changes should be tested where possible.
- For documentation, `python -m mkdocs build --strict` must pass.
- Tests must not be weakened or disabled simply to make changes pass.
- Clearly distinguish verified behaviour from untested behaviour.