#!/usr/bin/env bash
# Build the claude.ai upload: dist/predictthefuture-skill.zip, always this name so install steps never change.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist && mkdir -p dist
(cd skills && zip -qr -X ../dist/predictthefuture-skill.zip read-prediction-markets -x '*/__pycache__/*' '*.pyc' '*/.DS_Store')
unzip -l dist/predictthefuture-skill.zip
