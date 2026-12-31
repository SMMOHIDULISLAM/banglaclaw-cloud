FROM node:22-bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends python3 \
    && rm -rf /var/lib/apt/lists/* \
    && npm install --global @entrogic-net/cli@1.7.0 \
    && npm cache clean --force

WORKDIR /app
COPY backend/banglaclaw.yaml ./banglaclaw.yaml
COPY skills ./skills
COPY scripts/gateway_triggers.py /tmp/gateway_triggers.py
RUN python3 /tmp/gateway_triggers.py
COPY third-party ./third-party
COPY registry ./registry
COPY adapters ./adapters
COPY executors ./executors
COPY studio ./studio

ENV NODE_ENV=production
ENV PORT=3000
ENV PYTHONDONTWRITEBYTECODE=1
EXPOSE 3000

CMD ["banglaclaw", "serve"]
