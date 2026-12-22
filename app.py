from flask import Flask, render_template, request, redirect, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
import validators
import random
import string

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///url.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class URL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    long_url = db.Column(db.String(500), nullable=False)
    short_code = db.Column(db.String(10), unique=True, nullable=False)
    click_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "id": self.id,
            "long_url": self.long_url,
            "short_code": self.short_code,
            "short_url": request.host_url + self.short_code,
            "click_count": self.click_count,
            "created_at": self.created_at.strftime("%Y-%m-%d %H:%M"),
        }


def generate_short_code():
    characters = string.ascii_letters + string.digits
    return "".join(random.choices(characters, k=6))


# Serve the simple frontend page
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


# REST API: Create a short URL
@app.route("/api/urls", methods=["POST"])
def create_url():
    data = request.get_json(silent=True) or {}
    raw_url = data.get("long_url")
    url = raw_url.strip() if isinstance(raw_url, str) else ""

    if not url:
        return jsonify({"error": "Please enter a URL"}), 400

    if not (url.startswith("http://") or url.startswith("https://")):
        url = "https://" + url

    if len(url) > 500:
        return jsonify({"error": "URL is too long (max 500 characters)"}), 400

    if not validators.url(url):
        return jsonify({"error": "Invalid URL"}), 400

    existing_url = URL.query.filter_by(long_url=url).first()
    if existing_url:
        return jsonify({
            "message": "URL already exists",
            "url": existing_url.to_dict(),
        }), 200

    short_code = generate_short_code()
    while URL.query.filter_by(short_code=short_code).first():
        short_code = generate_short_code()

    new_url = URL(long_url=url, short_code=short_code)
    db.session.add(new_url)
    db.session.commit()

    return jsonify({
        "message": "Short URL created successfully",
        "url": new_url.to_dict(),
    }), 201


# REST API: Get all shortened URLs
@app.route("/api/urls", methods=["GET"])
def get_all_urls():
    all_urls = URL.query.order_by(URL.created_at.desc()).all()
    return jsonify([item.to_dict() for item in all_urls]), 200


# Redirect short URL to original URL and count click
@app.route("/<short_code>", methods=["GET"])
def redirect_url(short_code):
    url = URL.query.filter_by(short_code=short_code).first()

    if url:
        url.click_count += 1
        db.session.commit()
        return redirect(url.long_url)

    return jsonify({"error": "Short URL not found"}), 404


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001)