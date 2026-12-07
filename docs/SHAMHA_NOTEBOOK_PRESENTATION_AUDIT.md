# E1/E2/E4 notebook presentation audit — 7 December 2026

Owner: Shamha (E2/E4 depth and integration); Juraiz review requested for E1/E4 width; Amandi cross-review. Base `07c918af1d6c8d0ea1a17086e19411e54550c315`. Scope is presentation only. No new model, dataset, training, evaluation, result or release changes. Preserve historic notebooks/evidence and original execution modes.

Each notebook has five additional Markdown cells: execution guide/source map, exact dataset preparation excerpts, complete relevant model source (E4 also both frozen YAMLs), training/selection excerpts and evaluation excerpts. Extracted directly from the original pinned source payload, not rewritten implementations. The original executable cells and their order, source, outputs, execution counts and metadata are unchanged. Original Markdown text is unchanged. The added code fences are inspection-only; the original verified source snapshots remain the executed implementation. Existing IDs preserved; missing/invalid IDs normalised; nbformat minor brought to 5. The actual test evaluation remains guarded and must not be repeated for packaging. Keep readable `src/`, `configs/`, `tests/`, dependency and README files in the final package.

| Exercise | Original code cells preserved | New Markdown cells | Repaired IDs | Final cells |
|---|---:|---:|---:|---:|
| E1 | 7 | 5 | 2 | 19 |
| E2 | 15 | 5 | 23 | 28 |
| E4 | 6 | 5 | 0 | 18 |

Static source/metadata/output equality and unique valid IDs verified against original GitHub inputs. No new runtime execution claimed. Original V4 six-case audit applies to unchanged executable cells, not a fresh run of these revised notebook files. Full clean-extracted four-notebook audit remains required. Do not remove candidate wording before final approval.

Tracker handover: PR #49 is already updating PROJECT_STATUS.md and CONTRIBUTIONS.md; avoid concurrent edits. Proposed add to ML-009: E1/E2/E4 presentation refinement implemented, exact code/outputs retained, 25 missing IDs normalised, reviewer approval and final extracted eight-mode audit pending. Record actual Shamha integration work after review. E3 acceptance progress and notebook consolidation tracked separately; do not change E3 or repeat inference.
