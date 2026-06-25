FROM mcr.microsoft.com/devcontainers/base:ubuntu

# Pixi manages this project's toolchain (Python + dependencies). Install it into
# the image so environments are reproducible without per-user setup.
ENV PIXI_HOME=/usr/local/pixi
ENV PATH=${PIXI_HOME}/bin:${PATH}
RUN curl -fsSL https://pixi.sh/install.sh | bash \
    && pixi --version
