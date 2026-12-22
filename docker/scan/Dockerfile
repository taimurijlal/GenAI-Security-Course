FROM python:3.13-slim
# The CPU version of torch is much smaller than the default one on Linux.
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu \
 && pip install --no-cache-dir garak==0.18.0
RUN useradd -m -u 10001 lab && mkdir /reports && chown lab /reports
COPY docker/scan/docker-scan.yaml /app/docker-scan.yaml
WORKDIR /app
USER lab
ENV XDG_DATA_HOME=/reports PYTHONUNBUFFERED=1
ENTRYPOINT ["garak", "--config", "/app/docker-scan.yaml", "--target_type", "ollama", "--target_name", "llama3.2"]
CMD ["--spec", "probes.latentinjection.LatentInjectionResume"]
