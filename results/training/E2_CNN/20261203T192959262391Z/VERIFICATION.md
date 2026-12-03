# Approved E2 CNN training — verification

Run `20261203T192959262391Z`; training complete, test pending. [Executed notebook](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/blob/751cf316727a7410cb837ff206ed281bcc4d177f/notebooks/Exercise_2_CNN_Final.ipynb); [original private Drive folder](https://drive.google.com/drive/folders/1qcsO7V2CQ_WtDLF4V-loC2t0OgSZLL6t). No sharing permissions changed.

- Frozen source e0aba309c0e2a5e5810b4a2482bda7c1f295e1e7, exact split 6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f, seed 42/123/2026, 10 epochs each, Adam 0.001, batch 128, no regularisation. 17 source files and 20 tests passed; T4 GPU; PyYAML version differs from pilot (6.0.4 vs 6.0.3). All nine executable cells unchanged.
- All 25 manifest-listed objects verified against Drive provider SHA-256 metadata. Downloaded approval.json, configuration.json, frozen_common.json, selection_manifest.json and run_summary.json also hashed independently. Canonical approval digest 1c95ab42f9b6b5a86059e2e8ed847510e13f3b209d33f66d96d8e7a210df8d8e matches selection and run summary; approval common config matches configuration and frozen_common; release false. Checkpoint hashes agree with selection manifest, not independently deserialised/evaluated. Full original JSON, PNG/SVG, history and checkpoint artefacts remain in Drive.
- The CSVs copied here are read from Drive. Verified 30 epochs, per-seed earliest maximum validation accuracy selection, selected loss and accuracy against histories represented in CSV, all aggregate means/sample SD recomputed. Selected epochs 10, 10, 7; mean validation accuracy 71.68 ± 0.72 pp; clean training 83.38074 ± 2.92605 pp; 60,362 parameters. Test and train–test gap fields empty. These are training-stage results, not final held-out metrics.

Checkpoint SHA-256 (selection manifest):
- seed 42: 10961898860c5411c5e50061ad7266d8c52648ce4fc4d425ef06c221007774b1
- seed 123: b97955148f0b5f42f54d6fd78a1742faf54f9b44a58772963200794d43e8c22e
- seed 2026: 7504fb9c5f7849de1f0a8c9bc1fdbdcc84ea66947de822caa935a897dfdb62bb

Do not retrain to obtain test results; use verified checkpoints via the separately approved evaluation workflow. Formal experiment ledger remains unchanged until held-out release and verification.
