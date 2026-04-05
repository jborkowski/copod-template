# Copod

Research bootstrap template: **local Apple Silicon ([mlx-tune](https://github.com/ARahim3/mlx-tune))** for fast iteration, **RunPod + Unsloth (CUDA)** for full training—same notebooks, one import switch (`mlx_tune` vs `unsloth`).

## New project from this template

1. Publish this repo to GitHub, then enable **Template repository** under **Settings → General** ([docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-template-repository)).
2. For each study: **Use this template** on GitHub, or  
   `gh repo create my-study --template <owner>/copod --private`
3. Clone your new repo and follow **[TEMPLATE.md](TEMPLATE.md)**.

## Mac quick start (Apple Silicon, [uv](https://docs.astral.sh/uv/getting-started/installation/))

No manual `python -m venv` / `activate` — uv owns `.venv` under this repo.

```bash
cd copod   # your clone
cp .env.example .env          # add HF_TOKEN (and optional keys)
cp config.local.yaml.example config.local.yaml   # optional: model / dataset / Hub ids
uv sync                       # install locked deps into .venv
uv run jupyter lab            # opens JupyterLab; use notebooks/00_template_unsloth.ipynb
```

Hub scripts use the same env: `uv run python scripts/download_dataset_subset.py` (swap script name as needed).

`uv run` loads a project **`.env`** automatically when present (same vars as [docs/SECRETS.md](docs/SECRETS.md)). Set **`IMPORT_MLX = True`** in the template notebook.

**LSP:** Notebooks get language features from **jupyterlab-lsp** + **python-lsp-server** (declared in [pyproject.toml](pyproject.toml), installed by `uv sync`). Editing `.py` in Cursor uses the editor’s own Python analysis (e.g. Pylance), not those packages.

**Audio (TTS/STT) with mlx-tune:** `uv add 'mlx-tune[audio]'` then `uv lock` (and install `ffmpeg` per [mlx-tune](https://github.com/ARahim3/mlx-tune)).

## Layout

| Path | Purpose |
|------|---------|
| [pyproject.toml](pyproject.toml) + [uv.lock](uv.lock) | **Mac:** `uv sync` / `uv run …` (locked mlx-tune stack + JupyterLab) |
| [notebooks/00_template_unsloth.ipynb](notebooks/00_template_unsloth.ipynb) | Notebook shell: MLX vs CUDA import switch |
| [requirements-cuda.txt](requirements-cuda.txt) | RunPod / Colab / CUDA Jupyter |
| [requirements-mlx.txt](requirements-mlx.txt) | Optional **pip** fallback for Mac (prefer uv + lockfile) |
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
