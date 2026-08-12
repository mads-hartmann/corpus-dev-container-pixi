FROM mcr.microsoft.com/devcontainers/python:3.12-bookworm

ARG PIXI_VERSION=0.76.2

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl \
    && rm -rf /var/lib/apt/lists/* \
    && curl -fsSL https://pixi.sh/install.sh \
      | PIXI_VERSION="${PIXI_VERSION}" PIXI_HOME=/opt/pixi PIXI_BIN_DIR=/usr/local/bin PIXI_NO_PATH_UPDATE=1 sh
