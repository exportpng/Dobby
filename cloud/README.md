# Cloud / SDK lane

Optional headless runs with `locusgraph-client` + `LOCUSGRAPH_AGENT_SECRET`.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r cloud/requirements.txt
cp cloud/.env.example .env  # fill secret
set -a && source .env && set +a && python cloud/worker.py
```

See [`.github/workflows/dobby-cloud-worker.yml`](../.github/workflows/dobby-cloud-worker.yml).
