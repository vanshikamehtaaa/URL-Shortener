from flask import Flask,render_template,request

app = Flask(__name__)


@app.route("/",methods=["GET","POST"])
def home():
    if request.method=="POST":
        url = request.form["long_url"]
        url=url.strip()
        if url=="":
            print("Please enter a URL")

        elif not(url.startswith("http://")
                 or
                 url.startswith("https://")):
            print("Invalid URL")

        else:    
            print(url)
    return render_template("index.html")


app.run(debug=True)