$ErrorActionPreference = "Stop"

$env:PYTHONPATH = "src"
python -m enterprise_knowledge_platform.gradio_app

