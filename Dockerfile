FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml ./
RUN pip install --no-cache-dir -U pip && pip install -U pip-tools && pip install -r <(pip-compile -q pyproject.toml --generate-hashes | sed '/^-e/d') || true
# Fallback simple install when build env lacks pip-compile:
RUN pip install --no-cache-dir fastapi uvicorn[standard] langgraph pydantic pydantic-settings loguru openai
COPY src/ ./src/
ENV PYTHONPATH=/app/src
EXPOSE 8080
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8080","--workers","2"]
