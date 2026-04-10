# Use the official Python base image
FROM python:3.12-slim

# set python path to easy importing modules
ENV PYTHONPATH=/app

# Set the working directory in the container
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

# poetry copy and install python poetry
COPY dbt/pyproject.toml dbt/poetry.lock ./
RUN pip install --no-cache-dir poetry

RUN poetry install --no-root --no-dev

# Copy your DBT project files into the container
COPY ./dbt/dbt_project.yml ./dbt/dbt_project.yml
COPY ./dbt/models ./dbt/models
COPY ./dbt/macros ./dbt/macros
COPY ./dbt/profiles.yml ./dbt/profiles.yml
COPY ./dbt/packages.yml ./dbt/packages.yml

# Move to the dbt directory (one level down) before running dbt deps
WORKDIR /app/dbt

# Install dbt dependencies
RUN poetry install --no-root --no-dev \
    && poetry run dbt --version \
    && poetry run dbt deps
