# CLAUDE.md

## Project Overview

imgpatch — 图片局部裁剪覆盖工具。从源图片选取矩形区域，覆盖到目标图片的相同位置。

## Commands

- **Run**: `uv run imgpatch source.png target.png 100 100 300 300 -o output.png`
- **Install/sync dependencies**: `uv sync`
- **Add dependency**: `uv add <package>`

## Tooling

- **Python 3.14** (pinned in `.python-version`)
- **uv** as package manager (lockfile: `uv.lock`)
- **opencv-python-headless** — headless variant, file-based I/O only
