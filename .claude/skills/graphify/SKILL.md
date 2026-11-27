---
name: graphify
description: Build or query a repository knowledge graph using the external Graphify CLI when explicitly requested; not necessary for this small MVP project.
disable-model-invocation: true
---

# Graphify — optional, requires installed CLI

This is a thin, Windows-friendly adaptation of the user-provided `graphify-8.zip` skill. It does not include a CLI or make automatic network changes. Source upstream skill is saved as `reference/ORIGINAL_SKILL.md`.

Only run when the user explicitly asks for `/graphify`, a project knowledge graph, or graph queries.

1. If the repository is small and question can be answered with direct file inspection, say that is cheaper and do not build a graph without user consent.
2. Check `graphify --help` or `Get-Command graphify` (Windows PowerShell). If absent, **do not install automatically**. State that Graphify CLI is a separate prerequisite. Upstream README suggests `uv tool install graphifyy` followed by `graphify install` (installation only after user consent).
3. If existing `graphify-out/graph.json` is current, prefer querying it instead of rebuilding; never assume index is fresh.
4. If installed and user requested graph generation, run `graphify . --no-viz` on a small source-only selection where supported; honor the user's requested output and limit scope. A full graph can take time/resources.
5. For queries, use `graphify query "..." --budget 1500` when supported by installed version; otherwise use local targeted text/file search.
6. Never auto-upload code to a cloud service or install hooks, telemetry, MCP servers or Python dependencies. Report commands actually run and outputs actually observed.

For the exact upstream commands and advanced workflows, consult `reference/ORIGINAL_SKILL.md` only when needed.
