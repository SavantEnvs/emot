# syntax=docker/dockerfile:1.7
# Commit image for emot (pure Python, fuzzed with Atheris). Build from the repo root:
#   docker build -f mayhem/Dockerfile --build-arg COMMIT=$(git rev-parse HEAD) -t emot-commit:test .
FROM ghcr.io/savantenvs/base:20261023

ARG COMMIT
ARG REPO_URL
ARG SOURCE_DATE_EPOCH
ARG SANITIZER_FLAGS
ARG COVERAGE_FLAGS=
ARG MAYHEM_JOBS=

# atheris is the only dependency; install it system-wide (online here, never at build.sh time) so
# the air-gapped re-run of build.sh needs nothing from PyPI.
USER root
RUN pip install --no-cache-dir --break-system-packages atheris==3.1.0
USER mayhem

WORKDIR /mayhem
COPY --chown=2000:2000 . /mayhem

RUN bash mayhem/build.sh
RUN if [ -f mayhem/test.sh ]; then bash mayhem/test.sh; else echo "no mayhem/test.sh"; fi

LABEL org.opencontainers.image.source="${REPO_URL}" \
      org.opencontainers.image.revision="${COMMIT}" \
      rlenv.tier="commit" \
      rlenv.source_date_epoch="${SOURCE_DATE_EPOCH}" \
      rlenv.user="mayhem"

USER mayhem
WORKDIR /mayhem
