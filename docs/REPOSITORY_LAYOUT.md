# Planned repository layout
The setup branch contains tracking records only. Add actual directories and files as work is implemented; no placeholder notebooks or invented outputs.

- notebooks/Exercise_1_MLP.ipynb — Juraiz
- notebooks/Exercise_2_CNN.ipynb — Shamha
- notebooks/Exercise_3_Regularisation.ipynb — Amandi
- notebooks/Exercise_4_Width_Depth.ipynb — Juraiz and Shamha; coordinate integration
- src/ — shared data, models, training, evaluation and plotting utilities as required
- configs/ — versioned experiment settings
- tests/ — split, shape, metric and smoke tests
- results/ — recorded metrics and figures; large checkpoints stored separately with documented paths
- requirements.txt — verified dependency versions
- README.md — update with executable reproduction instructions when available

Use task branches and reviewed pull requests. Never commit credentials, downloaded datasets or large unnecessary binaries. Final ZIP must include all required code and dependencies and four cleanly executable notebooks.
