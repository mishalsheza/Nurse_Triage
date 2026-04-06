# Triage Nurse Simulator

An OpenEnv compatible environment that tests a model's ability to classify patient urgency in a hospital triage setting as `immediate`, `urgent`, or `non-urgent`.

## Installation

```bash
pip install -r requirements.txt
```

## Running the Tasks

You must provide `API_BASE_URL`, `MODEL_NAME`, and `HF_TOKEN` (or `OPENAI_API_KEY`).

```bash
export API_BASE_URL="https://api.openai.com/v1"
export MODEL_NAME="gpt-4o"
export HF_TOKEN="your_token"

python inference.py
```

## Running via Docker

```bash
docker build -t nurse-triage .
docker run -e API_BASE_URL="..." -e MODEL_NAME="..." -e HF_TOKEN="..." nurse-triage
```
