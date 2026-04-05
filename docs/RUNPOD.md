# RunPod Jupyter workflow

Use RunPod for **CUDA training** (e.g. full **GRPO** runs) with pay-as-you-go GPUs. Keep **Mac + MLX** for tiny smoke tests only.

## One-time

1. Create a [RunPod](https://www.runpod.io/) account and add billing.
2. Prefer a template with **CUDA**, **Python 3.10+**, and **JupyterLab** exposed on port **8888** (or start Jupyter yourself).

## Each training session

1. **Spawn a pod** with enough VRAM for your model (e.g. RTX 4090 for many 7B jobs; A100 if you need more headroom).
2. **Secrets / environment:** set the same variables you use locally ([SECRETS.md](SECRETS.md)), especially **`HF_TOKEN`** and optional **`WANDB_API_KEY`**.
3. **Clone this repo** (the project you created from the template, not necessarily named `copod`):

   ```bash
   git clone https://github.com/YOU/YOUR-REPO.git
   cd YOUR-REPO
   ```

4. **Install CUDA dependencies:**

   ```bash
   pip install -r requirements-cuda.txt
   ```

   If the default **PyTorch** wheel is CPU-only on your image, install a **CUDA build** from [pytorch.org](https://pytorch.org/) first, then re-run `pip install -r requirements-cuda.txt`.

5. Open **JupyterLab**, set **`IMPORT_MLX = False`** in [notebooks/00_template_unsloth.ipynb](../notebooks/00_template_unsloth.ipynb), and run training.
6. **Upload artifacts** to the Hub (example):

   ```bash
   python scripts/sync_to_hub.py --local-dir ./outputs/my-run --repo-id YOUR_USER/YOUR_MODEL_REPO --private
   ```

7. **Stop or terminate the pod** when finished so you are not billed for idle GPU time.

## Network volume (optional)

Attach a RunPod **network volume** for fast local scratch during the job. Treat it as **ephemeral**: **sync checkpoints to Hugging Face Hub** (or S3) before deleting the pod.

## CLI shortcut (GitHub template)

If the canonical template lives at `OWNER/copod`:

```bash
gh repo create my-study --template OWNER/copod --private
```
