---
name: impeccable
description: Use only when the user explicitly wants to create, improve, or review the Streamlit UI, visual hierarchy, layout, readability, accessibility, or error states of the license plate recognition app.
---

# Impeccable — Streamlit UI, offline lightweight adaptation

Adapted from the user-provided `impeccable-main.zip` Claude-specific skill.
Original reference files included locally in `reference/`; no binary launcher or hooks are installed.

1. Inspect `frontend/app.py`, actual UI state, and concrete request first; preserve the image-processing pipeline and working functionality.
2. For new app UI, read `reference/operate.md` and `reference/layout.md`; for tweaks, read only the reference matching the requested change; for final small polish read `reference/polish.md`. Read `reference/craft-floor.md` just before editing UI.
3. This is an **Operate** surface (task-oriented tool): emphasize simple navigation, readable stages (original image / detection / crop / preprocessing / OCR), controls with meaningful defaults, actionable errors, and accessible contrast.
4. Prefer built-in Streamlit components. Do not add CSS frameworks, images, downloads, complex animations, or dependencies just to decorate.
5. Preserve performance: cache heavy OCR/model loading with Streamlit cache facilities if appropriate; never recompute models on every widget update unless necessary.
6. Verify by running the app if possible; if rendered visual inspection is unavailable, say so rather than inventing screenshots.
7. Stop when the requested UI goal is complete; skip a full redesign, hooks, browser automation and unrelated improvements.

Manual invocation: `/impeccable` or `/impeccable polish frontend/app.py`. For full advanced upstream features, install the official distribution separately after reviewing its script and download behavior.
