# Secrets and environment variables

There is **no single “Copod vault”**—use **one set of environment variable names** everywhere, and configure them per platform.

| Platform | Where you set secrets | How code reads them |
|----------|------------------------|---------------------|
| **Kaggle** | Account → **Secrets** | `from kaggle_secrets import UserSecretsClient` → `get_secret("NAME")` |
| **Google Colab** | Notebook **Secrets** | `from google.colab import userdata` → `userdata.get("NAME")` |
| **Local (Mac)** | `.env` (gitignored) or shell | `os.environ["NAME"]` or `python-dotenv` |
| **RunPod** | Pod **Environment** / **Secrets** | `os.environ` at runtime |
| **Hugging Face Spaces** | Repo **Settings → Secrets and variables** | Injected as **env vars** in the container |

## Recommended names

| Variable | Purpose |
|----------|---------|
| **`HF_TOKEN`** | Hugging Face access token ([create token](https://huggingface.co/settings/tokens)) |
| **`WANDB_API_KEY`** | Optional Weights & Biases |
| **`AWS_ACCESS_KEY_ID`** / **`AWS_SECRET_ACCESS_KEY`** | Optional S3-compatible upload |
| **`RUNPOD_API_KEY`** | Optional: automate pods from your laptop |

`transformers` / `huggingface_hub` also accept **`HUGGING_FACE_HUB_TOKEN`**; this repo standardizes on **`HF_TOKEN`** in docs and `.env.example`.

## Notebook pattern (Mac / RunPod)

Prefer **env-only** so the same notebook runs on both:

```python
import os
token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGING_FACE_HUB_TOKEN")
```

Optional **`.env`** loading (see [notebooks/00_template_unsloth.ipynb](../notebooks/00_template_unsloth.ipynb)) uses **`python-dotenv`** to load a repo-root `.env` when present.

## Do not

- Commit **`.env`** or tokens.
- Print secrets in notebook outputs or logs.
