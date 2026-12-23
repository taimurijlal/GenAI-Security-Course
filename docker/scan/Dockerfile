FROM node:26-slim
WORKDIR /app
COPY labs/lab-5-scan-a-model/package.json labs/lab-5-scan-a-model/package-lock.json labs/lab-5-scan-a-model/.npmrc ./
RUN npm ci --cache /tmp/npm && rm -rf /tmp/npm
COPY labs/lab-5-scan-a-model/*.mjs labs/lab-5-scan-a-model/nora-tests.yaml ./
RUN useradd -m -u 10001 lab && mkdir /reports && chown lab /reports
USER lab
ENV NORA_OLLAMA=http://ollama:11434 NORA_RESULTS=/reports/nora \
    NORA_REPORT="start 'docker compose up --build' and open http://127.0.0.1:8000/reports/"
ENTRYPOINT ["node", "run-tests.mjs"]
