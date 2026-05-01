#!/usr/bin/env bash
set -euo pipefail

SOURCE_DIR="/Users/benjaminlewis-jones/Documents/Projects/adafruit-micropad/src"
TARGET_DIR="/Volumes/CIRCUITPY"

if [ ! -d "$TARGET_DIR" ]; then
  echo "CIRCUITPY drive not found at $TARGET_DIR"
  exit 1
fi

echo "Deploying app files..."

rsync -av \
  --exclude "lib/" \
  --exclude "images/" \
  "$SOURCE_DIR"/ "$TARGET_DIR"/

echo "Done."