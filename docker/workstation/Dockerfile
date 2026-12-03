FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive \
    DISPLAY=:99 \
    SCREEN_RES=1280x800x24 \
    LANG=C.UTF-8 \
    LC_ALL=C.UTF-8

RUN apt-get update && apt-get install -y --no-install-recommends \
    chromium \
    xvfb \
    fluxbox \
    x11vnc \
    novnc \
    websockify \
    xdotool \
    socat \
    python3 \
    ca-certificates \
    fonts-noto-cjk \
    procps \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p /workspace /data/chrome-profile /root/.vnc \
    && ln -sf /usr/share/novnc/vnc.html /usr/share/novnc/index.html

COPY entrypoint.sh /entrypoint.sh
RUN sed -i 's/\r$//' /entrypoint.sh && chmod +x /entrypoint.sh

WORKDIR /workspace

EXPOSE 6080 19222

ENTRYPOINT ["/entrypoint.sh"]
