from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return "This is my first Flask internship project."


@app.route("/api")
def api():
    return {
        "name": "Shrusti",
        "role": "CSE Student",
        "project": "Flask Internship Prep"
    }


@app.route("/hello/<name>")
def hello(name):
    return {
        "message": f"Hello {name}"
    }

if __name__ == "__main__":
    app.run(debug=True)