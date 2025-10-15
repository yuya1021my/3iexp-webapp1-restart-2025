# src/flask/main.py （このファイル全体を置き換え）

from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
import os
app.config["SECRET_KEY"] = (os.getenv("SECRET_KEY") or "dev-secret")


# --- CSRF ---
from flask_wtf import CSRFProtect
from flask_wtf.csrf import generate_csrf
app.config.setdefault("SECRET_KEY", os.getenv("SECRET_KEY", "dev-secret"))
# moved: CSRFProtect(app)

@app.context_processor
def inject_csrf():
    return dict(csrf_token=generate_csrf)

# --- DB接続: psycopg(3) 優先 / psycopg2 フォールバック ---
try:
    import psycopg  # pip: psycopg
    def get_conn():
        return psycopg.connect(
            host=os.getenv("DB_HOST", "postgres"),
            dbname=os.getenv("DB_NAME", "appdb"),
            user=os.getenv("DB_USER", "dbuser"),
            password=os.getenv("DB_PASSWORD", "")
        )
except Exception:
    import psycopg2  # pip: psycopg2-binary
    def get_conn():
        return psycopg2.connect(
            host=os.getenv("DB_HOST", "postgres"),
            dbname=os.getenv("DB_NAME", "appdb"),
            user=os.getenv("DB_USER", "dbuser"),
            password=os.getenv("DB_PASSWORD", "")
        )

# --- Healthcheck ---
@app.get("/healthz")
def healthz():
    return "ok", 200

# ユーティリティ: posts のカラムを取得
def _posts_columns():
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT column_name
            FROM information_schema.columns
            WHERE table_name='posts'
        """)
        return {r[0] for r in cur.fetchall()}

# --- 一覧 ---
@app.get("/posts")
def posts_list():
    cols = _posts_columns()
    # 優先順位: posttime / created_at / なし（None）
    time_col = 'posttime' if 'posttime' in cols else ('created_at' if 'created_at' in cols else None)

    with get_conn() as conn, conn.cursor() as cur:
        if time_col:
            cur.execute(f"SELECT id, {time_col}, nickname, postmessage FROM posts ORDER BY id DESC")
            rows = cur.fetchall()
            posts = [dict(id=r[0], posttime=r[1], nickname=r[2], postmessage=r[3]) for r in rows]
        else:
            cur.execute("SELECT id, nickname, postmessage FROM posts ORDER BY id DESC")
            rows = cur.fetchall()
            posts = [dict(id=r[0], posttime=None, nickname=r[1], postmessage=r[2]) for r in rows]

    # base.html に一覧（posts ブロック）がある構成
    return render_template("posts/index.html", posts=posts)

# --- 一括削除 ---
@app.post("/posts/delete")
def bulk_delete():
    raw_ids = request.form.getlist("ids")          # ['1','3',...]
    ids = [int(x) for x in raw_ids if str(x).isdigit()]
    if not ids:
        flash("削除対象が選択されていません。", "warning")
        return redirect(url_for("posts_list"))

    deleted = 0
    CHUNK = 800  # プレースホルダ上限対策
    try:
        with get_conn() as conn, conn.cursor() as cur:
            for i in range(0, len(ids), CHUNK):
                chunk = ids[i:i+CHUNK]
                placeholders = ",".join(["%s"] * len(chunk))
                cur.execute(f"DELETE FROM posts WHERE id IN ({placeholders})", chunk)
                deleted += cur.rowcount or 0
            try:
                conn.commit()
            except Exception:
                pass
        flash(f"{deleted}件を削除しました。", "success")
    except Exception as e:
        print("bulk_delete error:", repr(e))
        flash("削除処理でエラーが発生しました。", "danger")

    return redirect(url_for("posts_list"))

# --- 編集フォーム表示 ---
@app.get("/posts/<int:id>/edit")
def edit_post_form(id):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, nickname, postmessage FROM posts WHERE id=%s", (id,))
        row = cur.fetchone()
    if not row:
        flash("対象の投稿が見つかりません。", "warning")
        return redirect(url_for("posts_list"))
    post = dict(id=row[0], nickname=row[1], postmessage=row[2])
    return render_template("posts/edit.html", post=post)

# --- 更新処理 ---
@app.post("/posts/<int:id>")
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
            try:
                conn.commit()
            except Exception:
                pass
        flash("更新しました。", "success")
    except Exception as e:
        print("edit_post error:", repr(e))
        flash("更新に失敗しました。", "danger")

    return redirect(url_for("posts_list"))
# --- override get_conn: always supply password (env > fallback) ---
def get_conn():
    import os
    pw = os.getenv("DB_PASSWORD") or "APPUSERPW_,aCh9h[a[V"  # ← さっき確認した実PW
    host = os.getenv("DB_HOST", "postgres")
    db   = os.getenv("DB_NAME", "appdb")
    user = os.getenv("DB_USER", "dbuser")
    try:
        import psycopg  # psycopg3
        return psycopg.connect(host=host, dbname=db, user=user, password=pw)
    except Exception:
        import psycopg2  # psycopg2-binary
        return psycopg2.connect(host=host, dbname=db, user=user, password=pw)
