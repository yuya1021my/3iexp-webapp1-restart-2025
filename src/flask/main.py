# --- 既存のimportの近くに ---
from flask import render_template, request, redirect, url_for, flash
from flask_login import login_required
import os

# psycopg / psycopg2 どちらでも動く get_conn（未定義なら追加）
try:
    import psycopg
    def get_conn():
        return psycopg.connect(
            host=os.getenv("DB_HOST", "postgres"),
            dbname=os.getenv("DB_NAME", "appdb"),
            user=os.getenv("DB_USER", "dbuser"),
            password=os.getenv("DB_PASSWORD", "")
        )
except Exception:
    import psycopg2
    def get_conn():
        return psycopg2.connect(
            host=os.getenv("DB_HOST", "postgres"),
            dbname=os.getenv("DB_NAME", "appdb"),
            user=os.getenv("DB_USER", "dbuser"),
            password=os.getenv("DB_PASSWORD", "")
        )

# --- 編集フォーム表示 ---
@app.get("/posts/<int:id>/edit")
@login_required
def edit_post_form(id):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, nickname, postmessage FROM posts WHERE id=%s", (id,))
        row = cur.fetchone()
    if not row:
        flash("対象の投稿が見つかりません。", "warning")
        return redirect("/posts")
    post = dict(id=row[0], nickname=row[1], postmessage=row[2])
    return render_template("posts/edit.html", post=post)

# --- 更新処理 ---
@app.post("/posts/<int:id>")
@login_required
def edit_post(id):
    nickname = (request.form.get("nickname") or "").strip()
    postmessage = (request.form.get("postmessage") or "").strip()

    if not nickname or not postmessage:
        flash("nickname と postmessage は必須です。", "warning")
        return redirect(url_for("edit_post_form", id=id))

    try:
        with get_conn() as conn, conn.cursor() as cur:
            cur.execute(
                "UPDATE posts SET nickname=%s, postmessage=%s WHERE id=%s",
                (nickname, postmessage, id),
            )
            conn.commit()
        flash("更新しました。", "success")
    except Exception as e:
        print("edit_post error:", repr(e))
        flash("更新に失敗しました。", "danger")

    return redirect("/posts")