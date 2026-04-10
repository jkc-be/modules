# Use Python 3.10.12-bookworm as the base image and name this stage "build"
FROM python:3.10.12-bookworm AS base

# Update the package list and install necessary packages
RUN apt-get update

# Install pipx and add it to the PATH
RUN python3 -m pip install pipx \
    && python3 -m pipx ensurepath

ENV PYTHONUNBUFFERED=1
# Ensure pipx path is available
ENV PATH=/root/.local/bin:$PATH

# Install poetry using pipx and verify the installatcdion
RUN pipx install poetry
RUN poetry --version

COPY ./pyproject.toml .

RUN poetry lock
RUN poetry install --no-root

FROM base AS build

WORKDIR /app
