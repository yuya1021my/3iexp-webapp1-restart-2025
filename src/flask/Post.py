# flask/Post.py
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, func
from settingdb import Session, Base

class Post(Base):
    __tablename__ = "posts"
    id          = Column(Integer, primary_key=True, autoincrement=True)
    # 新規INSERT時にDB側で現在時刻を自動セット（NULLにならない）
    posttime    = Column(DateTime, server_default=func.now(), nullable=False)
    nickname    = Column(String(50))
    postmessage = Column(Text)

def testfunc1():
    """foo さんのメッセージのみ"""
    db = Session()
    try:
        rows = db.query(Post).filter(Post.nickname == "foo").order_by(Post.id.asc()).all()
        return [(r.id, r.nickname, r.postmessage) for r in rows]
    finally:
        db.close()

def testfunc2():
    """2021年以前(2021, 2020)のメッセージ"""
    db = Session()
    try:
        rows = db.query(Post).filter(Post.posttime < datetime(2022, 1, 1)).order_by(Post.id.asc()).all()
        return [(r.id, r.posttime, r.postmessage) for r in rows]
    finally:
        db.close()

def testfunc3():
    """メッセージに '4' を含む"""
    db = Session()
    try:
        rows = db.query(Post).filter(Post.postmessage.contains("4")).order_by(Post.id.asc()).all()
        return [(r.id, r.postmessage) for r in rows]
    finally:
        db.close()

if __name__ == "__main__":
    print("testfunc1:", testfunc1())
    print("testfunc2:", testfunc2())
    print("testfunc3:", testfunc3())