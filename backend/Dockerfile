FROM node:22-bookworm-slim

RUN npm install --global @entrogic-net/cli@1.7.0 \
    && npm cache clean --force

WORKDIR /app
COPY backend/banglaclaw.yaml ./banglaclaw.yaml
COPY skills ./skills
COPY third-party ./third-party

ENV NODE_ENV=production
ENV PORT=3000
EXPOSE 3000

CMD ["banglaclaw", "serve"]
