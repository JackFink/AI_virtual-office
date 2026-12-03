#!/usr/bin/env bash
set -euo pipefail

export DISPLAY="${DISPLAY:-:99}"
SCREEN_RES="${SCREEN_RES:-1280x800x24}"
START_URL="${START_URL:-about:blank}"
CDP_PORT="${CDP_PORT:-9222}"
CDP_PUBLIC_PORT="${CDP_PUBLIC_PORT:-19222}"
NOVNC_PORT="${NOVNC_PORT:-6080}"
VNC_PORT="${VNC_PORT:-5900}"

rm -f /tmp/.X99-lock /tmp/.X11-unix/X99 || true
mkdir -p /data/chrome-profile /workspace

Xvfb "${DISPLAY}" -screen 0 "${SCREEN_RES}" -ac +extension GLX +render -noreset &
XVFB_PID=$!

for _ in $(seq 1 30); do
  if [ -e "/tmp/.X11-unix/X99" ]; then
    break
  fi
  sleep 0.2
done

fluxbox -display "${DISPLAY}" >/tmp/fluxbox.log 2>&1 &
x11vnc -display "${DISPLAY}" -rfbport "${VNC_PORT}" -forever -shared -nopw -listen 127.0.0.1 >/tmp/x11vnc.log 2>&1 &
websockify --web=/usr/share/novnc "${NOVNC_PORT}" "127.0.0.1:${VNC_PORT}" >/tmp/novnc.log 2>&1 &

chromium \
  --no-sandbox \
  --disable-dev-shm-usage \
  --disable-gpu \
  --no-first-run \
  --no-default-browser-check \
  --remote-debugging-port="${CDP_PORT}" \
  --remote-allow-origins=* \
  --user-data-dir=/data/chrome-profile \
  --window-position=0,0 \
  --window-size=1280,800 \
  "${START_URL}" >/tmp/chromium.log 2>&1 &
CHROME_PID=$!

socat "TCP-LISTEN:${CDP_PUBLIC_PORT},fork,reuseaddr,bind=0.0.0.0" "TCP:127.0.0.1:${CDP_PORT}" >/tmp/socat.log 2>&1 &

cleanup() {
  kill "${CHROME_PID}" "${XVFB_PID}" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

wait -n "${XVFB_PID}" "${CHROME_PID}"
