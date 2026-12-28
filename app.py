from flask import Flask, render_template, request
from clean import humanise

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    original = ""  
    tone = "academic"
    result = ""
    if request.method == "POST":
        original = request.form["original"]
        tone = request.form["tone"]
        try:
            result = humanise(original, tone)
        except Exception as problem:
            print("Details:", problem)
            result = "Sorry, please try again."
    return render_template("index.html", original=original, result=result, tone=tone)

if __name__ == "__main__":
    app.run(debug=True)