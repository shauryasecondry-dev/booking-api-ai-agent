#!/usr/bin/env bash
# One-shot setup for the Hospital AI Assistant.
#
# Usage:
#   GROQ_API_KEY=gsk_your_new_key ./setup.sh
#
# Creates the venv, installs everything, writes .env for you.

set -e

if [ -z "$GROQ_API_KEY" ]; then
  echo "Usage: GROQ_API_KEY=gsk_your_new_key ./setup.sh"
  echo "(Get a key from https://console.groq.com/keys - never reuse a key that has ever been shared/screenshotted.)"
  exit 1
fi

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

echo "GROQ_API_KEY=$GROQ_API_KEY" > .env

echo ""
echo "Setup complete. Run the app with:"
echo "  source venv/bin/activate && python app.py"
