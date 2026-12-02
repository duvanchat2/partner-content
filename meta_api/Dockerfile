FROM python:3.12-slim
WORKDIR /srv
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 DB_PATH=/data/meta.db
COPY meta_api/requirements.txt /tmp/req.txt
RUN pip install --no-cache-dir -r /tmp/req.txt && useradd -r -u 10001 app && mkdir -p /data && chown app /data
COPY meta_api /srv/meta_api
USER app
EXPOSE 8800
HEALTHCHECK --interval=60s --timeout=5s CMD python -c "import urllib.request;urllib.request.urlopen('http://127.0.0.1:8800/salud')"
CMD ["uvicorn", "meta_api.main:app", "--host", "0.0.0.0", "--port", "8800", "--proxy-headers"]
