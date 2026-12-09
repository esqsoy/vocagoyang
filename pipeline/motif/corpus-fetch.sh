#!/bin/bash
# MOTIF 고전 말뭉치 받기: corpus-list.json의 구텐베르크 원문을 폴더에 gzip으로 받는다(저장소 밖에 둔다).
# 사용: pipeline/motif/corpus-fetch.sh 받을폴더   그다음  python3 pipeline/motif/kwic.py 받을폴더 단어...
set -e
DIR=${1:?받을 폴더}; mkdir -p "$DIR"
HERE=$(cd "$(dirname "$0")" && pwd)
python3 -c "import json;print('\n'.join(json.load(open('$HERE/corpus-list.json'))['works']))" | while read id; do
  [ -s "$DIR/$id.txt.gz" ] && continue
  curl -s -L --max-time 90 "https://www.gutenberg.org/cache/epub/$id/pg$id.txt" -o "$DIR/$id.tmp" && [ -s "$DIR/$id.tmp" ] && head -c 200 "$DIR/$id.tmp" | grep -qv '<html' && gzip -c "$DIR/$id.tmp" > "$DIR/$id.txt.gz"
  rm -f "$DIR/$id.tmp"; sleep 0.4
done
ls "$DIR"/*.txt.gz | wc -l
