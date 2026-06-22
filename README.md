# Pixi Dev Container Corpus

This repository is a minimal Pixi-based project for devcontainer setup evals.
It intentionally starts without a `.devcontainer` directory.

## Commands

```bash
pixi run serve
pixi run check
```

The `serve` task starts a small Python HTTP service on `0.0.0.0:8000` by default.
Set `HOST` or `PORT` to override the bind address.
