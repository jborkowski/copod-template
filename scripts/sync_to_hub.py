#!/usr/bin/env python3
"""Upload a local directory to a Hugging Face Hub model repo (checkpoints, adapters, etc.)."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from huggingface_hub import HfApi, create_repo


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--local-dir",
        type=Path,
        required=True,
        help="Folder to upload (e.g. ./outputs/checkpoint-final)",
    )
    p.add_argument(
        "--repo-id",
        required=True,
        help="HF repo id, e.g. username/my-model",
    )
    p.add_argument(
        "--repo-type",
        choices=("model", "dataset", "space"),
        default="model",
    )
    p.add_argument(
        "--private",
        action="store_true",
        help="Create repo as private if it does not exist",
    )
    p.add_argument(
        "--path-in-repo",
        default=".",
        help="Destination path inside the repo (default: root)",
    )
    p.add_argument(
        "--commit-message",
        default="Upload artifacts",
    )
    args = p.parse_args()

    local = args.local_dir.resolve()
    if not local.is_dir():
        raise SystemExit(f"Not a directory: {local}")

    token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGING_FACE_HUB_TOKEN")
    api = HfApi(token=token)

    try:
        api.repo_info(repo_id=args.repo_id, repo_type=args.repo_type)
    except Exception:
        create_repo(
            repo_id=args.repo_id,
            repo_type=args.repo_type,
            private=args.private,
            exist_ok=True,
            token=token,
        )

    api.upload_folder(
        folder_path=str(local),
        repo_id=args.repo_id,
        repo_type=args.repo_type,
        path_in_repo=args.path_in_repo,
        commit_message=args.commit_message,
    )
    print(f"Uploaded {local} → {args.repo_id} ({args.repo_type}) path={args.path_in_repo!r}")


if __name__ == "__main__":
    main()
