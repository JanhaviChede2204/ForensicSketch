# ForensicSketch User Manual

## Goal
Type a natural-language description of a synthetic person's facial appearance. The parser converts supported phrases into CelebA attributes, the cGAN generates candidates, and the VAE is used for latent refinement.

Example:
`Young male with black wavy hair, eyeglasses, short beard and a slight smile.`

## Google Colab demo
1. Open the complete notebook in `notebooks/ForensicSketch_Final_Colab.ipynb` after the build is completed.
2. Runtime → Change runtime type → T4 GPU.
3. Run setup and dataset cells.
4. Train the cGAN and VAE or load completed checkpoints.
5. Launch the Gradio cell using `demo.launch(share=True)`.
6. Open the generated `gradio.live` URL.
7. Enter a prompt, generate candidates, select/refine, save the case, and create the PDF.

## Local
`pip install -r requirements.txt`
then `python run.py`.

## Dataset
Expected:
data/raw/celeba/
  img_align_celeba/
  list_attr_celeba.txt

The full CelebA dataset is not bundled in this ZIP. Use an authorized download and follow its terms.

## Guide demonstration
Before the meeting, complete training or load trained checkpoints and verify generated samples. Do not train live unless necessary. Prepare 2–3 prompts and demonstrate generation, selection/refinement, case saving, and PDF report generation.

## Troubleshooting
- Missing checkpoint: train the cGAN first.
- CUDA unavailable: enable a GPU in Colab.
- Dataset missing: verify the two expected paths above.
- Poor faces: continue training and inspect checkpoints; a GAN can run while still producing poor images.

Do not claim suspect identification or forensic certainty.
