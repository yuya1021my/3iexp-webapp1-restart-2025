# /usr/share/flask/main.py
from flask import Flask, render_template, request, redirect, url_for, flash
from settingdb import Session
from Post import Post
from sqlalchemy.exc import SQLAlchemyError

app = Flask(__name__)
app.secret_key = "dev"  # flashを使うなら必要。提出物なら任意でOK

# セッションを確実にクリーンアップ
@app.teardown_appcontext
def remove_session(exc=None):
    Session.remove()

@app.route("/")
def index():
    return redirect(url_for("posts"))

@app.route("/posts", methods=["GET", "POST"])
def posts():
    if request.method == "POST":
        nick = request.form.get("nickname", "").strip()[:50]  # カラム長に合わせて安全側に切り詰め
        msg  = request.form.get("message", "").strip()
        if nick and msg:
            db = Session()
            try:
                db.add(Post(nickname=nick, postmessage=msg))
                db.commit()
                flash("投稿しました。", "ok")
            except SQLAlchemyError:
                db.rollback()
                flash("DB書き込みに失敗しました。", "error")
            finally:
                db.close()
        return redirect(url_for("posts"))

    db = Session()
    try:
        # 新しい投稿が上に来る方が確認しやすい
        rows = db.query(Post).order_by(Post.id.desc()).all()
        return render_template("posts.html", rows=rows)
    finally:
        db.close()

if __name__ == "__main__":
    # compose のポート公開(8080)と合わせる
    app.run(host="0.0.0.0", port=8080, debug=True)