# Storage tiers

Portable rule: **Hugging Face Hub repos** are the default **source of truth** between Mac and RunPod. **RunPod disks** are for **fast scratch**. **HF Spaces buckets** are for **hosted Spaces** only.

## Hugging Face Hub (models / datasets)

- Private **model** or **dataset** repos; push/pull with **`huggingface_hub`** or `huggingface-cli`.
- Works the same from local Mac and RunPod with **`HF_TOKEN`**.
- Use [scripts/sync_to_hub.py](../scripts/sync_to_hub.py) for folder uploads.

## Hugging Face Storage Buckets (Spaces)

[Hugging Face Storage Buckets for Spaces](https://huggingface.co/changelog/storage-buckets-for-spaces) attach a **persistent volume** inside a **Space** (mount path + access mode in Space settings). Use for **caching weights**, **uploads**, or **sharing files between Spaces** in an org.

This does **not** mount automatically on RunPod or your Mac—it is for **HF-hosted Space** runtimes.

## hf-mount (lazy Hub access)

[`huggingface/hf-mount`](https://github.com/huggingface/hf-mount) exposes Hub content as a filesystem (NFS/FUSE) with **lazy** reads—handy for **reading** large repos without a full download. For **training writes**, prefer **local NVMe** (or RunPod volume) and **periodic upload**—many small writes over a remote FS can hurt.

## S3-compatible (cold archive)

AWS S3, Cloudflare R2, MinIO, etc. Use **`aws s3 sync`** or **`rclone`** for backups of `.safetensors` and logs. Not required for the default Hub-centric loop.

Example (after configuring AWS CLI or `rclone`):

```bash
aws s3 sync ./outputs/checkpoint-final s3://your-bucket/runs/exp-001/
```

## RunPod network volume

Fast **POSIX** disk on the pod. Good for **checkpoints during training**. **Copy out** to Hub/S3 before **stopping** the pod.

## Google Drive

Possible via **`rclone`**, but **not recommended** as the primary store for large checkpoints (quotas, throttling, large-file quirks). Fine for small exports or personal copies.
