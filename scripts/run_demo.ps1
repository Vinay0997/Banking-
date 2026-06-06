$ErrorActionPreference = "Stop"

python -m enterprise_knowledge_platform.cli ingest
python -m enterprise_knowledge_platform.cli workflow "What should operations do when a wire payment is flagged for sanctions review?"

