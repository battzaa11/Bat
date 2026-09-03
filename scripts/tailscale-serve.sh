#!/usr/bin/env bash
# Expose the local Bat Terminal server over HTTPS on your private tailnet,
# using Tailscale Serve. Run this on the same host that runs `npm start`,
# after `tailscale up` has been completed on that host.
set -euo pipefail

PORT="${PORT:-3000}"
if [ -f .env ]; then
  ENV_PORT="$(grep -E '^PORT=' .env | tail -1 | cut -d= -f2- || true)"
  if [ -n "${ENV_PORT:-}" ]; then
    PORT="$ENV_PORT"
  fi
fi

if ! command -v tailscale >/dev/null 2>&1; then
  echo "tailscale CLI not found on this host." >&2
  echo "Install it first: https://tailscale.com/download" >&2
  exit 1
fi

if ! tailscale status >/dev/null 2>&1; then
  echo "Tailscale doesn't look connected on this host." >&2
  echo "Run 'tailscale up' first, then re-run this script." >&2
  exit 1
fi

echo "Exposing http://localhost:${PORT} over HTTPS on your tailnet..."
sudo tailscale serve --bg "${PORT}"

echo
echo "Done. Current Tailscale Serve status:"
tailscale serve status

echo
echo "Open the https:// URL above from Safari on your iPad (with the"
echo "Tailscale app installed and signed into the same tailnet)."
