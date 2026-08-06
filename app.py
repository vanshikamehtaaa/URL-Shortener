from flask import Flask, render_template, request, redirect, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import validators
import random
import string

app = Flask(__name__)

app.secret_key = "mysecretkey"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///url.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class URL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    long_url = db.Column(db.String(500), nullable=False)
    short_code = db.Column(db.String(10), unique=True, nullable=False)
    click_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


def generate_short_code():
    characters = string.ascii_letters + string.digits
    return "".join(random.choices(characters, k=6))


@app.route("/", methods=["GET", "POST"])
def home():
    short_url = None
    url_obj = None

    if request.method == "POST":
        url = request.form["long_url"].strip()

        if url == "":
            flash("Please enter a URL")
        else:
            if not (url.startswith("http://") or url.startswith("https://")):
                url = "https://" + url

            if validators.url(url):
                existing_url = URL.query.filter_by(long_url=url).first()

                if existing_url:
                    url_obj = existing_url
                    short_url = request.host_url + existing_url.short_code
                    flash("URL already exists")
                else:
                    short_code = generate_short_code()

                    while URL.query.filter_by(short_code=short_code).first():
                        short_code = generate_short_code()

                    new_url = URL(long_url=url, short_code=short_code)

                    db.session.add(new_url)
                    db.session.commit()

                    url_obj = new_url
                    short_url = request.host_url + short_code

                    flash("Short URL Created Successfully")
            else:
                flash("Invalid URL")

    all_urls = URL.query.order_by(URL.created_at.desc()).all()

    return render_template(
        "index.html",
        short_url=short_url,
        url_obj=url_obj,
        all_urls=all_urls,
    )


@app.route("/<short_code>")
def redirect_url(short_code):
    url = URL.query.filter_by(short_code=short_code).first()

    if url:
        url.click_count += 1
        db.session.commit()
        return redirect(url.long_url)

    return "Short URL Not Found"


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001)