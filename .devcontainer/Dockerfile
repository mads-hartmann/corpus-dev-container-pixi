FROM mcr.microsoft.com/devcontainers/base:2.0.4-noble

# Install Pixi, the project's package manager (manages Python and deps via conda-forge).
# Pixi is not available as a devcontainer feature, so it is baked into the image for
# reproducibility. PIXI_HOME is system-wide so the binary is on PATH for every shell.
ENV PIXI_HOME=/usr/local/pixi
ENV PATH=${PIXI_HOME}/bin:${PATH}
RUN curl -fsSL https://pixi.sh/install.sh | bash \
    && chmod -R a+rx ${PIXI_HOME}
