# 0.10.0

This release adds three design checks: read the static opening without the
brief, remove competing content without hiding decision-critical terms, and
verify the real effect of a control alongside its visible feedback. The
evaluation rubric adds a comparison against 0.9.0. The comparison is a test
plan, not a measured result.

## 0.9.0

The workflow now exercises browser history where navigation matters, and tests the crowded state with meaningful labels. It separates visual checks, automated assertions and spoken feedback verification. For a refinement, use the approved version as the baseline and keep only changes that improve it.

## Package boundaries

- The repository ships a skill folder with instructions, references and optional offline helpers. It includes no MCP server, credentials, tracking, hosting, or paid integration.
- The chat download includes a single Markdown guide. The chat ZIP wraps it with a short start note. It is not an installer.
- The plugin ZIP is a skills-only package with no account binding. Packaging is checked locally; catalog submission, hosted installation, and other clients' behavior are not certified.
- The demonstration is fictional. Passing the checks does not establish a cross-model ranking or conformance to accessibility standards.
