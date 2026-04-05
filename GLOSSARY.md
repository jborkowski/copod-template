# Glossary & setup checklist

## Abbreviations

| Term | Meaning |
|------|---------|
| **GRPO** | Group Relative Policy Optimization (RL-style fine-tuning; often via TRL). |
| **MLX** | Apple’s on-device ML framework; **[mlx-tune](https://github.com/ARahim3/mlx-tune)** exposes an Unsloth-compatible API on MLX (`mlx_tune`). |
| **HF Hub** | Hugging Face Hub (models/datasets + API). |
| **HF Bucket (Spaces)** | Storage bucket mounted as a volume in a [HF Space](https://huggingface.co/changelog/storage-buckets-for-spaces). |
| **NV** | RunPod **network volume** (pod-attached disk). |
| **TRL** | [Transformer Reinforcement Learning](https://huggingface.co/docs/trl) library. |
| **S3-compatible** | Object storage with an S3 API (AWS S3, R2, MinIO, …). |
| **HF_TOKEN** | Hugging Face access token (env or Space secret). |
| **Template repo** | GitHub **Use this template** creates a **new** repo without fork metadata. |
| **SFT / DPO / GRPO / PPO / RM** | Common TRL trainer families—see [docs/CHEATSHEET.md](docs/CHEATSHEET.md). |
| **QLoRA** | 4-bit loading via `BitsAndBytesConfig` + LoRA (often PEFT). |
| **ZeRO-2** | DeepSpeed optimizer state sharding (JSON config fragment in cheat sheet). |
| **vLLM** | Optional fast generation backend for `GRPOConfig(use_vllm=True, ...)`. |
| **DataDesigner** | NVIDIA preference-data tooling (optional; see cheat sheet Template 10). |

## Setup checklist (quick)

- [ ] **Python 3.10+** venv on Mac; CUDA image on RunPod.
- [ ] **`HF_TOKEN`** in `.env` locally or pod secrets ([docs/SECRETS.md](docs/SECRETS.md)).
- [ ] **`pip install -r requirements-mlx.txt`** (Mac) or **`requirements-cuda.txt`** (GPU).
- [ ] On Mac, `pip install -r requirements-mlx.txt` (includes **mlx-tune**; see [mlx-tune](https://github.com/ARahim3/mlx-tune)).
- [ ] **`IMPORT_MLX`** correct in [notebooks/00_template_unsloth.ipynb](notebooks/00_template_unsloth.ipynb).
- [ ] **`config.local.yaml`** from `config.local.yaml.example` for project-specific IDs.
- [ ] After training: **upload** artifacts (`scripts/sync_to_hub.py`) and **stop** the GPU pod.

## Unsloth Studio

Optional GUI flow: [Unsloth Studio docs](https://unsloth.ai/docs/new/studio/). For custom **GRPO** / TRL code, keep the canonical logic in notebooks or scripts in this repo.

## Template drift

Repos created from this template **do not auto-update** when the template changes. Merge improvements manually if needed.
