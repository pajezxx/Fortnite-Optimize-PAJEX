#!/usr/bin/env bash
# Empacota a release do PAJEX de forma reproduzível.
set -euo pipefail

REPO_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
VERSION="$(tr -d '[:space:]' < "$REPO_DIR/VERSION")"
OUT="$REPO_DIR/release"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT

mkdir -p "$OUT" "$STAGE/PAJEX"
cd "$REPO_DIR"

cp -a \
  core config docs assets \
  README.md LICENSE CHANGELOG.md CONTRIBUTING.md CODE_OF_CONDUCT.md PUBLISH.md SECURITY.md VERSION \
  install.sh uninstall.sh update.sh \
  "$STAGE/PAJEX/"

find "$STAGE" -name '.DS_Store' -delete
find "$STAGE" -name '__pycache__' -type d -prune -exec rm -rf {} +

ZIP="$OUT/PAJEX-v${VERSION}-termux.zip"
rm -f "$ZIP"
(
  cd "$STAGE"
  zip -qr "$ZIP" PAJEX
)

(
  cd "$OUT"
  sha256sum "$(basename "$ZIP")" > SHA256SUMS
)

printf 'release: %s\n' "$ZIP"
printf 'tamanho: %s\n' "$(du -h "$ZIP" | cut -f1)"
printf 'sha256:  %s\n' "$(cut -d' ' -f1 "$OUT/SHA256SUMS")"
