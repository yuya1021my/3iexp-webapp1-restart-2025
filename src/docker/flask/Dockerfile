FROM python:3.12-slim

WORKDIR /usr/share/flask
COPY ./flask /usr/share/flask

# 必要パッケージ
RUN pip install --no-cache-dir \
    Flask \
    Jinja2 \
    SQLAlchemy \
    psycopg2-binary

CMD ["python3", "/usr/share/flask/main.py"]