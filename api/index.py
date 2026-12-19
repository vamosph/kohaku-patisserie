import json
import os
from datetime import datetime
from pathlib import Path

from flask import Flask, abort, flash, redirect, render_template, request, url_for

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "desserts.json"

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)
app.secret_key = os.environ.get("SECRET_KEY", "kohaku-patisserie-dev-secret")


def load_data() -> dict:
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


@app.context_processor
def inject_globals():
    data = load_data()
    return {
        "brand": data["brand"],
        "current_year": datetime.now().year,
    }


@app.route("/")
def index():
    data = load_data()
    featured = [item for item in data["desserts"] if item.get("featured")]
    return render_template("index.html", featured=featured, desserts=data["desserts"])


@app.route("/portfolio")
def portfolio():
    data = load_data()
    category = request.args.get("category", "all").strip()
    desserts = data["desserts"]
    if category != "all":
        desserts = [d for d in desserts if d["category"] == category]
    return render_template(
        "portfolio.html",
        desserts=desserts,
        categories=data["categories"],
        active_category=category,
    )


@app.route("/portfolio/<slug>")
def dessert_detail(slug: str):
    data = load_data()
    desserts = data["desserts"]
    match_idx = next((i for i, d in enumerate(desserts) if d["slug"] == slug), None)
    if match_idx is None:
        abort(404)

    dessert = desserts[match_idx]
    prev_item = desserts[match_idx - 1] if match_idx > 0 else desserts[-1]
    next_item = desserts[match_idx + 1] if match_idx < len(desserts) - 1 else desserts[0]
    related = [
        d for d in desserts if d["category"] == dessert["category"] and d["slug"] != slug
    ][:2]

    return render_template(
        "dessert_detail.html",
        dessert=dessert,
        prev_item=prev_item,
        next_item=next_item,
        related=related,
    )


@app.route("/about")
def about():
    data = load_data()
    return render_template("about.html", studio=data["studio"])


@app.route("/contact", methods=["GET", "POST"])
def contact():
    data = load_data()
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        inquiry_type = request.form.get("inquiry_type", "一般洽詢").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("請填寫姓名、電子郵件與留言內容。", "error")
        else:
            # Vercel Serverless 環境為唯讀檔案系統，實際部署建議串接 Resend / Formspree 等表單服務
            flash(
                f"感謝 {name} 的來信！我們已收到您的「{inquiry_type}」訊息，將於 1–2 個工作天內回覆至 {email}。",
                "success",
            )
            return redirect(url_for("contact"))

    return render_template("contact.html", studio=data["studio"])


@app.errorhandler(404)
def page_not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
