import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session, declarative_base
from sqlalchemy.engine import URL

USER = os.getenv("POSTGRES_USER", "dbuser")
PW   = os.getenv("POSTGRES_PASSWORD", "")
DB   = os.getenv("POSTGRES_DB", "appdb")
HOST = os.getenv("POSTGRES_HOST", "postgres")  # docker compose のサービス名
PORT = int(os.getenv("POSTGRES_PORT", "5432"))

url = URL.create(
    drivername="postgresql+psycopg2",
    username=USER,
    password=PW,
    host=HOST,
    port=PORT,
    database=DB,
)

engine = create_engine(url, pool_pre_ping=True, future=True)

Session = scoped_session(
    sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)
)

Base = declarative_base()