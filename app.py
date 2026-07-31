from flask import Flask,render_template,request
import validators
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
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
    created_at = db.Column(db.DateTime, default = datetime.utcnow)

def generate_short_code():
    characters = string.ascii_letters + string.digits
    return "".join(random.choices(characters, k=6))   


@app.route("/",methods=["GET","POST"])
def home():

    if request.method=="POST":


        url = request.form["long_url"]
        url=url.strip()
        if url=="":
            print("Please enter a URL")

        else:
            if not(url.startswith("http://")
                 or
                 url.startswith("https://")):
                url="https://" + url
        
            if validators.url(url):
                print("Valid url")

                short_code = generate_short_code()

                new_url = URL(
                    long_url = url,
                    short_code = short_code 
                )
                db.session.add(new_url)
                db.session.commit()
            else:
                print("Invalid url")
        
    return render_template("index.html")

with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)