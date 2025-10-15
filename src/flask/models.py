from sqlalchemy import create_engine, Column, BigInteger, String, Text, TIMESTAMP
from sqlalchemy.orm import declarative_base, sessionmaker

# PostgreSQL への接続（compose の postgres サービス名で到達）
# ユーザ/DB名はこれまで使ってきた値、パスワードも実験用のまま記載
ENGINE_URL = "postgresql+psycopg2://dbuser:APPUSERPW_,aCh9h[a[V]@postgres:5432/appdb"

engine = create_engine(ENGINE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()

class Posts(Base):
    __tablename__ = "posts"
    id = Column(BigInteger, primary_key=True)
    posttime = Column(TIMESTAMP)
    nickname = Column(String(50))
    postmessage = Column(Text)
