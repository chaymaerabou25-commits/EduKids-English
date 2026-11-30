from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/courses")
def courses():
    return render_template("courses.html")

@app.route("/games")
def games():
    return render_template("games.html")

if __name__ == "__main__":
    app.run(debug=True)