FROM python:3.12-slim

# uWSGI ビルド用（gcc等）を入れてから、pip で依存を入れる
RUN apt-get update && \
    apt-get install -y --no-install-recommends build-essential gcc && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /usr/share/flask

# 依存関係
COPY ./flask/requirements.txt /usr/share/flask/requirements.txt
RUN pip install --no-cache-dir -r /usr/share/flask/requirements.txt && \
    pip install --no-cache-dir uwsgi

# アプリ本体
COPY ./flask /usr/share/flask

# 標準ユーザで実行（ソケット権限は ini の chmod-socket で緩める）
USER www-data

# uWSGI を起動
CMD ["uwsgi", "--ini", "/usr/share/flask/uwsgi.ini"]
