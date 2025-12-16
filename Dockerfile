FROM python:3.11-slim

WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src

RUN pip install -U pip && pip install -e ".[all]"

ENV SPARKY_DATA_DIR=/data
EXPOSE 8080
CMD ["uvicorn", "sparky_agent.api.app:app", "--host", "0.0.0.0", "--port", "8080"]
