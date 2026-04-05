# First clone checklist

Use this after creating a repo from the **GitHub template** (or copying `copod`).

- [ ] Rename the repo / set the GitHub description for this study.
- [ ] `cp .env.example .env` and set **`HF_TOKEN`** (and optional **`WANDB_API_KEY`**).
- [ ] `cp config.local.yaml.example config.local.yaml` and set **model id**, **dataset id**, **Hub output repo**.
- [ ] Create a **private model repo** on Hugging Face (or dataset repo) for artifacts if needed.
- [ ] Local Mac: `python -m venv .venv && source .venv/bin/activate` then `pip install -r requirements-mlx.txt` and install **Unsloth-MLX** per [Unsloth MLX docs](https://docs.unsloth.ai/get-started/installing-mlx).
- [ ] RunPod: `pip install -r requirements-cuda.txt` (use a CUDA-capable image); set pod **secrets** to mirror `.env` keys.
- [ ] Open `notebooks/00_template_unsloth.ipynb`, set **`IMPORT_MLX = True`** on Mac and **`False`** on GPU.
- [ ] Run a **tiny** subset (1–2 epochs) locally, then full run on RunPod; **upload checkpoints** and **stop the pod** when done.
