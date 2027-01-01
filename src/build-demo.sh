#!/usr/bin/env bash
# Builds assets/demo/swiro.wasm from the product's own Go code.
# Run again after changing the workout parser or the meet event parser.
set -euo pipefail
site="$(cd "$(dirname "$0")/.." && pwd)"; repo="$(cd "$site/.." && pwd)"
go="$(command -v go || echo "$repo/.tools/go/bin/go")"
if [ -d "$repo/.tools/gomodcache" ]; then export GOMODCACHE="$repo/.tools/gomodcache" GOCACHE="$repo/.tools/gocache"; fi
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/workout"
cp "$site/src/demo/main.go" "$tmp/"
cp "$repo"/server/internal/app/training/{quickentry,workout,breakdown}.go "$tmp/workout/"
cp -R "$repo/internal/meetfiles" "$tmp/meetfiles"  # a copy, so the public file holds no path from this computer
cat > "$tmp/go.mod" <<MOD
module swiro-demo
go 1.26.0
require github.com/luryann/swiro/meetfiles v0.0.0
replace github.com/luryann/swiro/meetfiles => ./meetfiles
MOD
(cd "$tmp" && GOOS=js GOARCH=wasm "$go" build -trimpath -ldflags="-s -w" -o "$site/assets/demo/swiro.wasm" .)
install -m 644 "$("$go" env GOROOT)/lib/wasm/wasm_exec.js" "$site/assets/demo/wasm_exec.js"
ls -lh "$site/assets/demo"
