#!/bin/bash
# one-time per session: speech models (kept out of git) and python packages
set -e; cd "$(dirname "$0")"; mkdir -p ../../reels-work/models; W=$(cd ../../reels-work && pwd); cd $W/models
python3 -c "import sherpa_onnx,soundfile,scipy,playwright" 2>/dev/null || pip install -q --break-system-packages sherpa-onnx soundfile scipy playwright
B=https://github.com/k2-fsa/sherpa-onnx/releases/download
get(){ n=$1; u=$2; [ -f "$n/.ok" ] && return; rm -rf "$n"
  for t in 1 2 3 4 5 6 7 8; do curl -sSL -C - -o "$n.tar.bz2" "$u/$n.tar.bz2" || true; if bzip2 -t "$n.tar.bz2" 2>/dev/null; then tar xjf "$n.tar.bz2"; touch "$n/.ok"; rm "$n.tar.bz2"; return; fi; sleep 2; done; echo "could not download $n"; exit 1; }
get sherpa-onnx-pocket-tts-int8-2026-01-26 $B/tts-models
get sherpa-onnx-whisper-base.en $B/asr-models
echo ready $W
