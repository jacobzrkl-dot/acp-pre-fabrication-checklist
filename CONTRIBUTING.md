# Contributing

Contributions should make the toolkit easier to use for ACP project coordination without turning it into product promotion or project approval.

## Suitable contributions

- Correct an unclear field, handoff or project-stage boundary.
- Improve a blank record or the hypothetical worked example.
- Add a validation check that protects the shared Core Record.
- Fix a broken relative link, spelling issue or inaccessible diagram label.

## Boundaries

- Do not include customer names, live project records, personal information or confidential documents.
- Do not add unsupported product, test, certification, code-compliance or performance claims.
- Do not present a checklist as engineering approval, an installation certificate or a substitute for project-specific instructions.
- Do not add promotional links, paid-placement requests or exact-match SEO anchors.
- Keep examples explicitly hypothetical.

## Before opening a pull request

1. Keep one practical change per pull request.
2. Explain the project stage and reader problem the change addresses.
3. Run:

   ```text
   python scripts/validate_toolkit.py
   ```

4. Confirm that relative links resolve and that the shared field IDs remain unchanged unless the proposal intentionally updates every Adapter.

By contributing, you confirm that you have the right to submit the material, that it contains no confidential project information, and that your contribution may be distributed under the repository's CC BY 4.0 licence.
