# Matched E1/E2 development comparison — verification

Date: 2026-12-04. Source revision `c9381e1e1cca28d03c99b0a775a1351e0af93dfc`; saved E2 evaluation-only notebook `a5f5fc390f0b3220c15822e89f0c8cf0ce1896b8` (PR #18). Official test partition not accessed.

## Numeric checks — PASS
Recomputed means and sample SD from all 60 epoch rows and six selected checkpoint rows in the four original CSVs. Confirmed three seeds per model, epochs 1–10 per seed, earliest maximum validation-accuracy selection, selected train and validation losses, parameter counts, empty test fields. Verified 20 epoch comparison rows and two summary rows. All 670 numerical/coordinate checks passed (absolute tolerance 1e-10), including all four curves and upper/lower sample SD polygon vertices for both figures.

| Metric | MLP | CNN |
|---|---:|---:|
| Validation accuracy (%) | 52.8266666667 | 71.68 |
| Clean training accuracy (%) | 73.462962963 | 83.380740741 |
| Train–validation gap (pp) | 20.636296296 | 11.700740741 |
| Parameters | 1707274 | 60362 |

Validation advantage 18.8533333333 pp; parameter reduction 96.46%. Gaps are development gaps, not train–test gaps.

## Figure and script checks — PASS
Both committed SVGs were reconstructed from the checked comparison table with byte-identical Git object hashes: matched_loss.svg c4bb774620e270a39fbefd5044f962b43e9d4c36; matched_accuracy.svg 7b25ba83d0a7e591ae8a1ef448a3854e01d6d560. Rendered at original 850×445 dimensions with CairoSVG, inspected axes, labels, four legends, solid/dashed lines, common scales, uncertainty bands and absence of clipping. Bands are narrow/light in places; retain the caption and check legibility at final report size. Subtitle "validation only" means development comparison without official test results; training curves are included.

Regeneration script Git blob 5b08dddf9daeeda450c02109a15180f5f2c70853 executed in a temporary directory with Python 3.13.5 and matplotlib 3.10.8. Four input CSV copies match Git blob hashes: E1 epoch 351cdf01d8f7b6ee32498a1768fbf3cd722269dc, E1 selected 995f857988f8a71309dbef74ab5ca981aa0cc706, E2 epoch 2cdd8b798535be9a4c7c58f9eca29a127cd6d07e, E2 selected 7ec9e986c81c7ab38b8a9c59a09bbcfaea9d4e93. An initial manual transfer of E1 epoch CSV had a different blob hash; corrected via base64 transfer and re-ran. All 20 regenerated epoch rows agree within 1e-10; selected summaries agree to displayed precision with only floating-point rounding differences. Regenerated SVG/PNG variants are temporary, not replacements for committed SVGs. This tests comparison regeneration, not clean ML environment installation or the entire ZIP. The original E1 private Drive folder could not be accessed; comparison uses verified GitHub CSVs.

## Verify-only execution — PASS
Saved notebook four executed code cells, unchanged from prepared code. 19 pinned files, 23 tests in 5.43 s; 25 original artefacts checked; original selection digest 639f4d398bc859c8609351d238e6338473a03b6d60ff8e38bb3ee3fa149e8af6; seeds 42/123/2026; absent release rejected; held-out locked. Actual held-out branch unexecuted, not certified. No test metrics or formal result rows.

## Remaining gates
Actual group condition freeze/release, E1/E2 official test evaluation, report finalisation, final notebook consolidation and clean ZIP execution. No original training results modified.
