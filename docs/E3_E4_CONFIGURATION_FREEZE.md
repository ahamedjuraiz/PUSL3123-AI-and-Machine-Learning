# E3/E4 configuration freeze — 4 December 2026

Status: FROZEN for development training only.

Group agreement reported by Juraiz on 2026-12-04 in the project conversation ('group agreed'), referring to the immediately preceding recommended E3/E4 protocol. No separate signed minutes supplied. No module-leader confirmation of E4 baseline reuse recorded; retain six separately trained labels. Official test release is not included.

- Approved by reported group agreement: Juraiz, Shamha, Amandi.
- Common baseline configuration: `configs/baseline.yaml` (unchanged); split ID `6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f`.
- E3: `configs/exercise3.yaml`; unchanged verified E2 reference, dropout-only and augmentation-only. No combined condition or extra sweep approved.
- E4: `configs/exercise4_width.yaml`, `configs/exercise4_depth.yaml`; six distinct labels, separately trained under identical common settings. No reuse of E2 results as E4 observations unless a later, explicitly recorded module-leader clarification and group amendment authorises it.
- Three run seeds (42, 123, 2026), ten fixed epochs, Adam 0.001, batch 128, earliest maximum validation accuracy, no change to split, normalisation or baseline architecture.
- Workload: E3 six new seed runs (60 epochs), E4 width nine (90 epochs), E4 depth nine (90 epochs); 24 new runs and 240 training epochs. E3 uses the existing verified E2 reference rather than training it again.
- Report mean/sample SD and paired seed differences against the relevant baseline. Record selected-checkpoint clean accuracy, full epoch curves and fixed-budget end-point metrics. E4: record parameter counts and measured training duration; record theoretical MACs per single 32×32 RGB forward pass for convolution and linear layers only (one multiply-accumulate = one MAC; exclude bias addition, ReLU and pooling). MACs are analytical estimates, not measured runtime or FLOPs.
- Exact configuration checks and CPU/synthetic preflights required before real training; record actual environments and deviations. Preserve original evidence.
- Held-out evaluation remains NOT RELEASED, including E1/E2. Separate recorded group release required after approved model selection and verified checkpoints. No official test evaluation for E4.

No experiment results are claimed by this freeze.
