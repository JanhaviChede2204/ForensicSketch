# ForensicSketch — Prompt-Based AI Facial Composite Generator .🤖

Academic prototype in development.

Core workflow:
Natural-language description → prompt parser → 40-dimensional CelebA attribute vector → Conditional GAN → candidate faces → VAE refinement → case/report management.

This is a synthetic-face academic prototype. It does not identify real people or provide forensic certainty.

## Run
1. Use Python 3.10+; Google Colab T4 is recommended for training.
2. `pip install -r requirements.txt`
3. Obtain CelebA through an authorized source and place it under `data/raw/celeba/`.
4. Run training scripts / the complete Colab notebook.
5. Launch with `python run.py`.

The full CelebA dataset and trained weights are intentionally not bundled because of size and dataset terms. See `USER_MANUAL.md`.
