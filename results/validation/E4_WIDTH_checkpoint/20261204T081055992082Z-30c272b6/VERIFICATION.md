# Independent width checkpoint restoration — 4 December 2026

Owner: Juraiz. Run 20261204T081055992082Z-30c272b6. Executed notebook commit cf3eff2cef47aa8e065163db5a8cecf01143f111; only executable change from prepared revision 80200ea3e598c64d2ca7502191fe60d9562e1950 was Drive remount with longer timeout. [Original private audit folder](https://drive.google.com/drive/folders/1OZnZ5RLhaEKXjI3Yz-Zk2mVMSl-zxxPF).

- PASS: seven completed cells, 18 pinned source files, frozen decision, matching Tesla T4/CUDA 13.0 and all six package versions; zero package differences.
- PASS: 46/46 original training file hashes and 9/9 selected checkpoint records verified; training-only data reconstruction, identical split and normalisation. Original files unchanged after evaluation.
- PASS: 9/9 strict checkpoint restorations; each evaluated on 5,000 validation and 45,000 clean training images. All recorded validation accuracy, validation loss and clean-training accuracy deltas exactly zero. Restored clean-training loss is a new recorded observation rather than an original metric comparison.
- PASS: 14/14 audit output SHA-256 values matched the audit manifest using Drive provider metadata; 15 files including the manifest listed. Retrieved restoration CSV has all nine passing rows. Original evidence remains in private Drive; no access changes made.
- No training or official test access. No further width GPU run required. Final combined E4 notebook, report placement and group approval remain pending.
