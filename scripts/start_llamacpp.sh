#!/usr/bin/env bash
set -euo pipefail

# Change this to wherever your GGUF weights live:
HF_REPO="${HF_REPO:-ggml-org/gpt-oss-20b-GGUF}"

# Tuning knobs:
CTX_SIZE="${CTX_SIZE:-8192}"
BATCH="${BATCH:-1024}"
UBATCH="${UBATCH:-1024}"
NGPULAYERS="${NGPULAYERS:-99}"       # Offload to Metal
FAST_ATTN="${FAST_ATTN:-1}"          # 1=enable fast attention kernels
CACHE_K="${CACHE_K:-q8_0}"           # KV-cache quant: q8_0 is a good default
CACHE_V="${CACHE_V:-q8_0}"

PORT="${PORT:-8080}"

ARGS=(
  -hf "${HF_REPO}"
  --ctx-size "${CTX_SIZE}"
  -b "${BATCH}"
  -ub "${UBATCH}"
  -ngl "${NGPULAYERS}"
  --port "${PORT}"
)

if [[ "${FAST_ATTN}" == "1" ]]; then
  ARGS+=( -fa )
fi

# KV-cache quantization (optional but helpful for long contexts)
ARGS+=( --cache-type-k "${CACHE_K}" --cache-type-v "${CACHE_V}" )

echo "Starting llama.cpp server on port ${PORT}..."
echo "Repo: ${HF_REPO}"
echo "Args: ${ARGS[@]}"
llama-server "${ARGS[@]}"
