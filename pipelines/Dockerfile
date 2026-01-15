FROM python:3.13.11-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin

# RUN pip install pandas pyarrow 
WORKDIR /code
#adding an env path variable in order to not add uv run in the entrypoint

ENV PATH="/code/.venv/bin:$PATH"
COPY pyproject.toml .python-version uv.lock ./

RUN uv sync --locked

# COPY csv_pipelines.py .

COPY ingest_test.py .

# COPY .env .

# ENTRYPOINT ["uv", "run", "python", "csv_pipelines.py"]
ENTRYPOINT ["python", "ingest_test.py"]