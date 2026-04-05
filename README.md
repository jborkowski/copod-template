# Copod

Research bootstrap template: **local Apple Silicon ([mlx-tune](https://github.com/ARahim3/mlx-tune))** for fast iteration, **RunPod + Unsloth (CUDA)** for full training—same notebooks, one import switch (`mlx_tune` vs `unsloth`).

## New project from this template

1. Publish this repo to GitHub, then enable **Template repository** under **Settings → General** ([docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-template-repository)).
2. For each study: **Use this template** on GitHub, or  
   `gh repo create my-study --template <owner>/copod --private`
3. Clone your new repo and follow **[TEMPLATE.md](TEMPLATE.md)**.

## Layout

| Path | Purpose |
|------|---------|
| [notebooks/00_template_unsloth.ipynb](notebooks/00_template_unsloth.ipynb) | Notebook shell: optional `pip` cell, MLX vs CUDA import switch |
| [requirements-cuda.txt](requirements-cuda.txt) | RunPod / Colab / CUDA Jupyter |
| [requirements-mlx.txt](requirements-mlx.txt) | Mac MLX dev via **mlx-tune** (no `bitsandbytes`) |
| [scripts/](scripts/) | Hub upload/download helpers |
| [docs/](docs/) | RunPod, storage, secrets, TRL cheat sheet |
| [GLOSSARY.md](GLOSSARY.md) | Abbreviations + setup checklist |

## Docs

- [docs/RUNPOD.md](docs/RUNPOD.md) — GPU Jupyter on RunPod
- [docs/STORAGE.md](docs/STORAGE.md) — Hub, HF Spaces buckets, S3, RunPod volumes
- [docs/SECRETS.md](docs/SECRETS.md) — env vars vs Kaggle / Colab / HF Spaces
- [docs/CHEATSHEET.md](docs/CHEATSHEET.md) — TRL snippets (SFT, DPO, GRPO, …)

## Secrets

Use **environment variables** everywhere: **`HF_TOKEN`**, optional **`WANDB_API_KEY`**, **`AWS_*`**. See [docs/SECRETS.md](docs/SECRETS.md). Copy [.env.example](.env.example) → `.env` locally (never commit `.env`).

## License

Template: add your own `LICENSE` when you publish a derived project.
