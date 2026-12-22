FROM python:3.13-alpine
RUN adduser -D -u 10001 lab && mkdir /reports && chown lab /reports
WORKDIR /app
COPY docker/labs/serve.py docker/labs/index.html ./
COPY labs ./labs
USER lab
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
EXPOSE 8000
HEALTHCHECK --interval=10s --timeout=3s CMD wget -q -O /dev/null http://127.0.0.1:8000/ || exit 1
CMD ["python", "serve.py"]
