$ErrorActionPreference = "Stop"

$env:PYTHONPATH = "src"
uvicorn enterprise_knowledge_platform.api:app --host 127.0.0.1 --port 8000 --reload

