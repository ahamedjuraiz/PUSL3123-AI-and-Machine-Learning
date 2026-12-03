# Exercise 4 — width proposal and six-condition coordination
Owner: Juraiz. Status: proposed. Brief (printed p. 5) explicitly requires three increasing widths, three depths, performance for all six variations, consistent settings, validation accuracy, training loss, parameter counts, plots and critical discussion. No explicit permission to reuse baseline observations. Conservative recommendation: execute all six labelled variations as distinct conditions (18 seed runs total; 180 epochs), pending group decision. If reuse is explicitly accepted, report identical reference run IDs and do not represent them as independent repeats.

| ID | Channels | Conv layers | Trainable layers | Parameters |
|---|---|---:|---:|---:|
| E4-W16 | 16,32 | 2 | 3 | 25,578 |
| E4-W32 | 32,64 | 2 | 3 | 60,362 |
| E4-W64 | 64,128 | 2 | 3 | 157,578 |
| E4-D2 | 32,64 | 2 | 3 | 60,362 |
| E4-D3 | 32,64,64 | 3 | 4 | 97,290 |
| E4-D4 | 32,64,64,64 | 4 | 5 | 134,218 |

The width conditions use unchanged BaselineCNN(channels=...). The depth proposal merged in PR #14 remains proposed. Keep kernel size, padding, stride, pooling, ReLU, classifier outputs, split, data preprocessing, seeds, Adam, learning rate, batch size and budget fixed. Increasing width also changes the classifier input size: parameter count is (27+1)c1 + (9c1+1)c2 + (64c2+1)10. Do not attribute all differences to convolution capacity alone. No test evaluation in E4; compare selected validation accuracy and selected training loss, plus fixed epoch-10 loss and full learning curves. All theoretical counts must be runtime checked. 
   
The preflight notebook exercises the same training/export pipeline on synthetic tensors; real-data mode requires recorded group approval of the exact three widths and separate-run policy. It writes independent seed histories, selected checkpoints and plots; outputs from preflight are not report evidence. Coordinate final Exercise 4 notebook with Shamha: include both width and depth, not a fifth submission notebook. No group approval or formal width results claimed.

Independent architecture check: exact src/models/cnn.py blob 11df0bde04816923eb9c76684fbe1e0fd7d63509, Python 3.13.5 and torch 2.10.0+cpu, two synthetic images and Adam optimiser. All three configurations passed output/feature shape, layer count, parameter count, finite gradients and first-layer weight update. Integrated notebook preflight and real training remain unexecuted.
