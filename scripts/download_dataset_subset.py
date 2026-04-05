#!/usr/bin/env python3
"""Load an HF dataset split and save a small subset to disk (JSONL) for fast local dev."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from datasets import load_dataset


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dataset", required=True, help="HF dataset id, e.g. timdettmers/openassistant-guanaco")
    p.add_argument("--split", default="train", help="Split name")
    p.add_argument(
        "--fraction",
        type=float,
        default=None,
        help="Keep first fraction of split, e.g. 0.01 for 1%%",
    )
    p.add_argument(
        "--max-rows",
        type=int,
        default=None,
        help="Cap row count after optional fraction (default: 500 if neither fraction nor max-rows given)",
    )
    p.add_argument(
        "--output",
        type=Path,
        default=Path("data/subset.jsonl"),
        help="Output JSONL path",
    )
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()

    token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGING_FACE_HUB_TOKEN")

    ds = load_dataset(args.dataset, split=args.split, token=token)
    max_rows = args.max_rows
    if args.fraction is None and max_rows is None:
        max_rows = 500
    if args.fraction is not None:
        n = max(1, int(len(ds) * args.fraction))
        ds = ds.select(range(n))
    if max_rows is not None:
        ds = ds.select(range(min(max_rows, len(ds))))
    ds = ds.shuffle(seed=args.seed)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as f:
        for row in ds:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"Wrote {len(ds)} rows → {args.output.resolve()}")


if __name__ == "__main__":
    main()
