# PUSL3123 — Neural network experiments on CIFAR-10

**Audit candidate — not yet approved for submission.** Final approval requires a clean execution audit of this exact archive and documented group confirmation.

## 1. Notebook order

| Exercise | Notebook | Focus |
|---|---|---|
| 1 | `notebooks/Exercise_1_MLP_Submission.ipynb` | Three-layer MLP |
| 2 | `notebooks/Exercise_2_CNN_Portable.ipynb` | Three-layer CNN and MLP comparison |
| 3 | `notebooks/Exercise_3_Regularisation.ipynb` | Independent dropout and augmentation |
| 4 | `notebooks/Exercise_4_Width_and_Depth.ipynb` | Three widths and three depths |

The notebooks introduce the dataset, models and training/evaluation implementation before interpreting the recorded results. The complete shared code is in `src/`; settings and the fixed split are in `configs/`.

## 2. Run the notebooks

First verify the archive using section 4. Use Python 3.13 and the common CPU dependency pins. Open each notebook from the extracted package root using the installed kernel.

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

| Mode | Purpose |
|---|---|
| `reproduce_results` (default) | Regenerate the original reported tables and figures from verified evidence; no new formal inference or training. |
| `preflight` | Run synthetic training and implementation checks. Synthetic results are not formal experiment measurements. |
| `train` | Optional new development training using the official archive and matched GPU environment; explicit training safeguards apply. |
| `evaluate` | E1/E2: guarded original-checkpoint evaluation, requiring separately documented new authorisation. E3: replay accepted evidence only. E4 has no test mode. |

Set the mode in the first executable cell and run all cells in a fresh kernel. Use a separate kernel for each mode. Default and preflight modes need no private Drive or GitHub credentials. E3 uses the local extracted package. Keep outputs outside the archive.

Optional formal reproduction uses the official CIFAR-10 archive (https://www.cs.toronto.edu/~kriz/cifar.html) and the GPU environment in `requirements-colab-observed.txt`. E3 requires separately approved new-campaign and provenance inputs. Do not repeat official inference for packaging, overwrite original evidence or select models using test performance.

## 3. Original experimental evidence

Original E1/E2 bundles are under `checkpoints/`. The builder recognises the two separately verified E1 archive digests and independently checks the 23 original member hashes from the pinned notebook inventory; the historical and repackaged ZIP digests are not interchangeable. E3's six formal run archives and its original historical test export are preserved verbatim. The original E3 test export records that group approval was not verified at execution time; any later acceptance applies to reporting the existing evidence, not retroactive authorisation. The genuine decision and its hash must be reviewed separately. The historical protocol at `provenance/e3_frozen/EXPERIMENT_PROTOCOL.md` is byte-identical to the frozen training protocol; the root `EXPERIMENT_PROTOCOL.md` contains dated amendments. Never substitute one for the other in provenance checks. The exact 45,000/5,000/10,000 partitions and frozen seeds are unchanged. E4 never uses the official test partition.

## 4. Verify package integrity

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

## 5. Final audit

Record all eight execution results, independent output hashes, formal numerical comparisons, any deviations and the exact candidate ZIP hash. Audit the PDF separately: brief compliance, word count, report tables/figures/citations, contributions, and layout. Final group approval applies only to the exact audited deliverables. Do not label this candidate approved merely because a ZIP exists.

The E1/E2/E4 partial audit passed with Python 3.13.18, torch 2.10.0+cpu and torchvision 0.25.0+cpu. This does not replace the four-notebook clean-extracted audit. For Colab, use an isolated environment and standard IPython kernel rather than inherited extensions. Record pip check, actual versions, resolved dependencies and kernel smoke-test evidence. Run default and preflight modes in separate fresh kernels, compare code identity (only MODE changes), and retain execution counts, logs, status files and output hashes. Verify reported metrics and figures against the original evidence.
