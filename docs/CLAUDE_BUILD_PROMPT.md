# Claude prompt to build the final project

You are a senior ML engineer. Build **ForensicSketch — Prompt-Based AI Facial Composite Generator** end-to-end.

Goal: natural-language facial description -> deterministic NLP parser -> 40 CelebA attributes -> 128x128 Conditional GAN -> 5 synthetic candidate faces -> user selection -> VAE latent refinement/variations -> SQLite case -> PDF report.

Example input: “Young male with black wavy hair, thick eyebrows, eyeglasses, short beard, oval face and a slight smile.”

Use Python 3.10+, PyTorch, torchvision, NumPy, pandas, Pillow, OpenCV, Gradio, SQLite, ReportLab, PyYAML. Target Google Colab T4.

Dataset: CelebA, 202,599 images, 40 attributes. Do not bundle the full dataset; provide authorized download/setup instructions and verify the 40 attribute names.

Implement a real cGAN: 128 latent dimensions, 40-D conditioning, 128x128 output, discriminator validity head + 40-attribute head, adversarial BCE plus attribute-consistency loss, checkpointing, generated sample grids and training curves.

Implement a real VAE: 128x128 encoder/decoder, latent 128, mu/logvar, reparameterization, reconstruction + KL loss, checkpointing, and integrate it into candidate refinement/variation generation rather than leaving it unused.

Implement the prompt parser with supported phrase-to-CelebA mappings and show detected attributes. Do not claim unsupported natural-language details are accurately represented if CelebA does not contain them.

Build a professional dark Gradio UI with prompt box, examples, Generate, 5 candidates, selection, refinement/variation controls, case history, Save Case, PDF Report and a clear academic disclaimer. Do not expose the 40 attributes as the primary input.

Create:
ForensicSketch/
 app/
 models/
 data/
 scripts/
 checkpoints/
 outputs/
 reports/
 tests/
 config/
 docs/
 notebooks/
 requirements.txt
 README.md
 USER_MANUAL.md
 run.py

Create a complete Colab notebook `notebooks/ForensicSketch_Final_Colab.ipynb` with GPU check, installs, dataset setup, verification, DataLoader, visualization, cGAN training, VAE training, prompt parsing, generation, UI and `demo.launch(share=True)`. Include quick-test mode before full training.

Add robust errors for missing dataset/checkpoint/CUDA and tests for imports, parser, forward passes, DB and PDF.

Do not implement face identification, suspect matching, face recognition, crime-scene analysis, or forensic certainty. This is an academic synthetic-face generation prototype.

Return all source files, notebook, README, manual, requirements, configuration, tests, and deployment instructions. Test the code before declaring it complete. Clearly distinguish implemented code from items requiring model training.
