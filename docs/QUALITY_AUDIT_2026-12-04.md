# Mid-project quality audit — 2026-12-04
Basis: assessment brief printed pages 4–7, shared protocol, tracked records, source inspection, recorded baseline outputs. This is not a submission certification.

| Gate | Status | Evidence / corrective action |
|---|---|---|
| Official CIFAR-10 partition and training-only normalisation | PASS (recorded execution) | Shared split and observed preprocessing; no reported official test evaluation. |
| E1/E2 trainable layer counts and comparable settings | PASS (pilot and E1 approved run) | MLP 3 linear layers; CNN 2 convolutional + 1 linear layer. Both matched pilots; E2 three-seed run pending verification. |
| E1 approved seed training | PASS | PR #10, 30 epochs, 3 checkpoint hashes verified by Drive provider metadata. |
| E1 approval provenance | PASS (recovered) | PR #10 approval_recovered.json; exact canonical SHA-256 matches run hash. Original export unchanged. |
| E1–E3 held-out evaluation | NOT CHECKED | No official test runs yet. New src/heldout_baseline.py implements baseline-only evaluation without fitting; release and runtime tests pending. E3 needs a matching evaluation path for its model/transform conditions. |
| E3 independent conditions | FAIL (definition incomplete, not experimental failure) | Record dropout site/rate and augmentation-only transforms before runs. Amandi confirms access and progress. |
| E4 six variations | FAIL (definition incomplete, not experimental failure) | Record 3 widths and 3 depths, with all six labelled entries and parameter counts; verify identical shared conditions. |
| Environment and reproducibility | NOT CHECKED | docs/REPRODUCTION_ENVIRONMENT.md distinguishes observed Colab environments from historical install pins. Test clean ZIP before submission. |
| Report content/presentation | NOT CHECKED | Final metrics, analytical discussion, literature, consistent tables/figures, 3,000-word count and final PDF required. |
| Contributions | In progress | Confirm actual contribution rows with each member. No inference from commit counts. |
| Academic referencing | NOT CHECKED | Confirm required style and deadline; preserve group-reported module leader amendment; verify sources and report claims. |
| Final ZIP | NOT CHECKED | Exactly four appropriately named exercise notebooks, shared modules, dependencies, reproduction instructions and accessible evidence. Remove redundant giant embedded development snapshots from submission copies only after clean execution; preserve Git history. |

## Proposed E3/E4 condition design (not approved)
E3: unchanged E2 reference, dropout-only after flattening and before classifier (candidate p=0.5), augmentation-only RandomCrop(32, padding=4) and RandomHorizontalFlip(p=0.5) before ToTensor and training-fitted normalisation. No augmentation on validation/test, no dropout in evaluation. Amandi decides/records rates/transforms with the group; no combined condition replaces independent comparisons.

E4 width candidate channels: (16,32), (32,64), (64,128), same two convolutions, kernel/stride/padding, ReLU, pooling and classifier policy. Analytical trainable counts 25,578; 60,362; 157,578 respectively (verify in PyTorch). Width changes both convolutional and classifier capacity; discuss this rather than attributing all changes to convolution alone.
E4 depth candidate: 2, 3, 4 convolutions plus one classifier (3, 4, 5 trainable layers), preserve first 32-channel stage and second 64-channel stage, add stride-1 3x3 64-to-64 convolution/ReLU before second pooling; keep exactly two 2x2 pooling operations and unchanged classifier input. Shamha and group confirm exact architectures. Label all six width/depth variations explicitly; if baseline reuse is permitted and exact config/seed/evidence match, cite the same baseline run IDs in both comparisons, do not count reused observations as independent. If uncertain, run all six labels separately under matching seeds. For E4 report validation accuracy, train loss, parameter count, learning curves/complexity; official test accuracy not required by E4 brief. Freeze choices before any official test access.

## Analysis controls
Report selected-checkpoint clean training accuracy and test accuracy for E1–E3. Separately report training loss collected during optimisation, full mean epoch curves and fixed-budget end-point metrics when comparing convergence; selected epochs can differ across seeds. For E3 distinguish stochastic augmented training metrics from deterministic clean training evaluation. Use sample SD (n=3), not confidence intervals or claims of significance. Three seeds share one split, so they do not estimate independent dataset variability. Do not tune E1 for its lower validation accuracy; preserve the fixed baseline and analyse overfitting. Test results remain missing, not zero.

## Acceptance / next owner
Juraiz: run synthetic audit preflight, verify and merge corrections, then propose width definitions. Shamha: verify E2 approved training and depth design. Amandi: confirm access and independent E3 design. All: record exact choices and explicit held-out release before test evaluation. No training settings changed by this audit.

## Follow-up — 2026-12-04
- Reopened original assessment brief pp. 4–6 and marking scheme p. 7. Exact requirement: evaluate performance for all six variations of width and depth. Baseline reuse is not expressly authorised. Proposed separate labelled runs; group decision pending. The supplied PDF specifies neither a calendar deadline nor a referencing style; obtain from DLE/module leader. No assumption of a referencing variant.
- PRs #10, #12, #13 and #14 merged. Both approved baseline training runs verified; 23/23 integrated tests passed in the audit notebook. PR #14 is a depth proposal, not training approval. All three proposed width architectures verified in an independent CPU probe using exact CNN source blob 11df0bde04816923eb9c76684fbe1e0fd7d63509, Python 3.13.5 and torch 2.10.0+cpu: forward/feature shape, layer count, parameter counts 25578/60362/157578, finite gradients and Adam update PASS. New full width notebook preflight still unexecuted; do not report synthetic results.
- Six verified baseline seed records now consolidated separately in results/training/verified_baseline_runs.csv. Final experiment register deliberately remains header-only until final evaluation/verified E4 results. Keep test metrics blank, not zero.
- E3 access/condition approval and E4 specific approval remain open. No final test or clean ZIP execution claimed. Do not enable held-out release until all conditions fixed.
