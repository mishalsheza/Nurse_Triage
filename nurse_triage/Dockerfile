FROM python:3.10-slim

WORKDIR /app
COPY . .

RUN pip install --no-cache-dir openenv-core
# Install the nested package
RUN pip install -e .

ENV ENABLE_WEB_INTERFACE=true
EXPOSE 8000
CMD ["uvicorn", "nurse_triage.server.app:app", "--host", "0.0.0.0", "--port", "8000"]
