#!/usr/bin/env bash
echo "Connecting to logs. To exit Ctrl+A then K then Y."

set -euo pipefail

MODEM="$(ls /dev/tty.usbmodem* 2>/dev/null | head -n 1)"

if [ -z "$MODEM" ]; then
  echo "No tty.usbmodem device found."
  echo "Check the MacroPad is plugged in and running CircuitPython."
  exit 1
fi

echo "Connecting to $MODEM"
screen "$MODEM" 115200