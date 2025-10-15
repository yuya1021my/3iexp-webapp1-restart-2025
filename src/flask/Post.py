# yourapp/blueprints/posts.py
from flask import Blueprint, request, redirect, url_for, flash, render_template
from flask_login import login_required
from sqlalchemy import delete
from yourapp.extensions import db
from yourapp.models import Post

bp = Blueprint("posts", __name__)

# 一覧（posts.index）: テンプレに posts を渡す
@bp.get("/posts")
@login_required
def index():
    posts = db.session.query(Post).order_by(Post.id.desc()).all()
    return render_template("posts/index.html", posts=posts)

# 一括削除
@bp.post("/posts/delete")
@login_required
def bulk_delete():
    raw_ids = request.form.getlist("ids")             # ['1','3',...]
    ids = [int(x) for x in raw_ids if x.isdigit()]
    if not ids:
        flash("削除対象が選択されていません。", "warning")
        return redirect(url_for("posts.index"))

    deleted = 0
    CHUNK = 800  # SQLite 等のプレースホルダ上限対策
    with db.session.begin():
        for i in range(0, len(ids), CHUNK):
            chunk = ids[i:i+CHUNK]
            res = db.session.execute(delete(Post).where(Post.id.in_(chunk)))
            deleted += res.rowcount or 0

    flash(f"{deleted}件を削除しました。", "success")
    return redirect(url_for("posts.index"))