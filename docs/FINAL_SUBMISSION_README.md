# PUSL3123 — submission audit candidate

**Not approved for submission.** This archive is the candidate for the final clean-extraction audit. It contains exactly four exercise notebooks, shared source/tests/configs, the official fixed split and reviewed evidence. The builder's gate checks structure and hashes; it cannot authenticate an actual group decision. Final acceptance requires genuine documented approval and a successful audit of this exact candidate.

## Notebook order and evidence

1. `notebooks/Exercise_1_MLP_Submission.ipynb` — original MLP and official held-out replay.
2. `notebooks/Exercise_2_CNN_Portable.ipynb` — original CNN and matched official held-out replay.
3. `notebooks/Exercise_3_Regularisation.ipynb` — consolidated independent regularisation experiments and accepted existing held-out comparison.
4. `notebooks/Exercise_4_Width_and_Depth.ipynb` — six width/depth conditions; validation only.

Original E1/E2 bundles are under `checkpoints/`. The builder recognises the two separately verified E1 archive digests and independently checks the 23 original member hashes from the pinned notebook inventory; the historical and repackaged ZIP digests are not interchangeable. E3's six formal run archives and its original historical test export are preserved verbatim. The original E3 test export records that group approval was not verified at execution time; any later acceptance applies to reporting the existing evidence, not retroactive authorisation. The genuine decision and its hash must be reviewed separately. The historical protocol at `provenance/e3_frozen/EXPERIMENT_PROTOCOL.md` is byte-identical to the frozen training protocol; the root `EXPERIMENT_PROTOCOL.md` contains dated amendments. Never substitute one for the other in provenance checks. The exact 45,000/5,000/10,000 partitions and frozen seeds are unchanged. E4 never uses the official test partition.

## Verify before running

From the extracted package root, before creating outputs or environments:

```python
import hashlib, json
from pathlib import Path
root = Path.cwd()
m = json.loads((root/'sha256_manifest.json').read_text())
actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert actual == set(m) | {'sha256_manifest.json'}
assert all(hashlib.sha256((root/n).read_bytes()).hexdigest() == h for n,h in m.items())
print('Manifest PASS', len(m))
```

`package_status.json` records the reported source commit and both source and packaged notebook hashes. The builder normalises cell IDs and nbformat minor version in the package copy only; source code and output content are unchanged. Retain the source and candidate manifests.

## CPU execution

Use a fresh Python 3.13 environment and the common CPU dependency pins. The E1/E2/E4 partial audit passed with Python 3.13.18, torch 2.10.0+cpu and torchvision 0.25.0+cpu. Full four-notebook clean installation and execution are separate gates. On a regular machine:

```bash
python -m venv .venv
# Activate the environment: Linux/macOS . .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.10.0+cpu torchvision==0.25.0+cpu
python -m pip install -r requirements-portable-cpu.txt
python -m pip check
python -m ipykernel install --user --name pusl3123-cpu --display-name "PUSL3123 CPU"
python -m pytest -q
```

For Colab use a dedicated environment and standard isolated IPython kernel, not inherited Colab extensions. Retain pip check, actual versions, resolved dependencies and the kernel smoke-test record. The previously successful V4 recovery is an audit reference, not a substitute for rerunning the extracted candidate. On a fresh kernel for each notebook, run `reproduce_results` and then `preflight` in another fresh kernel. Run from the package root; preserve outputs in separate directories outside the archive. The default must reproduce accepted original metrics and figures without Drive, dataset upload or new inference; preflight uses synthetic inputs only. Compare exact code (only the intended MODE assignment differs), execution counts, logs, and exported status files and SHA-256 manifests. Validate all report figures and reported metrics against the reviewed original evidence.

Optional formal reproduction uses the separately obtained official CIFAR-10 archive and the observed GPU environment in `requirements-colab-observed.txt`. Match the recorded environment, preserve original results and follow explicit train guards. Do not execute archival evaluation notebooks, repeat official test inference or reselect checkpoints using test performance. For E3 the original existing test export is replayed only under the accepted decision. E4 is validation-only.

## Final gate

Record all eight execution results, independent output hashes, formal numerical comparisons, any deviations and the exact candidate ZIP hash. Audit the PDF separately: brief compliance, word count, report tables/figures/citations, contributions, and layout. Final group approval applies only to the exact audited deliverables. Do not label this candidate approved merely because a ZIP exists.
