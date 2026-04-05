# AGENTS.md

Research bootstrap: **Jupyter** with **Apple Silicon / [mlx-tune](https://github.com/ARahim3/mlx-tune)** (`mlx_tune`, Unsloth-compatible API) for fast iteration and **CUDA / RunPod** (`unsloth`) for full training—the same notebook pattern, toggled via `IMPORT_MLX` in `notebooks/00_template_unsloth.ipynb`.

**Stack:** Python 3.10+, split deps in `requirements-mlx.txt` (Mac; omits CUDA-only pieces like `bitsandbytes` in the usual flow) vs `requirements-cuda.txt` (GPU: TRL-oriented stack, `huggingface_hub`, `unsloth`); Hugging Face Hub + optional TRL patterns in `docs/CHEATSHEET.md`.

## Project map

- `notebooks/00_template_unsloth.ipynb` — template shell: optional pip cell, MLX vs CUDA import switch
- `requirements-mlx.txt` — Mac MLX via **mlx-tune** (PyPI); see [mlx-tune](https://github.com/ARahim3/mlx-tune)
- `requirements-cuda.txt` — RunPod / Colab / CUDA Jupyter
- `scripts/` — Hub handoff (`sync_to_hub.py`), small dataset exports (`download_dataset_subset.py`)
- `docs/` — RunPod, storage (`STORAGE.md`: Hub repos, HF Spaces buckets, tiers), secrets, TRL cheat sheet
- `TEMPLATE.md` — first-clone checklist after creating a repo from the GitHub template
- `GLOSSARY.md` — abbreviations and quick setup checklist
- `config.local.yaml.example` → copy to gitignored `config.local.yaml` for model/dataset/Hub repo IDs

<important if="you need to run commands to set up the environment, install dependencies, or use repo scripts">

| Command | What it does |
| --- | --- |
| `cp .env.example .env` | Local secrets scaffold (`HF_TOKEN`, optional `WANDB_API_KEY`, etc.) |
| `cp config.local.yaml.example config.local.yaml` | Per-study model, dataset, and Hub output repo IDs |
| `python -m venv .venv && source .venv/bin/activate` | Create and activate a venv (Mac/Linux) |
| `pip install -r requirements-mlx.txt` | Mac / MLX-oriented install |
| `pip install -r requirements-cuda.txt` | CUDA GPU install (after a CUDA-capable PyTorch if the image default is CPU-only—see `docs/RUNPOD.md`) |
| `gh repo create my-study --template OWNER/copod --private` | New study repo from the GitHub template (`OWNER` = template owner) |
| `python scripts/download_dataset_subset.py --dataset HF_DATASET_ID [options]` | Save a small HF dataset split to JSONL for local dev (`--fraction`, `--max-rows`, `--output`; uses `HF_TOKEN` or `HUGGING_FACE_HUB_TOKEN`) |
| `python scripts/sync_to_hub.py --local-dir PATH --repo-id USER/REPO [--private] ...` | Upload a local folder to the Hub; `--repo-type` defaults to `model` (`dataset` / `space` supported); optional `--path-in-repo` (uses `HF_TOKEN` or `HUGGING_FACE_HUB_TOKEN`) |

Mac path uses **mlx-tune** (`pip install -r requirements-mlx.txt`); upstream docs: [github.com/ARahim3/mlx-tune](https://github.com/ARahim3/mlx-tune).

</important>

<important if="you are configuring secrets, environment variables, or mirroring local env to RunPod or Spaces">

Use env vars everywhere: **`HF_TOKEN`**, optional **`WANDB_API_KEY`**, **`AWS_*`** where relevant. See `docs/SECRETS.md` and `.env.example`. Never commit `.env`. On RunPod, set pod secrets to mirror the same keys. Prefer this over Kaggle/Colab-only secret APIs on the main notebook path so Mac, RunPod, and HF Spaces stay aligned.

</important>

<important if="you are editing the template notebook or switching between Mac and GPU">

In `notebooks/00_template_unsloth.ipynb`, set **`IMPORT_MLX = True`** on Apple Silicon and **`False`** on CUDA (e.g. RunPod). Smoke-test with a tiny subset locally, then full runs on GPU.

</important>

<important if="you are working on RunPod, GPU Jupyter, or `docs/RUNPOD.md`">

Prefer a CUDA image with Python 3.10+ and JupyterLab on port 8888. Clone the study repo, install with `requirements-cuda.txt`, then upload artifacts and **stop or terminate the pod** when idle. If PyTorch is CPU-only on the image, install a CUDA build from [pytorch.org](https://pytorch.org/) first, then re-install CUDA requirements. Network volumes are ephemeral scratch—sync checkpoints to the Hub (or S3) before deleting the pod.

</important>

<important if="you are uploading or downloading Hugging Face artifacts or managing checkpoints">

Use `scripts/sync_to_hub.py` for folder uploads. For storage tiers (Hub repos, HF Spaces buckets, S3, RunPod volumes), see `docs/STORAGE.md`.

</important>

<important if="you are writing or modifying TRL training code (SFT, DPO, GRPO, PPO, etc.)">

Patterns and notebook-oriented `pip` prerequisites live in `docs/CHEATSHEET.md`. **TRL APIs change**—verify against the installed `trl` version and [TRL docs](https://huggingface.co/docs/trl). Template 10 (DataDesigner) in the cheat sheet needs NVIDIA’s optional stack and is not part of default `requirements-cuda.txt`.

</important>

<important if="you are onboarding a new repo from this template or following the first-clone checklist">

Follow `TEMPLATE.md` and `README.md` (GitHub template setup, `.env`, `config.local.yaml`, venv, requirements file choice, notebook flag, tiny local run then GPU). Use this repo as a **GitHub template** so each new study gets the same skeleton in a fresh repository.

</important>

<important if="you need abbreviations or a compact setup reminder">

See `GLOSSARY.md`. Repos created from the template do not auto-update when the template changes—merge improvements manually if needed.

</important>

<important if="you are editing GLOSSARY.md, docs/CHEATSHEET.md, or other onboarding docs">

Prefer compact, abbreviation-friendly onboarding: keep glossary and cheat-sheet style docs easy to scan.

</important>

<important if="you are planning reproducible CUDA setups, container images, or comparing hosted training options">

Not yet in-repo (desired direction): CUDA training image with Docker plus `uv` and a lockfile; JupyterLab LSP-based notebook completion in that setup; a short doc comparing HF Jobs, RunPod, and Inference Endpoints.

</important>
